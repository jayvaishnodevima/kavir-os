# Installed-system VM validation

The available executable VM environment for this project is QEMU/KVM on GitHub Actions Linux runners. This chat runs on a macOS host and exposes no general-purpose ChatGPT VM control tool. The tests do not replace the host OS or write a physical disk. Test VMs are temporary and are destroyed at the end of the job; there is no persistent interactive ChatGPT desktop left running.

The Development ISO workflow builds the image, tests BIOS live boot, installs onto a disposable 32 GB UEFI virtual disk, then boots that installed disk without the ISO. The expanded scenario additionally downloads `qwen2.5:0.5b`, checks `kavir doctor`, generates a real response, powers off, removes the virtual network adapter, and checks saved user data, model availability and a second AI response after cold boot.

The model is downloaded only into the disposable VM and is not included in the ISO. Its name/digest and generated response appear in the installer log. Model license information: https://ollama.com/library/qwen2.5:0.5b-instruct. A successful response is an inference smoke check, not an accuracy benchmark.

Run the Development ISO workflow from GitHub Actions to repeat the scenario. On an x86_64 Linux host with QEMU, OVMF, Python and pexpect installed, build the ISO and run `python3 tests/install_vm.py result/iso/*.iso`. The script's password is an intentionally public test fixture and is unsuitable for an installed personal machine. Its partitioning commands execute inside QEMU against a disposable virtual disk.

Evidence and results are recorded by commit in VALIDATION.md. A test still running or failing is not marked as passing.

## Recorded result

PASS: [run 46388361562](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46388361562), source commit f378796. The installed-system test completed installation, password login, real local inference, cold boot without a NIC, saved-user-data verification, model persistence and a second offline inference request. Recovery also passes in the same workflow.

Test details: QEMU/KVM, x86_64, 4 GiB RAM, 2 virtual CPUs, 32 GiB disposable disk, OVMF UEFI. The downloaded model is `qwen2.5:0.5b`, displayed digest `a8b0c5157701`, about 397 MB. The offline boot exposes only the loopback interface, and `kavir doctor` reports the saved model ready. The complete workflow, including artifact upload, finished successfully.
