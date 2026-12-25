# Pre-release checklist (MIT starter)

Service: `billing-api.example.com`  
Release version: `1.4.0`  
Owner: `release-captain@example.com`

- [ ] `VERSION` matches the latest `CHANGELOG.md` heading
- [ ] Every forward SQL migration has a paired down/rollback file
- [ ] Down files contain real reverse SQL, not only comments
- [ ] Staging deploy completed on the same artifact that will go to production
- [ ] Rollback owner is named and reachable
- [ ] Backup or snapshot identifier is recorded
- [ ] Health check URL is documented (`https://billing-api.example.com/health`)
- [ ] Abort criteria are written down before cutover starts
- [ ] `python3 scripts/release-gate-basic.py --repo-dir .` exits 0
