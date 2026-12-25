# Starter examples

Synthetic fixtures for `billing-api.example.com`. No live credentials.

| Directory | Expected CLI result |
| --- | --- |
| `pass-release/` | exit 0 |
| `fail-missing-down-sql/` | exit 1 |

```bash
python3 scripts/release-gate-basic.py --repo-dir examples/pass-release
python3 scripts/release-gate-basic.py --repo-dir examples/fail-missing-down-sql
```
