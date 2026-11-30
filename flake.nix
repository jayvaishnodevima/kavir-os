{
  description = "Kavir OS — customizable Linux with local AI";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  outputs = { self, nixpkgs }: {
    nixosConfigurations.kavir-live = nixpkgs.lib.nixosSystem {
      system = "x86_64-linux";
      modules = [
        (nixpkgs + "/nixos/modules/installer/cd-dvd/installation-cd-minimal.nix")
        ./nix/kavir.nix
        ({ lib, ... }: {
          services.openssh.enable = lib.mkForce false;
          security.sudo.wheelNeedsPassword = lib.mkForce false;
          isoImage.isoName = "kavir-os-x86_64.iso";
          services.displayManager.autoLogin = { enable = true; user = "nixos"; };
        })
      ];
    };
  };
}
