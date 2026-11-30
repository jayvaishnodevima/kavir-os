{ pkgs }:
pkgs.testers.runNixOSTest {
  name = "kavir-system";
  nodes.machine = { lib, ... }: {
    imports = [ ../nix/kavir.nix ];
    networking.hostName = "machine";
    kavir.desktop.enable = false;
    kavir.ai.enable = false;
    specialisation.updated.configuration.environment.etc."kavir-version".text = "updated";
    environment.etc."kavir-version".text = lib.mkDefault "baseline";
  };
  testScript = ''
    machine.start()
    machine.wait_for_unit("multi-user.target")
    machine.succeed("kavir status")
    machine.succeed("kavir ask 'show system status'")
    machine.fail("kavir doctor")
    machine.succeed("echo personal-data > /var/lib/kavir-recovery-probe")
    original = machine.succeed("readlink -f /run/current-system").strip()
    machine.succeed("nix-env --profile /nix/var/nix/profiles/system --set " + original)
    updated = machine.succeed("readlink -f " + original + "/specialisation/updated").strip()
    machine.succeed("nix-env --profile /nix/var/nix/profiles/system --set " + updated)
    machine.succeed(updated + "/bin/switch-to-configuration test")
    machine.succeed("grep -q updated /etc/kavir-version")
    machine.succeed("nix-env --profile /nix/var/nix/profiles/system --rollback")
    machine.succeed("/nix/var/nix/profiles/system/bin/switch-to-configuration test")
    machine.succeed("grep -q baseline /etc/kavir-version")
    machine.succeed("grep -q personal-data /var/lib/kavir-recovery-probe")
    machine.shutdown()
    machine.start()
    machine.wait_for_unit("multi-user.target")
    machine.succeed("kavir status")
    machine.succeed("grep -q personal-data /var/lib/kavir-recovery-probe")
  '';
}
