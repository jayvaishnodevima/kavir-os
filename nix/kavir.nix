{ config, lib, pkgs, ... }:
let
  cfg = config.kavir;
  assistant = pkgs.writeShellApplication {
    name = "kavir";
    runtimeInputs = [ pkgs.python3 ];
    text = ''exec python3 ${../src/kavir.py} "$@"'';
  };
  installer = pkgs.writeShellApplication {
    name = "kavir-install";
    runtimeInputs = [ pkgs.coreutils pkgs.util-linux pkgs.mkpasswd pkgs.nixos-install-tools ];
    text = builtins.replaceStrings [ "@module@" "@assistant@" "@installer@" ]
      [ "${./kavir.nix}" "${../src/kavir.py}" "${../installer/install.sh}" ]
      (builtins.readFile ../installer/install.sh);
  };
  launcher = pkgs.makeDesktopItem {
    name = "kavir-assistant";
    desktopName = "Kavir Assistant";
    comment = "Ask your local AI assistant";
    exec = "${assistant}/bin/kavir welcome";
    terminal = true;
    icon = "utilities-terminal";
    categories = [ "Utility" ];
  };
in {
  options.kavir = {
    ai.enable = lib.mkEnableOption "local AI through Ollama";
    installer.enable = lib.mkEnableOption "the prepared-volume installer (live medium only)";
    desktop.enable = lib.mkOption { type = lib.types.bool; default = true; };
    extraPackages = lib.mkOption { type = lib.types.listOf lib.types.package; default = []; };
  };
  config = {
    networking.hostName = lib.mkDefault "kavir";
    networking.networkmanager.enable = true;
    services.xserver.enable = cfg.desktop.enable;
    services.gnome.at-spi2-core.enable = cfg.desktop.enable;
    services.speechd.enable = cfg.desktop.enable;
    services.xserver.desktopManager.xfce.enable = cfg.desktop.enable;
    services.xserver.displayManager.lightdm.enable = cfg.desktop.enable;
    services.ollama = lib.mkIf cfg.ai.enable {
      enable = true;
      host = "127.0.0.1";
      port = 11434;
    };
    kavir.ai.enable = lib.mkDefault true;
    environment.systemPackages = [ assistant launcher pkgs.git pkgs.nano ] ++ cfg.extraPackages ++ lib.optionals cfg.installer.enable [ installer ]
      ++ lib.optionals cfg.desktop.enable [ pkgs.orca pkgs.espeak-ng ];
    networking.firewall.enable = true;
    services.openssh.enable = lib.mkDefault false;
    security.sudo.wheelNeedsPassword = lib.mkDefault true;
    nix.settings.experimental-features = [ "nix-command" "flakes" ];
    system.stateVersion = "26.05";
  };
}
