# Release Gate & Rollback Kit — MIT Starter

A zero-dependency, offline starter for backend, full-stack, and DevOps engineers who need a local pre-release check and a short rollback template.

This repository contains **only** the MIT starter. Paid kits are separate commercial archives.

- Public starter: https://github.com/a6304212002/release-gate-starter
- Commercial kits: https://grokbotuser62.gumroad.com/l/release-gate-rollback-kit

## Free vs Standard vs Pro

| Capability | Free MIT Starter | Standard ($39) | Pro ($49) |
| --- | --- | --- | --- |
| License | MIT | Single-company commercial | Single-company commercial |
| Local CLI | `scripts/release-gate-basic.py` | Full `cli/release_gate.py` | Policy-engine `cli/release_gate.py` |
| CHANGELOG / version alignment | Yes | Yes | Yes |
| Paired down/rollback SQL | Yes | Yes | Yes |
| Destructive SQL, env parity, diff hygiene | No | Yes | Yes |
| Strict JSON policy config and presets | No | No | Yes |
| Go/No-Go Markdown sign-off | No | No | Yes |
| GitHub Actions workflow | No | Yes | Yes |
| Cutover playbooks | Checklist + rollback template | Four playbooks | Eight playbooks |
| Failing production release drills | No | No | Thirteen drills |
| Kit version | 1.0.0 | 1.0.0 | 1.0.0 |

## What this starter includes

- `LICENSE` — MIT
- `README.md` — this file
- `QUICKSTART.md` — five-minute walkthrough
- `RELEASE_CHECKLIST.md` — concise pre-release checklist
- `ROLLBACK_PLAN_TEMPLATE.md` — concise rollback plan
- `scripts/release-gate-basic.py` — Python 3.9+ starter CLI
- `examples/README.md`
- `examples/pass-release/` — synthetic passing fixture
- `examples/fail-missing-down-sql/` — synthetic failing fixture

## Requirements

- Python 3.9 or newer
- No third-party packages
- No network access

## Run the starter gate

```bash
python3 scripts/release-gate-basic.py --version
python3 scripts/release-gate-basic.py --repo-dir examples/pass-release
python3 scripts/release-gate-basic.py --repo-dir examples/fail-missing-down-sql
```

`--version` prints `1.0.0`. A passing fixture exits `0`. A missing down migration exits `1`.

## Next step

Read `QUICKSTART.md`, then copy `RELEASE_CHECKLIST.md` and `ROLLBACK_PLAN_TEMPLATE.md` into the service you are shipping.
