# Operations and recovery

## Local assistant

Use `kavir welcome` from the terminal or choose Kavir Assistant in the desktop application menu. `kavir doctor` checks the loopback service and selected model without sending a prompt; exit 0 means the model is listed, not that inference is proven working. `kavir --model NAME doctor` checks another model. `/quit` closes interactive mode.

## Installed machines

The experimental prepared-volume installer generates a machine-specific configuration; see INSTALLATION.md. For manual setup, start from a separate machine-specific NixOS configuration. The blocked `nix/installed-example.nix` illustrates a UEFI bootloader, retained generations, disabled remote login, password-required sudo, and a local password-hash file. It cannot be deployed unchanged. Configure disks, encrypted storage, hardware, users, and backups before any installation.

For a configured NixOS machine, build and inspect a change before activation:

```sh
sudo nixos-rebuild build --flake /path/to/config#machine
sudo nixos-rebuild test --flake /path/to/config#machine
sudo nixos-rebuild switch --flake /path/to/config#machine
```

`test` activates temporarily and can affect running services. On a failed update, use the previous boot generation, or run `sudo nixos-rebuild switch --rollback` if the system is usable. Keep a rescue medium and tested user-data backups. Configuration rollback does not restore deleted personal files or necessarily undo application data migrations. Never garbage-collect all previous generations before validating the new system.

## Build validation

Pull requests run Python tests and Nix derivation evaluation. Nix evaluation does not build or boot an image. The Development ISO workflow builds an image, tests BIOS boot and UEFI installation, and uploads artifacts; downloading it does not make it a stable release. Record VM boot results against its commit before promotion.
