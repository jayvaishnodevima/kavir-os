# First USB test: Windows PC

Target requested: a Microsoft/Windows PC; exact model, processor architecture and USB capacity have not been supplied. No physical test result is claimed.

1. In Windows Settings → System → About, record the system model, processor and System type. This image needs an x64-based Intel/AMD processor. An ARM-based Surface/PC needs a separate image.
2. Obtain a development ISO only after its CI image build and boot test pass. Match its SHA-256 checksum against the build artifact. The USB must be larger than the ISO; its exact capacity is still unknown.
3. Back up the USB's existing files. Writing an image erases the selected USB drive; review its model and capacity before confirming in your chosen imaging tool. No drive has been selected or erased by this project.
4. Boot the USB using the computer manufacturer's one-time boot menu. Secure Boot signing is not implemented: this image uses the unsigned upstream boot chain and is expected to be blocked when Secure Boot is enabled. Do not silently change firmware protections. Use a VM first if the computer requires Secure Boot, and record the exact message and machine model.
5. Use the live session first. Check keyboard, display, network, sound, assistant launcher and shutdown. The live session is temporary. Do not run the installer on your Windows disk for an initial hardware test.
6. Record the commit, ISO checksum, computer model, firmware mode, results and failures in a hardware report. Do not post device serial numbers, passwords or personal files.

Accessibility checks: keyboard-only navigation, readable focus, high contrast, 200% scaling, Orca announcements, terminal output and error recovery. Mark untested items; installed packages do not establish accessibility.

## Windows USB creation

Use [Rufus from its official site](https://rufus.ie/) to write the extracted ISO. Select the USB by its exact device name and capacity, select `kavir-os-x86_64.iso`, and review the destination before Start. Follow Rufus's ISOHybrid prompt; if file-copy mode fails to boot, rewrite using DD image mode. Starting the write erases the selected USB; this guide does not authorize erasing any other disk. See the [official NixOS USB guide](https://wiki.nixos.org/wiki/NixOS_Installation_Guide).

To compute the ISO checksum in PowerShell, run `Get-FileHash -Algorithm SHA256 .\kavir-os-x86_64.iso` and compare the hash with the included SHA256SUMS. Select the live boot entry for initial testing. Installation is a separate step documented in INSTALLATION.md.

## Identify the Windows test computer

The read-only `tools/windows-hardware.ps1` report prints the computer model, processor architecture, RAM, GPU and detected USB capacities. It excludes serial numbers and makes no disk changes. Run it from PowerShell where local script policy permits, or inspect the commands before running them; do not bypass your organization's execution policy. Attach its JSON to a Hardware validation issue after reviewing it. A compatibility report is not a successful boot test.
