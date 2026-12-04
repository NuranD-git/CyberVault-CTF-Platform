# CyberVault — Portfolio Technical Report

**Collaborative academic project | IE3132 Penetration Testing | 2026**

## Executive summary
CyberVault is a five-member university project centered on a fictional NexaCore Solutions incident. The six-stage design provides a progressive introduction to steganography, networking, web security, cryptography, forensic analysis and Linux security. This portfolio snapshot documents the implemented Flask control platform, challenge service configurations and the maintainer's integration/testing contribution; it does not claim that the entire lab has been retested.

## Design and implementation
The control layer uses Python, Flask and SQLite for participant accounts, flag validation, scoring, hints and stage progression. File stages use controlled artifacts; service stages use FTP and containerized challenge services in an intended Host-Only environment. Original challenge difficulty progresses from easy through hard. See [architecture](ARCHITECTURE.md) and [README](../README.md) for stage and component details.

## Individual contribution
Member 5 (NuranD-git) prepared the CV-01 package, tested CV-01 end to end, documented the clean-master reset method, prepared the testing and risk tables and contribution matrix, and reviewed specification consistency. Two upstream commits document deployment integration and obsolete asset cleanup. Other team members own their respective challenge and platform design contributions. See [contributions](CONTRIBUTIONS.md).

## Security and risks
The source is deliberately vulnerable in designated challenge services. The portfolio revision externalizes lab credentials and session secrets, removes external font requests, defaults published services to loopback, requests an internal Docker bridge, and excludes the historical database and private assignment materials. Artifact downloads remain subject to authentication and stage checks; the files are no longer in the public static directory. Use only isolated authorized test systems. Main platform production hardening and actual network isolation have not been established.

## Evidence and limitations
The submitted group report contains a CV-01 test and early VM setup evidence, with later testing still planned. Upstream commit 6c81406 contains later code. On December 4, 2026, the [offline CI workflow](https://github.com/NuranD-git/CyberVault-CTF-Platform/actions/runs/47350976918) passed all 10 control-plane regression tests and syntax checks. Live service operation, reset behavior and actual network isolation remain unverified. The standalone PDF predates this CI run; see [testing evidence](TESTING.md) for the subsequent results. CV-05's image is intentionally omitted; the full challenge sequence is therefore incomplete in this copy. No student numbers, private screenshots, passwords or original databases are reproduced in this report.

## Conclusion
The project demonstrates collaborative lab design, integration, test planning, technical documentation, Git-based maintenance and security-conscious publication. It is a training artifact, not a production service or a fully validated release.

## Sources
- Original group report, *CTF Play Box Design & Implementation Documentation*, Group 22, pp. 2–13, 17–20 (private source).
- [Original repository and commit history](https://github.com/ChamikaR04/CTF_Box).
- [Snapshot 6c81406](https://github.com/ChamikaR04/CTF_Box/commit/6c814063f799d60278e51b814ed680c1de346a18).
