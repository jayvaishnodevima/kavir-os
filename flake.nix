{
  description = "Kavir OS — customizable Linux with local AI";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  outputs = { self, nixpkgs }: let
    pkgs = import nixpkgs { system = "x86_64-linux"; };
  in {
    checks.x86_64-linux.system = import ./tests/system.nix { inherit pkgs; };
    nixosConfigurations.kavir-live = nixpkgs.lib.nixosSystem {
      system = "x86_64-linux";
      modules = [
        (nixpkgs + "/nixos/modules/installer/cd-dvd/installation-cd-minimal.nix")
        ./nix/kavir.nix
        ({ lib, ... }: {
          services.openssh.enable = lib.mkForce false;
          security.sudo.wheelNeedsPassword = lib.mkForce false;
          kavir.installer.enable = true;
          environment.systemPackages = [ pkgs.parted pkgs.dosfstools pkgs.e2fsprogs pkgs.curl ];
          boot.kernelParams = [ "console=ttyS0,115200" ];
          systemd.services.kavir-boot-evidence = {
            wantedBy = [ "multi-user.target" ];
            after = [ "display-manager.service" "local-fs.target" ];
            serviceConfig.Type = "oneshot";
            script = "echo KAVIR_BOOT_OK > /dev/ttyS0";
          };
          image.baseName = lib.mkForce "kavir-os-x86_64";
          isoImage.squashfsCompression = "zstd -Xcompression-level 6";
          services.displayManager.autoLogin = { enable = true; user = "nixos"; };
        })
      ];
    };
  };
}
