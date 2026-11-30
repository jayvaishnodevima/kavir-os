# Validation ledger

A test definition is not a passing test result. Record CI URLs, commits, firmware, VM/device model, logs, and reviewer for each result.

| Gate | Implemented validation | Current evidence |
| --- | --- | --- |
| ISO boot | Actual ISO boot under BIOS QEMU TCG, serial boot-service marker | Pending CI |
| System recovery | VM specialisation activation, profile rollback, data persistence, cold restart | PASS: [run 46383306252](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46383306252/job/141727356747), commit 478fa87 |
| Installer | Prepared-volume UEFI installer plus actual ISO installation/reboot test | Pending CI |
| Accessibility | Orca/espeak packages; keyboard-based terminal interaction | Screen reader, focus order, scaling and contrast need human validation |
| Hardware | Initial x86_64 software-emulated VM target | No physical hardware certified |

## Accessibility protocol

Test with keyboard only: boot, login, launch assistant, run help/status, quit, open settings, screen-lock and unlock. With Orca enabled verify focus announcements and terminal text; check error messages at 200% scaling and high contrast. Record the tester, assistive technology/version, steps, expected/actual results, defects and retest. Package presence is not accessibility compliance.

## Hardware protocol

Record manufacturer/model, CPU architecture, GPU, firmware mode/version, Wi-Fi, Bluetooth, audio, display topology, storage and ISO hash. Test boot, install, reboot, lock, network reconnect, suspend/resume, battery, external displays, peripheral hotplug and recovery. Do not include serial numbers or personal data in public reports. Mark every untested feature explicitly.
