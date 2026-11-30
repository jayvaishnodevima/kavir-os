# Architecture

Linux kernel → NixOS services → Xfce desktop / Kavir CLI → local Ollama inference.

The CLI runs as the calling user. It has no privileged service, shell execution, or AI tool execution. Exact intent matching routes a small set of help/status phrases locally. Other input goes to a fixed loopback Ollama endpoint. No files are indexed or uploaded. System status exposes only OS, kernel, architecture, and root-volume free space.

Ollama binds to loopback with its cloud features disabled. Nix verifies the bundled Qwen3.5 blobs by SHA-256 at build time. Ollama registers them from the system closure, so the model is available at first boot. Optional model downloads require a separate command. Network isolation, filesystem sandboxing, user permission prompts for future actions, authenticated IPC, and a threat model must precede any action-capable assistant. This prototype is advisory only.

The initial target is x86_64 Linux VMs/PCs. Drivers and firmware depend on NixOS and actual hardware testing. ARM needs separate board and boot configurations; Apple Silicon is not covered by the initial ISO.
