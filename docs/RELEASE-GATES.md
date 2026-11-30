# End-to-end release gates

See VALIDATION.md for evidence by commit. The recovery VM scenario passes; the wider release gates below remain open. Source-level unit tests alone do not satisfy them.

1. **Supply chain:** commit flake.lock, review input updates, pin CI actions to reviewed SHAs, record package/model licenses, produce checksums and release provenance.
2. **Boot:** build ISO on x86_64 Linux; boot UEFI and legacy BIOS VMs; verify desktop, launcher, terminal, network, storage and clean shutdown.
3. **Installation:** build a guided installer with explicit target disk identification, backup reminder, encryption choice, account creation, review screen, and final destructive-action confirmation. Test interrupted installation and rescue. Never reuse live-session credentials or polkit rules.
4. **Daily use:** test files, browser, audio, Bluetooth, Wi-Fi, printing, external displays, keyboard layouts, time zones, screen lock, sleep/resume and battery reporting on each supported device.
5. **Recovery:** fail an update deliberately in a disposable VM, boot previous generation, verify user data survives, restore a real backup. Rollback is not a user-file backup.
6. **AI:** verify offline inference after explicit model download; missing service/model diagnostics; prompt privacy; malformed service replies; accuracy/latency on reference hardware. No automatic privileged actions.
7. **Accessibility:** keyboard-only first run, screen reader, high contrast, scaling and focus visibility. Record independent user feedback.
8. **Security:** review disk encryption, credential setup, boot trust, sandboxing, network exposure, update trust and vulnerability reporting. No equivalence claim to macOS system sealing.
9. **Community:** publish tested hardware matrix, reproducible build instructions, known defects, contribution process and signed development release notes.

The installed example intentionally fails evaluation until adapted for a real machine. It does not partition disks, create a password, enable encryption, or install Kavir automatically.
