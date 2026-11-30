# Kavir OS

A community Linux distribution project exploring a customizable desktop with local AI, machine learning inference, and natural-language interaction.

**Status: experimental development ISO. BIOS/UEFI VM boot, UEFI installation, installed user login, and baseline recovery tests pass. No stable release or certified physical hardware yet.**

## Download the tested development image

[Download the development ISO artifact](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46388361562/artifacts/15362930118) (GitHub sign-in may be required; ZIP about 2.55 GB). It contains `kavir-os-x86_64.iso`, `SHA256SUMS`, the dependency lock, and test logs. Extract it before using the ISO. This is a development build from commit `f378796`, not a stable release. GitHub artifacts expire; this artifact's expiry is 2027-02-28.

This x86_64 development image does not implement Secure Boot signing. Read the [USB test guide](docs/USB-TEST.md) before testing on a Windows PC. Do not install onto your Windows disk for a first hardware test.

[Desktop keyboard, lock/unlock and screen-reader startup evidence](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46386954373/artifacts/15360529390) includes screenshots from the real test VM. Human accessibility testing and physical-device results are still required.

## Included

- NixOS live-image configuration targeting x86_64 Linux PCs and VMs.
- Optional Xfce desktop and local Ollama service.
- Python assistant with local chat, interactive desktop launcher, natural-language intents, system status, and local AI diagnostics.
- Declarative customization and contribution templates.

This project uses the existing Linux kernel. It does not implement a new kernel or claim compatibility with every computer. ARM, Apple Silicon, GPU acceleration, voice, a graphical assistant, a graphical partitioning installer, and ML training pipelines are future work. Kavir bundles one small model for offline inference and can also use separately downloaded weights.

## Try the assistant on an existing computer

Python 3.9+ is enough for built-in commands:

```sh
python3 src/kavir.py status
python3 src/kavir.py doctor
python3 src/kavir.py welcome
python3 src/kavir.py ask "show system status"
python3 -m unittest discover -s tests -v
```

Kavir bundles Qwen3.5 0.8B for local use. Open **Kavir Assistant** from the desktop menu or run:

```sh
kavir doctor
kavir ask "Explain Linux file permissions"
kavir summarize "Kavir stores the model locally so it can answer offline."
kavir translate Spanish "Hello, world!"
```

The built-in model is `kavir-qwen3.5:0.8b`. Its approximately 1 GB of pinned Ollama files, including the model license, ship in the system image. See the [Qwen GitHub release notes](https://github.com/QwenLM/Qwen3.8#news) and [model card](https://huggingface.co/Qwen/Qwen3.5-0.8B).

To try another model:

```sh
kavir model list
kavir model pull qwen3:0.6b
kavir --model qwen3:0.6b doctor
kavir --model qwen3:0.6b ask "Explain Linux file permissions"
```

Qwen3 0.6B and Qwen2.5 0.5B remain available as optional downloads. For other Ollama models, use `ollama pull NAME` and select the model with `--model NAME`. Image builders can set `kavir.ai.bundleModel = false` to omit the bundled weights.

When running from the source checkout, install and start Ollama first, then replace `kavir` with `python3 src/kavir.py` and select a downloaded model. Chat uses the local loopback endpoint, bypasses HTTP proxies, and never executes model output.

## Build the live ISO

Use an x86_64 Linux builder with Nix and flakes enabled to rebuild the tested configuration:

```sh
nix flake lock
nix build .#nixosConfigurations.kavir-live.config.system.build.isoImage
```

`flake.lock` pins the Nixpkgs revision and content hash resolved by Linux CI. Review and commit lock updates deliberately. The ISO is under `result/iso/`. Test in a disposable VM first. This is a live environment with an explicit prepared-volume installer; it does not automatically partition disks. Its upstream live-session login is unsuitable as an installed system's authentication configuration.

## Installed AI and offline restart test

The [earlier expanded VM run](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46388361562) passes real local inference after downloading `qwen2.5:0.5b`, then cold-boots the installed disk with its network adapter removed and verifies user data, model persistence and a second AI response. That image used separately downloaded weights. See [VM testing](docs/VM-TESTING.md) for the environment and limits.

## Development validation

The Development ISO workflow builds the actual image, boots it with QEMU, and separately runs a recovery VM test. Results are tracked in [the validation ledger](docs/VALIDATION.md). The live image includes a [prepared-volume UEFI installer](docs/INSTALLATION.md); its prepared-volume UEFI path passes installation, installed boot and login in QEMU/KVM. Physical installations remain experimental. Orca and speech synthesis packages are included for accessibility testing.

## Developing a complete OS

Read the [macOS/Linux comparison](docs/COMPARISON.md), [end-to-end release gates](docs/RELEASE-GATES.md), and [operations guide](docs/OPERATIONS.md). Kavir does not yet meet those release gates. `nix/installed-example.nix` is deliberately blocked until adapted to a specific machine; it is not an installer.

## Customize

See [customization](docs/CUSTOMIZATION.md), [architecture](docs/ARCHITECTURE.md), and [roadmap](docs/ROADMAP.md). Contributions are welcome: start with [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Kavir's original code is MIT licensed. Linux, NixOS packages, and AI model weights retain their own licenses. Distributing images requires preserving their notices and applicable source obligations.
