{ pkgs }:
let
  upstream = import (pkgs.path + "/nixos/tests/xfce.nix");
in pkgs.testers.runNixOSTest (upstream // {
  name = "kavir-desktop";
  nodes.machine = { pkgs, ... }@args: {
    imports = [ (upstream.nodes.machine args) ../nix/kavir.nix ];
    networking.hostName = "machine";
    kavir.ai.enable = false;
  };
  testScript = { nodes, ... }@args: (upstream.testScript args) + ''
    with subtest("Kavir keyboard interaction"):
        machine.succeed("kavir status")
        machine.succeed("test -f /run/current-system/sw/share/applications/kavir-assistant.desktop")
        machine.succeed("su - alice -c 'DISPLAY=:0 xfce4-terminal --title=Kavir-Assistant --command=\"kavir welcome\" >&2 &'")
        machine.wait_for_window("Kavir-Assistant")
        machine.send_chars("show system status\n")
        machine.wait_for_text("architecture")
        machine.screenshot("kavir-assistant")
        machine.send_chars("/quit\n")
    with subtest("Screen reader startup smoke check"):
        machine.succeed("orca --version")
        status, _ = machine.execute("su - alice -c 'DISPLAY=:0 XDG_RUNTIME_DIR=/run/user/1000 DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus timeout 10s orca --replace > /tmp/orca-test.log 2>&1'", timeout=30)
        machine.succeed("cat /tmp/orca-test.log")
        assert status == 124, "Screen reader exited before its startup observation window"
  '';
})
