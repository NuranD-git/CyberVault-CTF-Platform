# Security and publication review

**Intentional vulnerabilities are restricted to disposable educational lab components. Do not deploy CyberVault publicly.** This is not a hardened platform.

- Configuration: main Flask secret remains required; CV-03 session key and demonstration passwords are required via environment variables; CV-06 password is set at container startup, not baked into the image. Use separate random values and do not share rendered Compose configurations or container inspection output.
- Network: main app and FTP default to loopback; Docker publishes on loopback unless explicitly configured otherwise and requests an internal bridge. The service process inside a container may bind to all container interfaces. Verify VM/firewall isolation independently. Never select 0.0.0.0 or a production LAN address.
- Privacy: no historical SQLite database, personal student identifiers, original academic report, private screenshots or CV-05 disk image are imported. The original CTF image and encrypted note are fictional challenge assets; their designed clues remain intact.
- Offline UI: external font requests removed; local font fallbacks remain.
- Spoilers: static challenge flags and intended vulnerability definitions remain visible for educational reproducibility, not real secrets. Do not reuse challenge values as credentials or publish a competitive answer key without permission.
- Remaining hardening: main platform is a development application with no demonstrated TLS, CSRF defenses, rate limits, comprehensive audit logging or production security validation. Runtime isolation and reset tests remain outstanding. Public source-code availability is not authorization to deploy these services publicly. The maintainer confirmed team redistribution permission; respect any applicable coursework restrictions.

## Publication review — December 4, 2026

The current portfolio tree excludes the historical database, live environment files and original private report. The [offline CI run](https://github.com/NuranD-git/CyberVault-CTF-Platform/actions/runs/47350976918) passed all 10 control-plane regression tests and syntax checks. Docker bind-address overrides remain a configuration risk; use loopback or a verified isolated lab address only. Actual service isolation, dependency vulnerability auditing and production hardening have not been established. This is a limited repository review, not a security certification.

Original group repository was not modified. Prior upstream history may contain old database files; their absence from this independent snapshot does not erase them upstream.
