# Deployment prerequisites and safe operation

Use only disposable, authorized VMs. The default settings are for local access on the server. Obtain dependencies or build images before disconnecting any temporary update network. Do not bridge vulnerable services to a home, campus, corporate or public network.

1. Create an isolated Host-Only virtual network. Use a separate dedicated VM for CV-02; its setup changes hostname and FTP configuration and disables SSH. Never run that script on a general-purpose server.
2. Copy the root .env.example to a local .env and supply distinct freshly generated session keys and lab-only passwords. Never use real passwords. Leave CTF_BIND_IP at 127.0.0.1 unless using a verified Host-Only address with firewall rules allowing only the participant VM.
3. Install the root Python requirements in a virtual environment and run the main application from the project directory. A new SQLite database is initialized locally on first run. It is ignored by Git.
4. For the two Docker services, use the local root environment file explicitly with Compose (from the cybervault directory). Review the rendered configuration locally without sharing its secrets. Compose requires the CV03 and CV06 environment variables.
5. CV-02 defaults to a loopback listener; only set CV02_BIND_IP to a verified isolated interface. Use a disposable VM console for setup and recovery.

Before participant testing, verify listening sockets, inbound firewall rules, VM adapters, no unintended NAT or bridged connectivity, and blocked outbound routes. An internal Docker bridge is not by itself proof of full host or VM isolation. Localhost mapping plus an internal network may behave differently across Docker versions; verify actual service availability.

CV-05's evidence image is intentionally not distributed. The stage remains in the design and progression; later stages cannot normally be unlocked through CV-05 in this snapshot. The repository is a partial runnable lab, not a verified complete six-stage release. Reset service containers with a clean rebuild/recreation and reset file challenges using approved clean masters; test resets before participant use.
