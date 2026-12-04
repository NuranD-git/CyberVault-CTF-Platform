# CyberVault — CTF Training Platform

**Collaborative academic cybersecurity project | IE3132 Penetration Testing | 2026**

CyberVault is a six-stage Capture the Flag training lab built around a fictional incident at NexaCore Solutions. Participants progress from file and network investigation to web security, cryptography, digital forensics and Linux system security.

> **Educational lab only.** This repository includes deliberately vulnerable services and challenge spoilers. Never deploy it on the public internet, a production host or an institutional network. Runtime isolation must be validated before use.

## Project highlights

- Flask and SQLite control platform with registration, login, password hashing, stage progression, flag validation, hints, scoring and artifact downloads.
- Six progressive challenges across six cybersecurity domains.
- File-based artifacts, an FTP service and two Docker-based challenge environments. CV-05 is documented but its image is deliberately omitted.
- Documented testing strategy, risk assessment, reset procedures and team responsibilities.

## Challenge roadmap

| Stage | Challenge | Domain | Difficulty |
| --- | --- | --- | --- |
| CV-01 | Hidden Message | Steganography | Easy |
| CV-02 | Network Trail | Networking | Easy |
| CV-03 | Web Gateway | Web security | Moderate |
| CV-04 | Encrypted Note | Cryptography | Moderate |
| CV-05 | Deleted Evidence | Digital forensics | Moderate–Hard |
| CV-06 | Final Server | Linux system security | Hard |

## Architecture

```mermaid
flowchart TD
  P[Participant VM] --> F[Flask control platform]
  F --> D[(SQLite)]
  F --> A[File artifacts: CV-01, CV-04, CV-05]
  P --> N[Isolated lab network]
  N --> T[CV-02 FTP]
  N --> W[CV-03 Web gateway]
  N --> S[CV-06 Final server]
```

Intended architecture; isolation and full end-to-end behavior have not been revalidated for this portfolio copy.

## My contribution

**NuranD-git — Integration, Testing & Documentation (Member 5)**

- Prepared the CV-01 downloadable challenge package, performed its documented end-to-end test and documented recovery from a clean master image.
- Created the testing and risk tables, contribution matrix and appendix structure.
- Reviewed consistency across the six challenge specifications.
- Committed deployment integration and obsolete asset cleanup in the original group repository.

See [individual contributions](docs/CONTRIBUTIONS.md) for attribution and evidence.

## Technology stack

Python, Flask, SQLite, HTML/CSS/JavaScript, Docker Compose, Ubuntu Server, Kali Linux, VirtualBox, Bash and vsftpd. The design also identifies ExifTool, Nmap, Burp Suite, CyberChef and forensic tools for the educational exercises.

## Repository guide

- [Architecture](docs/ARCHITECTURE.md)
- [Deployment and prerequisites](docs/DEPLOYMENT.md)
- [Security and publication review](docs/SECURITY.md)
- [Testing and current limitations](docs/TESTING.md)
- [Team attribution and original commits](docs/CONTRIBUTIONS.md)
- [Portfolio technical report (Markdown)](docs/TECHNICAL-REPORT.md)
- [Portfolio technical report (PDF, 5 pages)](reports/CyberVault-CTF-Platform-Technical-Report.pdf)

## Automated validation

[![Offline validation](https://github.com/NuranD-git/CyberVault-CTF-Platform/actions/workflows/offline-validation.yml/badge.svg)](https://github.com/NuranD-git/CyberVault-CTF-Platform/actions/workflows/offline-validation.yml)

On December 4, 2026, the [verified CI run](https://github.com/NuranD-git/CyberVault-CTF-Platform/actions/runs/47350976918) passed all 10 offline control-plane regression tests, Python compilation checks and shell syntax checks. These tests use temporary databases and Flask's test client without deploying vulnerable services. See [testing evidence](docs/TESTING.md) for the scope and outstanding checks. The standalone PDF documents the earlier portfolio snapshot; this README and testing document record the subsequent CI results.

## Implementation status

The group report documents six challenge designs, early environment setup and CV-01 testing. The later source snapshot contains the Flask platform, FTP configuration and Docker challenge code. The full six-stage runtime test, reset behavior and network isolation have not been independently revalidated. CV-05 is retained as a documented stage, but its forensic image is intentionally omitted at the maintainer's request. The normal six-stage progression cannot be completed in this snapshot without that image; no completion is claimed. Challenge flags in source and artifacts are fictional lab values, not authentication credentials; this repository is not a spoiler-free player distribution.

## Attribution

Original collaborative project: [ChamikaR04/CTF_Box](https://github.com/ChamikaR04/CTF_Box). Portfolio snapshot based on [master commit 6c81406](https://github.com/ChamikaR04/CTF_Box/commit/6c814063f799d60278e51b814ed680c1de346a18), with team redistribution permission confirmed by the portfolio maintainer. Original team history remains upstream; this independent copy excludes old databases and private assignment material. Portfolio changes include configurable lab credentials, loopback defaults, offline fonts, protected artifact storage and an internal Docker network. No new open-source license is asserted.

