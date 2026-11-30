# Hardware evidence matrix

| Target | Firmware / devices | Live boot | Installation / installed login | Status |
| --- | --- | --- | --- | --- |
| QEMU x86_64 | SeaBIOS, KVM acceleration | PASS | Not tested; installer is UEFI-only | Virtual target only |
| QEMU x86_64 | OVMF UEFI, virtio network and 32 GB virtio disk, KVM | PASS | PASS | Virtual target only |
| User's Microsoft/Windows PC | Exact model, processor and USB capacity unknown | Not tested | Not tested | Not certified |
| ARM Windows PC / ARM Surface | Requires a separate architecture-specific image | Unsupported by this image | Unsupported | Future work |
| Apple Silicon | Requires a separate platform-specific image | Unsupported by this image | Unsupported | Future work |

Evidence: image commit c33224e, [build/boot/install workflow](https://github.com/jayvaishnodevima/kavir-os/actions/runs/46386954307). Passing VM tests does not establish Wi-Fi, audio, GPU, battery, suspend/resume or firmware support on physical computers. Submit a Hardware validation issue with the exact ISO checksum and device model to expand this matrix.

Secure Boot signing/enrollment is not implemented. The tested OVMF configuration does not enforce Secure Boot. The unsigned image is not expected to boot under an enforcing Secure Boot policy; no firmware security setting has been changed by this project.
