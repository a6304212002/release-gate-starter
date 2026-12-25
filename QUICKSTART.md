# Five-minute quickstart

All examples use synthetic data for `billing-api.example.com`.

## 1. Confirm the CLI version

```bash
python3 scripts/release-gate-basic.py --version
```

Expected output:

```
1.0.0
```

## 2. Run the passing fixture

```bash
python3 scripts/release-gate-basic.py --repo-dir examples/pass-release
```

Expected: `RELEASE GATE: PASS` and exit code `0`.

The fixture contains:

- `VERSION` = `1.4.0`
- `CHANGELOG.md` with latest heading `## [1.4.0]`
- `migrations/001_create_accounts.up.sql`
- `migrations/001_create_accounts.down.sql`

## 3. Run the failing fixture

```bash
python3 scripts/release-gate-basic.py --repo-dir examples/fail-missing-down-sql
```

Expected: `RELEASE GATE: FAIL` and exit code `1` because the down file is absent.

## 4. Point the CLI at your service

```bash
python3 scripts/release-gate-basic.py \
  --repo-dir /path/to/your-service \
  --migrations-dir /path/to/your-service/migrations
```

The starter checks:

1. `VERSION` matches the latest `## [X.Y.Z]` heading in `CHANGELOG.md`
2. Every forward `*.sql` / `*.up.sql` migration has a paired `*.down.sql` or `*.rollback.sql`

## 5. Fill the templates

Copy `RELEASE_CHECKLIST.md` and `ROLLBACK_PLAN_TEMPLATE.md`. Replace the example host `billing-api.example.com` and the example contact `release-captain@example.com` with your own non-production notes first, then with the real on-call roster in your private repo.
