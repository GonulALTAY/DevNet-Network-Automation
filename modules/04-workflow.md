# 04 — Reproducible automation and change safety

**Time:** 3 hours.

A robust management pipeline separates intent, planning, approval, apply and verify. The original lab's apply function reads a versioned snapshot, calculates the plan, performs dry-run by default, and writes only after explicit approval. Verification checks a simulated health condition. If it fails, the tool restores the snapshot only with the post-write version. A stale version during rollback is an escalation condition, not justification for overwriting someone else's change.

## Lab experiment

- Baseline: inspect existing state and store version.
- Dry-run: no mutation. Show planned operations.
- Apply: explicitly approve, conditional write with snapshot version.
- Verify: compare expected and actual state, then evaluate an external health condition. The provided health function is a teaching stand-in.
- Failure injection: health check returns false; confirm restoration.
- Concurrency: another writer changes the resource; stale conditional update fails without overwriting.
- Idempotency: run same intent twice; second run returns no change.

## Tooling comparison

Python is useful for explicit control and testable logic; declarative tools such as Ansible express desired tasks and can use check mode where supported. Device modules vary in check-mode support. NETCONF transactions may provide capabilities not present in generic REST APIs. Git stores intent and reviewed diffs, not live credentials. CI can validate schema/unit tests before deployment; actual deployment should require controlled approval plus inventory segmentation.

**Evidence:** regression tests, version record, plan diff, before/after state and post-condition. Never claim operational uptime from mock results.
