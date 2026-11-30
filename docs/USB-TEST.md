# First USB test: Windows PC

Target requested: a Microsoft/Windows PC; exact model, processor architecture and USB capacity have not been supplied. No physical test result is claimed.

1. In Windows Settings → System → About, record the system model, processor and System type. This image needs an x64-based Intel/AMD processor. An ARM-based Surface/PC needs a separate image.
2. Obtain a development ISO only after its CI image build and boot test pass. Match its SHA-256 checksum against the build artifact. The USB must be larger than the ISO; its exact capacity is still unknown.
3. Back up the USB's existing files. Writing an image erases the selected USB drive; review its model and capacity before confirming in your chosen imaging tool. No drive has been selected or erased by this project.
4. Boot the USB using the computer manufacturer's one-time boot menu. Secure Boot support is not validated; do not silently change firmware protections. If boot is blocked, record the exact message and machine model.
5. Use the live session first. Check keyboard, display, network, sound, assistant launcher and shutdown. The live session is temporary. Do not run the installer on your Windows disk for an initial hardware test.
6. Record the commit, ISO checksum, computer model, firmware mode, results and failures in a hardware report. Do not post device serial numbers, passwords or personal files.

Accessibility checks: keyboard-only navigation, readable focus, high contrast, 200% scaling, Orca announcements, terminal output and error recovery. Mark untested items; installed packages do not establish accessibility.
