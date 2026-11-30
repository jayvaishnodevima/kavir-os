# Installed-system VM validation

The available executable VM environment for this project is QEMU/KVM on GitHub Actions Linux runners. This chat runs on a macOS host and exposes no general-purpose ChatGPT VM control tool. The tests do not replace the host OS or write a physical disk. Test VMs are temporary and are destroyed at the end of the job; there is no persistent interactive ChatGPT desktop left running.

The Development ISO workflow builds the image, tests BIOS live boot, and installs Kavir onto a disposable 32 GiB UEFI virtual disk. It removes the ISO and virtual network adapter before starting the installed system. The test checks the bundled model with `kavir doctor`, runs a chat prompt, summarizes text, translates a greeting into Spanish, and confirms that the model and a saved user file are available after a second offline boot.

The ISO includes about 1 GB of pinned Qwen3.5 0.8B files and their Apache 2.0 license. The installed system uses the model name `kavir-qwen3.5:0.8b`. The exact registry manifest has SHA-256 `7c00f78aed0fd757e9ba2f2720896768fd22da24b7fb6fe17096bb1e85bb2d25`. [Registry model and license](https://ollama.com/library/qwen3.5:0.8b-q8_0).

Run the Development ISO workflow from GitHub Actions to repeat the scenario. On an x86_64 Linux host with QEMU, OVMF, Python and pexpect installed, build the ISO and run `python3 tests/install_vm.py result/iso/*.iso`. The script's password is an intentionally public test fixture and is unsuitable for an installed personal machine. Its partitioning commands execute inside QEMU against a disposable virtual disk.

Evidence and results are recorded by commit in VALIDATION.md. A test still running or failing is not marked as passing.

## Recorded results

The [bundled-model run](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46528901811), commit `ecba24b`, passed the installed offline chat, summary, translation and restart tests. The translation check requires a single translated greeting. The [optional Qwen3 0.6B run](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46525686855), commit `17ecc26`, passed model download and offline inference after restart.

### Earlier Qwen2.5 test

PASS: [run 46388361562](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46388361562), source commit f378796. The installed-system test completed installation, password login, real local inference, cold boot without a NIC, saved-user-data verification, model persistence and a second offline inference request. Recovery also passes in the same workflow.

Test details: QEMU/KVM, x86_64, 4 GiB RAM, 2 virtual CPUs, 32 GiB disposable disk, OVMF UEFI. The downloaded model is `qwen2.5:0.5b`, displayed digest `a8b0c5157701`, about 397 MB. The offline boot exposes only the loopback interface, and `kavir doctor` reports the saved model ready. The complete workflow, including artifact upload, finished successfully.
