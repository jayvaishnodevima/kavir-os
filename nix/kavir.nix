{ config, lib, pkgs, ... }:
let
  cfg = config.kavir;
  bundledModel = "kavir-qwen3.5:0.8b";
  bundleEnabled = cfg.ai.enable && cfg.ai.bundleModel;
  modelManifest = ./qwen35-manifest.json;
  manifest = builtins.fromJSON (builtins.readFile modelManifest);
  modelBlobs = [ manifest.config ] ++ manifest.layers;
  linkBlob = { digest, ... }:
    let
      hash = lib.removePrefix "sha256:" digest;
      blob = pkgs.fetchurl {
        url = "https://registry.ollama.ai/v2/library/qwen3.5/blobs/${digest}";
        name = "ollama-sha256-${hash}";
        sha256 = hash;
      };
    in ''ln -sfnT ${blob} "$OLLAMA_MODELS/blobs/sha256-${hash}"'';
  assistant = pkgs.writeShellApplication {
    name = "kavir";
    runtimeInputs = [ pkgs.python3 ];
    text = lib.optionalString bundleEnabled ''
      export KAVIR_DEFAULT_MODEL=${lib.escapeShellArg bundledModel}
    '' + ''exec python3 ${../src/kavir.py} "$@"'';
  };
  installer = pkgs.writeShellApplication {
    name = "kavir-install";
    runtimeInputs = [ pkgs.coreutils pkgs.util-linux pkgs.mkpasswd pkgs.nixos-install-tools ];
    text = builtins.replaceStrings [ "@module@" "@assistant@" "@installer@" "@manifest@" "@bundleModel@" ]
      [ "${./kavir.nix}" "${../src/kavir.py}" "${../installer/install.sh}" "${modelManifest}" (if cfg.ai.bundleModel then "true" else "false") ]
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
    ai.bundleModel = lib.mkOption {
      type = lib.types.bool;
      default = true;
      description = "Include the pinned Qwen3.5 0.8B weights in the system closure.";
    };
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
      environmentVariables.OLLAMA_NO_CLOUD = "1";
    };
    systemd.services.ollama.preStart = lib.mkIf bundleEnabled ''
      manifestDir="$OLLAMA_MODELS/manifests/registry.ollama.ai/library/kavir-qwen3.5"
      mkdir -p "$OLLAMA_MODELS/blobs" "$manifestDir"
      ${lib.concatMapStringsSep "\n" linkBlob modelBlobs}
      # Ollama accepts regular manifest files and restricts manifest symlink targets.
      manifestTemp=$(mktemp "$manifestDir/.manifest.XXXXXX")
      install -m 0600 ${modelManifest} "$manifestTemp"
      mv -fT "$manifestTemp" "$manifestDir/0.8b"
    '';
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
