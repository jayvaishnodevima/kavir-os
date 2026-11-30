# Development installation: prepared UEFI volumes

Experimental, not yet installation-tested. Use a disposable VM first. The installer does not partition or encrypt disks: prepare encrypted or unencrypted target filesystems with standard NixOS tools, mount the root at /mnt and an EFI system partition at /mnt/boot, then run `sudo kavir-install`. It refuses an existing configuration and asks for a username, hostname, password, and the exact confirmation INSTALL KAVIR. It uses nixos-install and installs the Kavir module, not just stock NixOS. Internet is currently required for dependencies.

The installer changes only the mounted target and UEFI boot entries. Incorrect mounts can still destroy data. It does not support legacy BIOS installs, dual-boot detection, partitioning, automatic recovery partitions, or an accessible graphical flow yet. Installation failure leaves a partial target; preserve the live medium for repair. Password hashes remain in a root-readable target file outside the Nix store. Root login is locked; the chosen wheel user uses password-required sudo.

Record installation, boot, login, screen lock, networking, AI, rollback, and data preservation results against a commit. No physical machine is certified by this source addition.
