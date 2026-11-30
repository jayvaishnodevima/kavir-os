"""Boot the actual development ISO in software-emulated BIOS QEMU."""
import os
import pathlib
import subprocess
import sys
import time

iso = pathlib.Path(sys.argv[1]).resolve()
log = pathlib.Path("iso-boot.log")
accelerator = "kvm" if os.access("/dev/kvm", os.R_OK | os.W_OK) else "tcg"
print("ISO boot accelerator:", accelerator, flush=True)
with log.open("wb") as output:
    process = subprocess.Popen(["qemu-system-x86_64", "-m", "4096", "-smp", "2",
        "-accel", accelerator, "-cdrom", str(iso), "-boot", "d", "-display", "none",
        "-serial", "stdio", "-monitor", "none", "-no-reboot"], stdout=output, stderr=subprocess.STDOUT)
    try:
        deadline = time.monotonic() + 900
        while time.monotonic() < deadline:
            if "KAVIR_BOOT_OK" in log.read_text(errors="replace"):
                print("PASS: actual ISO reached multi-user boot marker (BIOS, TCG)")
                break
            if process.poll() is not None:
                raise RuntimeError("QEMU exited before the boot marker; inspect iso-boot.log")
            time.sleep(2)
        else:
            raise TimeoutError("ISO did not reach boot marker within 15 minutes")
    finally:
        process.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()
