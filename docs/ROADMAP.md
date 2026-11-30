# Roadmap

- [x] Source prototype: desktop module, optional inference service, CLI, contribution structure.
- [x] Pin flake.lock; pass Nix evaluation and build the development ISO on Linux.
- [x] Boot actual ISO in BIOS and UEFI QEMU/KVM.
- [x] Pass automated desktop, keyboard, lock/unlock and Orca startup scenarios.
- [x] Pass real local model inference and offline inference after installed-system cold restart.
- [ ] Complete human accessibility, physical network-device and model accuracy/performance validation.
- [ ] Publish checksummed development ISO with package license/source notices.
- [ ] Build graphical assistant, accessibility, localization, and persistent preferences.
- [ ] Design user-authorized actions with sandboxing and security review.
- [x] Pass baseline VM rollback, data preservation and cold-restart scenario.
- [x] Implement prepared-volume UEFI installer.
- [x] Pass prepared-volume UEFI install, installed boot and password login in QEMU.
- [ ] Expand installation and recovery coverage to encrypted disks, failure injection and physical devices.
- [ ] Add hardware reports, then ARM board-specific images and GPU profiles.
- [ ] Explore voice input, local semantic search, and opt-in learning workflows.

Release gates: passing tests, pinned inputs, successful ISO build and VM boot, documented hardware matrix, license review, and no known critical security defects. No dates or universal compatibility claims are promised.
