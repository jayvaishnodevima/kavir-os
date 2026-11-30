# Template only. Import from a machine-specific configuration, never the live ISO.
# Supply hardware-configuration.nix, filesystems, and a real user password locally.
{ lib, ... }: {
  imports = [ ./kavir.nix ];
  boot.loader.systemd-boot.enable = true;
  boot.loader.efi.canTouchEfiVariables = true;
  boot.loader.systemd-boot.configurationLimit = 10;
  services.displayManager.autoLogin.enable = false;
  services.openssh.enable = false;
  security.sudo.wheelNeedsPassword = true;
  users.users.kavir = {
    isNormalUser = true;
    extraGroups = [ "wheel" "networkmanager" ];
    # Create this root-readable file on the target; do not commit its contents.
    hashedPasswordFile = "/persist/secrets/kavir-password-hash";
  };
  assertions = [{
    assertion = false;
    message = "installed-example.nix is a template: copy it, configure disks, hardware, encryption and credentials, then replace this assertion with machine-specific checks.";
  }];
}
