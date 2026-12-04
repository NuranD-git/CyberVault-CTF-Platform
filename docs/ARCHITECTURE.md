# Architecture

CyberVault uses a Flask control application and SQLite for users, password hashes, challenge definitions, solves, hints and scoring. The original report's Appendix B describes the intended VirtualBox Host-Only topology.

| Component | Role |
| --- | --- |
| Kali participant VM | Browser and authorized lab tools |
| Ubuntu CTF VM | Control application, file repository |
| Flask / TCP 8080 | Registration, authentication, progression, scoring |
| CV-02 / TCP 21 | Dedicated FTP challenge VM/service |
| CV-03 / TCP 5000 | Containerized web challenge |
| CV-06 / TCP 2222 | Containerized Linux challenge |
| CV-05 | Designed forensic challenge; evidence image excluded |

File artifacts now reside outside Flask's public static directory and are served through the existing authenticated, prerequisite-checked download handler. The Compose containers use an internal bridge with loopback-published ports by default. Actual isolation is not verified: inspect VM adapters, host forwarding, firewall, published interfaces and container egress. The earlier report depicts HTTPS, but the supplied development server does not implement TLS. Do not treat it as a production service.
