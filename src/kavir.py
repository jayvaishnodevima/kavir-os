#!/usr/bin/env python3
"""Kavir's read-only assistant. Model output is never executed."""
import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

OLLAMA_HOST = "http://127.0.0.1:11434"
ENDPOINT = OLLAMA_HOST + "/api/chat"
DEFAULT_MODEL = "qwen2.5:0.5b"
QWEN3_MODEL = "qwen3:0.6b"
BUNDLED_MODEL = "kavir-qwen3.5:0.8b"
BUNDLED_PROJECT = "https://github.com/QwenLM/Qwen3.8"
MODEL_PROJECTS = {
    DEFAULT_MODEL: "https://github.com/QwenLM/Qwen2.5",
    QWEN3_MODEL: "https://github.com/QwenLM/Qwen3",
}


def status():
    disk = shutil.disk_usage("/")
    return {"system": platform.system(), "architecture": platform.machine(),
            "kernel": platform.release(), "disk_free_gib": round(disk.free / 2**30, 1)}


def intent(text):
    normalized = " ".join(text.lower().strip().rstrip("?!.").split())
    if normalized in {"system status", "show system status", "computer status"}:
        return "status"
    if normalized in {"help", "what can you do"}:
        return "help"
    return "chat"


def ask(prompt, model, instruction=None):
    system_prompt = "You are Kavir, a Linux desktop assistant. Explain clearly. You cannot execute commands or access files. Never claim you performed an action. Model answers may be inaccurate."
    if instruction:
        system_prompt = "Transform the supplied text. Return only the requested output, without a greeting, introduction, or follow-up."
        prompt = f"{instruction}\n\nText:\n{prompt}"
    payload = {"model": model, "stream": False, "messages": [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt}]}
    if model in (QWEN3_MODEL, BUNDLED_MODEL):
        payload["think"] = False
    if model == BUNDLED_MODEL:
        payload["options"] = {"num_ctx": 4096, "num_predict": 384}
    if instruction:
        payload.setdefault("options", {})["temperature"] = 0
    req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    # Do not send local prompts through an environment-configured HTTP proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=120) as response:
        data = json.load(response)
    message = data.get("message") if isinstance(data, dict) else None
    content = message.get("content") if isinstance(message, dict) else None
    if not isinstance(content, str) or not content.strip():
        raise ValueError("The local model returned no text.")
    return content


def doctor(model):
    report = {"system": status(), "endpoint": ENDPOINT, "model": model,
              "ready": False}
    request = urllib.request.Request(OLLAMA_HOST + "/api/tags")
    try:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(request, timeout=5) as response:
            data = json.load(response)
        if not isinstance(data, dict) or not isinstance(data.get("models"), list):
            raise ValueError("Invalid model inventory")
        names = [item.get("name") for item in data["models"] if isinstance(item, dict)]
        report["ready"] = model in names or model + ":latest" in names
        if report["ready"]:
            report["message"] = "Local AI ready"
        elif model == BUNDLED_MODEL:
            report["message"] = "The bundled model is missing. Check the Ollama service log."
        else:
            pull_command = "kavir model pull" if model in MODEL_PROJECTS else "ollama pull"
            report["message"] = f"Download the selected model with {pull_command} {model}"
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as error:
        report["message"] = "Start the local Ollama service: " + str(error)
    return report


def pull_model(model):
    try:
        return subprocess.run(
            ["ollama", "pull", model],
            env={**os.environ, "OLLAMA_HOST": OLLAMA_HOST},
            check=False,
        ).returncode
    except OSError as error:
        print(f"Could not start Ollama. Install its command-line client and retry. {error}", file=sys.stderr)
        return 1


def main(argv=None):
    parser = argparse.ArgumentParser(description="Kavir local assistant; never executes AI output")
    default_model = os.environ.get("KAVIR_DEFAULT_MODEL", DEFAULT_MODEL)
    parser.add_argument("--model", default=default_model, help="installed Ollama model name")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status", help="show basic system information")
    sub.add_parser("doctor", help="check local AI service and selected model")
    sub.add_parser("welcome", help="open the interactive assistant")
    chat = sub.add_parser("ask", help="ask the local model or use an exact built-in intent")
    chat.add_argument("prompt", nargs="+")
    summary = sub.add_parser("summarize", help="summarize text using the local model")
    summary.add_argument("prompt", nargs="+")
    translate = sub.add_parser("translate", help="translate text using the local model")
    translate.add_argument("language", help="target language, for example Spanish")
    translate.add_argument("prompt", nargs="+")
    models = sub.add_parser("model", help="list or download a recommended local model")
    model_commands = models.add_subparsers(dest="model_command", required=True)
    model_commands.add_parser("list", help="show recommended models and their GitHub projects")
    pull = model_commands.add_parser("pull", help="download a model to local Ollama")
    pull.add_argument("name", choices=MODEL_PROJECTS)
    args = parser.parse_args(argv)
    if args.command == "model":
        if args.model_command == "pull":
            return pull_model(args.name)
        if default_model == BUNDLED_MODEL:
            print(f"{BUNDLED_MODEL} (included, default)  {BUNDLED_PROJECT}")
        for name, project in MODEL_PROJECTS.items():
            default = " (default)" if name == default_model else ""
            print(f"{name}{default}  {project}")
        return 0
    if args.command == "doctor":
        report = doctor(args.model)
        print(json.dumps(report, indent=2))
        return 0 if report["ready"] else 1
    if args.command == "welcome":
        print("Kavir assistant — local AI. Type /quit to leave. AI answers are advisory.")
        while True:
            try:
                prompt = input("Kavir > ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                return 0
            if prompt == "/quit":
                return 0
            if prompt:
                main(["--model", args.model, "ask", prompt])
    if args.command == "status":
        print(json.dumps(status(), indent=2))
        return 0
    prompt = " ".join(args.prompt)
    route = intent(prompt) if args.command == "ask" else "chat"
    if route == "status":
        print(json.dumps(status(), indent=2))
        return 0
    if route == "help":
        print('Use kavir status, kavir ask "question", kavir summarize "text", or kavir translate LANGUAGE "text". AI answers are advisory.')
        return 0
    try:
        if args.command == "summarize":
            print(ask(prompt, args.model, "Summarize the supplied text faithfully in a few sentences. Return only the summary."))
        elif args.command == "translate":
            print(ask(prompt, args.model, f"Translate the supplied text into {args.language}. Return only the translation."))
        else:
            print(ask(prompt, args.model))
        return 0
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as error:
        print(f"Local AI unavailable: {error}. Run kavir doctor for setup details.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
