# Validation ledger

A test definition is not a passing test result. Record CI URLs, commits, firmware, VM/device model, logs, and reviewer for each result.

| Gate | Implemented validation | Current evidence |
| --- | --- | --- |
| ISO boot | Actual ISO boot under BIOS and UEFI QEMU/KVM; display-manager boot-service marker | PASS: [run 46386954307](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46386954307), commit c33224e |
| System recovery | VM specialisation activation, profile rollback, data persistence, cold restart | PASS: [run 46386954307](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46386954307/job/141739579827), commit c33224e |
| Installer | Actual prepared-volume install to 32 GB disposable UEFI virtual disk, boot without ISO, password login, Kavir command and Orca version | PASS: [run 46386954307](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46386954307), commit c33224e |
| Desktop/accessibility smoke coverage | Xfce login, terminal, file manager, lock/unlock, Kavir keyboard input with OCR, and Orca startup for 10 seconds | PASS: [desktop run 46386954373](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46386954373), commit c33224e. Spoken output, focus order, scaling and contrast still need human validation |
| Installed restart and real AI | Model download, nonempty local response, saved user file and model after cold boot with only loopback networking, second local response offline | PASS: [run 46388361562](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46388361562), commit f378796 |
| Bundled model and language tasks | Fresh install boots without a network adapter and runs chat, summarization, and Spanish translation without pulling model weights. Saved user data is present and a new chat request succeeds after a second offline boot. | PASS [run 46528901811](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46528901811), commit `ecba24b`. |
| Hardware | QEMU/KVM x86_64, BIOS and OVMF UEFI, virtio disk/network | Virtual targets pass the listed scenarios; no physical hardware certified. See HARDWARE.md |

## Accessibility protocol

Test with keyboard only: boot, login, launch assistant, run help/status, quit, open settings, screen-lock and unlock. With Orca enabled verify focus announcements and terminal text; check error messages at 200% scaling and high contrast. Record the tester, assistive technology/version, steps, expected/actual results, defects and retest. Package presence is not accessibility compliance.

## Hardware protocol

Record manufacturer/model, CPU architecture, GPU, firmware mode/version, Wi-Fi, Bluetooth, audio, display topology, storage and ISO hash. Test boot, install, reboot, lock, network reconnect, suspend/resume, battery, external displays, peripheral hotplug and recovery. Do not include serial numbers or personal data in public reports. Mark every untested feature explicitly.

The recovery scenario uses a headless configuration with AI disabled. It proves activation/profile rollback and persistence of a probe file through cold restart; it does not prove automatic boot fallback, database migration reversal, encrypted-disk recovery, model-state recovery, or personal-file backup restoration. The desktop scenario is automated smoke coverage, not an accessibility certification.
