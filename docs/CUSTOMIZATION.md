# Customization

The NixOS module exposes `kavir.ai.enable`, `kavir.ai.bundleModel`, `kavir.desktop.enable`, and `kavir.extraPackages`.

Set `kavir.ai.bundleModel = false` to build a smaller image while keeping Ollama available for optional model downloads. When the bundle is enabled, `kavir` defaults to `kavir-qwen3.5:0.8b`. Select a different model with `kavir --model NAME ask "question"`.
Add a module to the `modules` list in `flake.nix`, for example:

```nix
({ pkgs, ... }: {
  kavir.ai.enable = false;
  kavir.extraPackages = [ pkgs.firefox pkgs.vim ];
  time.timeZone = "UTC";
})
```

Build a fresh image after changes. Desktop themes can be selected through Xfce settings in a running session; persistent declarative theme configuration is future work. Disabling AI removes the Ollama service but keeps the assistant's built-in status command. Do not use the live-image module as an installed-machine configuration; installed machines need their own hardware, disk, bootloader, users, and credentials configuration.
