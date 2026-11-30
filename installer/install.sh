#!/usr/bin/env bash
set -euo pipefail
# Storage must be prepared and mounted by the user. This script never partitions disks.
root=${1:-/mnt}
[[ $EUID -eq 0 ]] || { echo "Run as root in the Kavir live environment" >&2; exit 1; }
[[ "$root" == /mnt ]] || { echo "Only /mnt is supported" >&2; exit 1; }
if ! mountpoint -q /mnt || ! mountpoint -q /mnt/boot; then
  echo "Mount the target root at /mnt and EFI partition at /mnt/boot first" >&2
  exit 1
fi
[[ -d /sys/firmware/efi ]] || { echo "Boot the live medium in UEFI mode" >&2; exit 1; }
[[ ! -e /mnt/etc/nixos/configuration.nix ]] || { echo "Existing installation found; refusing to overwrite" >&2; exit 1; }
lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
read -r -p "New username (lowercase letters/digits): " user
[[ "$user" =~ ^[a-z][a-z0-9]{0,30}$ && "$user" != root ]] || exit 1
read -r -p "Hostname (lowercase letters/digits/hyphens): " host
[[ "$host" =~ ^[a-z][a-z0-9-]{0,61}[a-z0-9]$ ]] || exit 1
echo "Install Kavir onto the filesystems mounted at /mnt and /mnt/boot. Existing files there may be changed. Back up your data first."
read -r -p "Type INSTALL KAVIR to continue: " confirmation
[[ "$confirmation" == 'INSTALL KAVIR' ]] || exit 1
umask 077
mkdir -p /mnt/etc/nixos/kavir/{nix,src,installer} /mnt/etc/kavir
# mkpasswd prompts without echoing the password; keep hashes outside the Nix store.
mkpasswd -m yescrypt > /mnt/etc/kavir/user-password-hash
[[ -s /mnt/etc/kavir/user-password-hash ]] || exit 1
cp @module@ /mnt/etc/nixos/kavir/nix/kavir.nix
cp @manifest@ /mnt/etc/nixos/kavir/nix/qwen35-manifest.json
cp @assistant@ /mnt/etc/nixos/kavir/src/kavir.py
cp @installer@ /mnt/etc/nixos/kavir/installer/install.sh
nixos-generate-config --root /mnt
cat > /mnt/etc/nixos/configuration.nix <<EOF
{ ... }: {
  imports = [ ./hardware-configuration.nix ./kavir/nix/kavir.nix ];
  kavir.ai.bundleModel = @bundleModel@;
  networking.hostName = "$host";
  boot.kernelParams = [ "console=tty0" "console=ttyS0,115200" ];
  boot.loader.systemd-boot.enable = true;
  boot.loader.efi.canTouchEfiVariables = true;
  boot.loader.systemd-boot.configurationLimit = 10;
  services.displayManager.autoLogin.enable = false;
  users.users.$user = {
    isNormalUser = true;
    extraGroups = [ "wheel" "networkmanager" ];
    hashedPasswordFile = "/etc/kavir/user-password-hash";
  };
  users.users.root.hashedPassword = "!";
}
EOF
nixos-install --no-root-passwd --root /mnt
echo "Installation completed. Remove the live medium and reboot."
