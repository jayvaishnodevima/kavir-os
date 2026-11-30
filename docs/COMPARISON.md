# Learning from macOS and Linux

Kavir is a Linux distribution prototype, so this is a design comparison, not a performance ranking. Linux distributions vary substantially. No Kavir hardware, usability, boot, or security benchmarks exist yet.

| Area | macOS reference | Linux reference | Kavir decision and present gap |
| --- | --- | --- | --- |
| Desktop | Integrated OS/application experience | Choice of desktop environments | Xfce baseline plus assistant launcher; coherent settings/onboarding still needed |
| System integrity | Cryptographically sealed system volume | Distribution-specific verification and boot policies | Nix store foundation; no claim of Apple-equivalent verified boot |
| Updates/recovery | Coordinated platform updates | NixOS generations allow configuration rollback | Preserve generations; test boot rollback before release; user data backups remain separate |
| Customization | Platform-defined settings and extension points | Open packages, services, desktop and kernel options | Declarative Kavir options; graphical configuration is future work |
| Hardware | Supported Apple hardware | Distribution/driver-specific PC and board support | x86_64 live target; no certified machines yet |
| Apps | Native Mac software ecosystem | Native Linux applications and packaging systems | Nix packages initially; no promise of Mac app compatibility |
| Accessibility | System-wide accessibility features | Desktop-specific tools such as GNOME accessibility settings | Must test keyboard-only navigation, screen reader, contrast and scaling; no passing claim yet |
| AI | Integration depends on platform version and hardware | User-selectable local/cloud tools | Local Ollama, explicit model choice, advisory output; accuracy and latency unmeasured |
| Installation | Platform-specific installation and recovery | Distro-specific installers | UEFI prepared-volume installer and live image; installation CI and physical tests required |

## Sources

- Apple signed system volume: https://support.apple.com/guide/security/signed-system-volume-security-secd698747c9/web
- NixOS generations: https://wiki.nixos.org/wiki/Overview_of_the_NixOS_Linux_distribution
- NixOS rebuild/rollback: https://wiki.nixos.org/wiki/Nixos-rebuild
- GNOME accessibility: https://help.gnome.org/gnome-help/a11y-icon.html.en
- NixOS live-image source: https://github.com/NixOS/nixpkgs/blob/nixos-unstable/nixos/modules/installer/cd-dvd/installation-cd-graphical-base.nix

## What “better” must mean

Set a workload and reference hardware before comparing. Measure time to first usable desktop, task completion, idle RAM, battery/suspend behavior, update failure recovery, accessibility, and AI latency/accuracy. Publish methodology and raw results. A feature checklist does not establish superiority.
