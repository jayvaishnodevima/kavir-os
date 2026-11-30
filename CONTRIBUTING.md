# Contributing to Kavir OS

Fork the repository, create a focused branch, make your change, run `python3 -m unittest discover -s tests -v`, and open a pull request. Explain the problem, behavior change, and validation. Never commit credentials or model weights.

For Nix changes, evaluate and build the live ISO on x86_64 Linux, then report the VM or hardware boot result. Do not label images stable without release-gate evidence. Good first contributions include accessibility, documentation, intent tests, and hardware reports. Discuss privileged actions, telemetry, installers, and new dependencies before implementation.

By submitting code, you agree to license your original contribution under this repository's MIT license. Respectful, constructive collaboration is expected. Report security issues privately as described in SECURITY.md.
