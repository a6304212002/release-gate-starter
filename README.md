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
| Failing production release drills | No | No | Pro drill suite |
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

## Related tools

Other free starters:

- [Inbound Lead Desk for n8n (free starter)](https://github.com/a6304212002/inbound-lead-desk-free): free n8n workflows for intake, validation, deduplication, rule-based scoring, and overdue follow-up reminders for your own inbound leads.
- [Invoice Inbox Ledger for n8n (free starter)](https://github.com/a6304212002/invoice-inbox-ledger-free): free n8n workflows that archive invoice and receipt emails, keep a Google Sheets ledger, and send a monthly missing-invoice reminder.
- [AI Coding Guardrails Kit (free starter)](https://github.com/a6304212002/agent-guardrails-starter): free MIT starter with plain-text AI coding guardrail rules and a zero-dependency Python pre-commit checker.
- [Support Inbox Desk for n8n (free starter)](https://github.com/a6304212002/support-inbox-desk-free): free self-hosted n8n starter that triages support mail with deterministic rules, writes a ticket row, and creates a Gmail draft for review.
- [On-Call & Incident Command Kit (free starter)](https://github.com/a6304212002/incident-command-starter): free MIT starter with a first 10 minutes response card, a short severity table, a blank postmortem template, and one synthetic timeline.
- [Database Incident Runbook Kit (free starter)](https://github.com/a6304212002/db-incident-starter): free MIT starter with a first-10-minutes triage card and one small read-only quick-health SQL check each for PostgreSQL and MySQL.
- [Git Disaster Recovery Kit (free starter)](https://github.com/a6304212002/git-recovery-starter): free MIT starter with a read-only snapshot script and a recovery command card for the first hour after losing work in Git.

Paid kits and APIs:

- [Inbound Lead Desk for n8n](https://grokbotuser62.gumroad.com/l/inbound-lead-desk-n8n): paid Standard and Pro packs that add owner assignment, follow-up deadlines, reply drafts, and a weekly summary.
- [Invoice Inbox Ledger for n8n](https://grokbotuser62.gumroad.com/l/invoice-inbox-ledger-n8n): paid Standard and Pro packs with vendor rules, Drive watch-folder intake, and monthly summaries.
- [AI Coding Guardrails Kit](https://grokbotuser62.gumroad.com/l/ai-coding-guardrails-kit): paid Standard and Pro packs with larger rule libraries, a CLI runner, and setup guides.
- [Support Inbox Desk for n8n](https://grokbotuser62.gumroad.com/l/support-inbox-desk-n8n): paid Standard and Pro packages for support ticket triage, including a daily open-ticket digest.
- [Email DNS Audit API](https://rapidapi.com/lopsidedbrittlestar/api/email-domain-security-dns-audit-api): checks a domain's email authentication and DNS security records.
- [OpenAPI Breaking-Change Diff API](https://rapidapi.com/lopsidedbrittlestar/api/openapi-breaking-change-diff-api): compares two OpenAPI specs and reports breaking changes.

## Support

Contact the seller through the Gumroad product page or your Gumroad receipt.

## Related Field Guides & Companion Kits

- [OpenAPI breaking-change CI gate: field guide](https://github.com/a6304212002/dev-incident-tools/blob/main/guides/05-openapi-breaking-change-ci-gate.md)
- [All field guides](https://github.com/a6304212002/dev-incident-tools/tree/main/guides)
- Companion MIT starters:
  - [Git Recovery Starter](https://github.com/a6304212002/git-recovery-starter)
  - [Database Incident Starter](https://github.com/a6304212002/db-incident-starter)
  - [Incident Command Starter](https://github.com/a6304212002/incident-command-starter)
  - [Container Incident Starter](https://github.com/a6304212002/container-incident-starter)
