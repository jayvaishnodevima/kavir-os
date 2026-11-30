# Roadmap

- [x] Source prototype: desktop module, optional inference service, CLI, contribution structure.
- [ ] Resolve and commit flake.lock; pass Nix evaluation and ISO build on Linux.
- [ ] Boot ISO in BIOS/UEFI VMs; test network, desktop, and model inference.
- [ ] Publish checksummed development ISO with package license/source notices.
- [ ] Build graphical assistant, accessibility, localization, and persistent preferences.
- [ ] Design user-authorized actions with sandboxing and security review.
- [ ] Add tested installation and recovery workflow.
- [ ] Add hardware reports, then ARM board-specific images and GPU profiles.
- [ ] Explore voice input, local semantic search, and opt-in learning workflows.

Release gates: passing tests, pinned inputs, successful ISO build and VM boot, documented hardware matrix, license review, and no known critical security defects. No dates or universal compatibility claims are promised.
