"""Install Kavir, test real local AI, then cold-boot offline and verify persistence.

All partitioning commands execute inside the guest through its serial console.
The password below is a public fixture used only on the disposable test disk.
"""
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

import pexpect

PASSWORD = "Kavir-Disposable-Test-Only-2026"
iso = pathlib.Path(sys.argv[1]).resolve()
log = open("installer-vm.log", "w")


class EvidenceLog:
    def write(self, text):
        log.write(text)
        log.flush()
        sys.stdout.write(text)
        sys.stdout.flush()

    def flush(self):
        log.flush()
        sys.stdout.flush()


evidence = EvidenceLog()
accelerator = "kvm" if os.access("/dev/kvm", os.R_OK | os.W_OK) else "tcg"
print("Installer VM accelerator:", accelerator, flush=True)


def command(child, text, timeout=120):
    print("Guest check:", text, flush=True)
    child.sendline(text + "; printf '\\nKAVIR_RESULT:%s\\n' \"$?\"")
    child.expect(r"KAVIR_RESULT:([0-9]+)", timeout=timeout)
    if child.match.group(1) != "0":
        raise RuntimeError("Guest command failed: " + text)


with tempfile.TemporaryDirectory(prefix="kavir-vm-") as temporary:
    folder = pathlib.Path(temporary)
    disk = folder / "target.qcow2"
    variables = folder / "OVMF_VARS.fd"
    shutil.copyfile("/usr/share/OVMF/OVMF_VARS_4M.fd", variables)
    subprocess.run(["qemu-img", "create", "-f", "qcow2", str(disk), "32G"], check=True)
    common = ["-m", "4096", "-smp", "2", "-accel", accelerator, "-display", "none",
              "-serial", "stdio", "-monitor", "none", "-no-reboot",
              "-drive", "if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE_4M.fd",
              "-drive", "if=pflash,format=raw,file=" + str(variables),
              "-drive", "if=virtio,format=qcow2,file=" + str(disk),
              "-nic", "user,model=virtio-net-pci"]
    live = pexpect.spawn("qemu-system-x86_64", common + ["-cdrom", str(iso), "-boot", "d"],
                         encoding="utf-8", codec_errors="replace", timeout=900)
    live.logfile_read = evidence
    try:
        live.expect("KAVIR_BOOT_OK")
        live.sendline("")
        live.expect(r"\$(?:\x1b\[[0-9;]*m)* ")
        live.sendline("sudo -i")
        live.expect(r"#(?:\x1b\[[0-9;]*m)* ")
        command(live, "true")
        command(live, "parted -s /dev/vda mklabel gpt mkpart ESP fat32 1MiB 513MiB set 1 esp on mkpart primary ext4 513MiB 100%")
        command(live, "udevadm settle && mkfs.vfat -F 32 /dev/vda1 && mkfs.ext4 -F /dev/vda2")
        command(live, "mount /dev/vda2 /mnt && mkdir -p /mnt/boot && mount /dev/vda1 /mnt/boot")
        live.sendline("kavir-install; printf '\\nINSTALL_RESULT:%s\\n' \"$?\"")
        live.expect("New username")
        live.sendline("kavirtest")
        live.expect("Hostname")
        live.sendline("kavirtest")
        live.expect("Type INSTALL KAVIR")
        live.sendline("INSTALL KAVIR")
        live.expect("Password:")
        live.sendline(PASSWORD)
        live.expect(r"INSTALL_RESULT:([0-9]+)", timeout=5400)
        if live.match.group(1) != "0":
            raise RuntimeError("Installer failed; inspect installer-vm.log")
        command(live, "test -f /mnt/etc/nixos/kavir/nix/kavir.nix && test -f /mnt/boot/loader/loader.conf")
        command(live, "umount -R /mnt && sync")
        live.sendline("poweroff")
        live.expect(pexpect.EOF, timeout=120)
    finally:
        live.close(force=True)

    offline_arguments = common.copy()
    offline_arguments[offline_arguments.index("-nic") + 1] = "none"
    installed = pexpect.spawn("qemu-system-x86_64", offline_arguments, encoding="utf-8",
                              codec_errors="replace", timeout=900)
    installed.logfile_read = evidence
    try:
        installed.expect("login:")
        installed.sendline("kavirtest")
        installed.expect("Password:")
        installed.sendline(PASSWORD)
        installed.expect(r"\$(?:\x1b\[[0-9;]*m)* ")
        command(installed, "kavir status")
        command(installed, 'test "$(ls /sys/class/net)" = lo')
        command(installed, "orca --version && test -f /run/current-system/sw/share/applications/kavir-assistant.desktop")
        command(installed, "test $(hostname) = kavirtest")
        command(installed, "echo persisted > ~/kavir-install-probe && grep -q persisted ~/kavir-install-probe")
        command(installed, "for attempt in {1..30}; do systemctl is-active --quiet ollama && break; sleep 1; done; systemctl is-active --quiet ollama")
        command(installed, "kavir model list | grep -F 'kavir-qwen3.5:0.8b (included, default)'")
        command(installed, "ollama list")
        command(installed, "kavir doctor")
        command(installed, "kavir ask 'Explain in one sentence what an operating system does.' > ~/kavir-ai-response.txt && test -s ~/kavir-ai-response.txt && cat ~/kavir-ai-response.txt", timeout=180)
        command(installed, "kavir summarize 'Kavir runs offline. It keeps the model on the device, so it works without an internet connection.' > ~/kavir-summary.txt && grep -qi Kavir ~/kavir-summary.txt && cat ~/kavir-summary.txt", timeout=180)
        command(installed, "kavir translate Spanish 'Hello, world!' > ~/kavir-translation.txt && cat ~/kavir-translation.txt && test \"$(wc -l < ~/kavir-translation.txt)\" -eq 1 && grep -Eix '¡?hola,? mundo[!.]?' ~/kavir-translation.txt", timeout=180)
        installed.sendline("sudo poweroff")
        installed.expect(r"[Pp]assword.*:")
        installed.sendline(PASSWORD)
        installed.expect(pexpect.EOF, timeout=120)
        print("PASS: first installed boot without NIC, bundled model, chat, summarization and translation", flush=True)
    finally:
        installed.close(force=True)

    offline = pexpect.spawn("qemu-system-x86_64", offline_arguments, encoding="utf-8",
                            codec_errors="replace", timeout=900)
    offline.logfile_read = evidence
    try:
        offline.expect("login:")
        offline.sendline("kavirtest")
        offline.expect("Password:")
        offline.sendline(PASSWORD)
        offline.expect(r"\$(?:\x1b\[[0-9;]*m)* ")
        command(offline, "test \"$(ls /sys/class/net)\" = lo")
        command(offline, "grep -q persisted ~/kavir-install-probe && test -s ~/kavir-ai-response.txt")
        command(offline, "for attempt in {1..30}; do kavir doctor && break; sleep 1; done; kavir doctor")
        command(offline, "kavir ask 'Explain Linux in one short sentence.' > ~/kavir-ai-offline.txt && test -s ~/kavir-ai-offline.txt && cat ~/kavir-ai-offline.txt", timeout=180)
        print("PASS: installed cold boot without NIC, user-data persistence, model persistence and offline local AI", flush=True)
    finally:
        offline.close(force=True)
        log.close()
