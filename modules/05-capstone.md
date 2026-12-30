# 05 — Capstone: network change controller

**Time:** 3 hours. Design a safe change for a fictional research network.

Scenario: enable a new interface, rename another and keep management available. Two operators may act at the same time. A maintenance window requires explicit change approval and evidence of recovery.

1. Define three desired-state variants: valid, invalid (duplicate IP), and valid with injected health failure.
2. Write testable acceptance criteria for change, no-change, rejected input, stale update and rollback.
3. Run tests and capture output without credentials.
4. Submit plan and evidence, identify risk not covered by simulator (physical link, protocol convergence, QoS, role access).
5. Propose a post-change workflow for a real network using read-only prechecks, maintenance approval and vendor-supported rollback. Do not connect to any external device.

| Requirement | Acceptance |
|---|---|
| Intent validation | Distinguishes booleans and strings; catches duplicate keys |
| Idempotency | Second identical intent does not change version |
| Change safety | Dry-run non-mutating; stale version never overwrites |
| Verification | Positive and injected failure cases |
| Rollback | Version guarded; failed rollback escalated |

Extension: model a multi-device change. Explain why atomicity per device is not global atomicity and design an explicit partial-failure recovery plan.
