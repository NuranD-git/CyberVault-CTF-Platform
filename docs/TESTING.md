# Testing evidence and validation checklist

The group report records an end-to-end CV-01 test on September 19, 2026, and a reset procedure on September 22 (p. 10). Appendix E describes early VM setup, and the full pass/fail table on p. 12 is unfilled. Later upstream code exists, but this is not proof of a successful six-stage run.

| Check | Status |
| --- | --- |
| Original CV-01 challenge test | Documented in group report |
| Registration, login, invalid login | Pending runtime validation of portfolio copy |
| Correct/incorrect flag and duplicate solves | Pending |
| Stage gating and authorized artifact downloads | Pending |
| Hint deduction and scoreboard | Pending |
| CV-02 FTP, CV-03 and CV-06 service reachability | Pending isolated runtime validation |
| CV-05 evidence recovery | Not available: image excluded |
| Full progression | Blocked by omitted CV-05 asset |
| Reset/recovery | Pending |
| Host-only binding and denied egress | Pending |
| Logging and repeat/concurrent use | Pending |

Do not mark pending tests as passed until results are recorded in an authorized isolated VM. Test with disposable fictional accounts and redact credentials and personal identifiers from evidence.

## Repeatable offline checks

Run `python -m unittest discover -s tests -v` after installing the declared requirements in a disposable Python environment. The suite uses Flask's test client, temporary SQLite databases and fictional accounts; it does not listen on a network interface or run any vulnerable challenge service. Syntax checks cover both Python applications and the shell scripts. The automated workflow records actual pass/fail results when GitHub Actions is available. No runtime pass is claimed until an execution result is observed.
