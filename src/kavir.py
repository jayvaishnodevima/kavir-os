#!/usr/bin/env python3
"""Kavir's read-only assistant. Model output is never executed."""
import argparse
import json
import platform
import shutil
import sys
import urllib.error
import urllib.request

ENDPOINT = "http://127.0.0.1:11434/api/chat"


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


def ask(prompt, model):
    payload = {"model": model, "stream": False, "messages": [
        {"role": "system", "content": "You are Kavir, a Linux desktop assistant. Explain clearly. You cannot execute commands or access files. Never claim you performed an action. Model answers may be inaccurate."},
        {"role": "user", "content": prompt}]}
    req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    # Do not send local prompts through an environment-configured HTTP proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=120) as response:
        data = json.load(response)
    content = data.get("message", {}).get("content")
    if not isinstance(content, str) or not content.strip():
        raise ValueError("The local model returned no text.")
    return content


def main(argv=None):
    parser = argparse.ArgumentParser(description="Kavir local assistant; never executes AI output")
    parser.add_argument("--model", default="qwen2.5:0.5b", help="installed Ollama model name")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status", help="show basic system information")
    chat = sub.add_parser("ask", help="ask the local model or use an exact built-in intent")
    chat.add_argument("prompt", nargs="+")
    args = parser.parse_args(argv)
    if args.command == "status":
        print(json.dumps(status(), indent=2))
        return 0
    prompt = " ".join(args.prompt)
    route = intent(prompt)
    if route == "status":
        print(json.dumps(status(), indent=2))
        return 0
    if route == "help":
        print('Use kavir status or kavir ask "your question". AI answers are advisory.')
        return 0
    try:
        print(ask(prompt, args.model))
        return 0
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as error:
        print("Local AI unavailable: {}. Start Ollama and pull the selected model first.".format(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
