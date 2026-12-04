# Testing evidence and validation checklist

The group report records an end-to-end CV-01 test on September 19, 2026, and a reset procedure on September 22 (p. 10). Appendix E describes early VM setup, and the full pass/fail table on p. 12 is unfilled. Later upstream code exists, but this is not proof of a successful six-stage run.

| Check | Status |
| --- | --- |
| Original CV-01 challenge test | Documented in group report |
| Registration, login, invalid login | Passed — offline regression tests |
| Correct/incorrect flag and duplicate solves | Passed — offline regression tests |
| Stage gating and authorized artifact downloads | Passed — tested control-plane cases |
| Hint deduction and scoreboard | Passed — offline regression tests |
| CV-02 FTP, CV-03 and CV-06 service reachability | Pending isolated runtime validation |
| CV-05 evidence recovery | Not available: image excluded |
| Full progression | Blocked by omitted CV-05 asset |
| Reset/recovery | Pending |
| Host-only binding and denied egress | Pending |
| Logging and repeat/concurrent use | Pending |

Do not mark pending tests as passed until results are recorded in an authorized isolated VM. Test with disposable fictional accounts and redact credentials and personal identifiers from evidence.

## Repeatable offline checks

Run `python -m unittest discover -s tests -v` after installing the declared requirements in a disposable Python environment. The suite uses Flask's test client, temporary SQLite databases and fictional accounts; it does not listen on a network interface or run any vulnerable challenge service. Syntax checks cover both Python applications and the shell scripts. The automated workflow records actual pass/fail results. The offline checks are not a substitute for isolated service deployment tests.

## Verified CI evidence — December 4, 2026

- [Successful workflow run 47350976918](https://github.com/NuranD-git/CyberVault-CTF-Platform/actions/runs/47350976918), source commit `f3f3c3774313280458b7e6b84f185c96245841b4`.
- 10 tests executed, 10 passed, 0 failed; reported test duration 1.869 seconds.
- Python 3.11 environment and dependency installation succeeded; both application modules and the test suite compiled, and both shell scripts passed syntax checks.
- Covered: database initialization, authenticated route restrictions, registration and password hashing, login/logout, stage gating, flag validation and duplicate score prevention, hint deduction, scoreboard, artifact access and graceful handling of the excluded CV-05 image.

No FTP/SSH service, challenge container, live server, VM firewall or network isolation test was executed by this workflow. Full six-stage gameplay remains unavailable without the omitted asset. The repository is shared as educational source code, not a hosted service.
