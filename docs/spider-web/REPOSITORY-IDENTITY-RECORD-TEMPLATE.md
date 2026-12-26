Parent-Loop: #740
Claimed-Loop: 005
Claimed-Files: 1

# Spider Web — Repository Identity Record Template

Use one copy of this record per repository. This is a blank template, not an inventory result and not evidence that any repository is connected.

```yaml
repository_full_name: "OWNER/REPOSITORY"
canonical_url: "https://github.com/OWNER/REPOSITORY"
cohort: "UNASSIGNED"
default_branch: "NOT VERIFIED"
visibility: "NOT VERIFIED"

checks:
  access: "NOT RUN"
  identity: "NOT RUN"
  governance: "NOT RUN"
  automation: "NOT RUN"

last_verified_utc: null
evidence:
  access: null
  identity: null
  governance: null
  automation: null

owner_disposition: "NEEDS REVIEW"
```

## Recording rules

- Replace placeholders only from direct, repository-specific evidence.
- Keep every check at `NOT RUN` until that exact check has been executed.
- Record timestamps in UTC and link the evidence for each claimed PASS or FAIL.
- Use `STALE` or `BLOCKED` where appropriate; never convert missing evidence into PASS.
- Do not place credentials, tokens, or sensitive private-repository details in this record.

## Boundary

This template does not discover repositories, test access, assign cohorts, modify permissions, or assert connectivity. The Loop 004 evidence contract remains authoritative for verification and Owner acceptance.
