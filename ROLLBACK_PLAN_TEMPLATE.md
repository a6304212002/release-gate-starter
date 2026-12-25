# Rollback plan template (MIT starter)

- Service: `billing-api.example.com`
- Release: `1.4.0`
- Rollback owner: `release-captain@example.com`
- Previous artifact: `billing-api-1.3.0`
- Backup / snapshot id: `snap-example-20260101`

## Abort triggers

Stop the rollout and roll back if any of these stay true for five minutes:

- HTTP error rate above 2%
- p99 latency above 800 ms
- Queue depth above 5000

## Steps

1. Freeze further deploys.
2. Shift traffic to the previous artifact.
3. If the schema change is incompatible, apply the paired down migration.
4. Confirm health at `https://billing-api.example.com/health`.
5. Record the incident timeline in the release log.

## Verification

- [ ] Error rate recovered
- [ ] Latency recovered
- [ ] Queue depth recovered
- [ ] Down migration applied or declared unnecessary
