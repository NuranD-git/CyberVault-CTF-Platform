# CyberVault service challenges

These two components are intentionally vulnerable educational services, not production software. Use a dedicated, disposable Ubuntu VM with a verified Host-Only network; never expose them to the Internet or institutional networks.

See [deployment](../docs/DEPLOYMENT.md) and [security](../docs/SECURITY.md). Set fresh independent lab credentials and session keys in a local ignored environment file. The Compose configuration defaults to loopback-published ports and requests an internal bridge; verify actual reachability and egress on your Docker version before use. Original challenge design credit belongs to Member 4 of Group 22. Challenge solutions and flags are fictional and are visible in the source. No original player credentials or database are included.
