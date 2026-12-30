# Pedagogical and technical review

| Learning risk | Instructional response | Verification |
|---|---|---|
| Copying code without schema reasoning | Intentionally invalid booleans, names, addresses | Rejection assertions |
| Treating HTTP 200 as healthy network | Separate read-back and simulated health check | Failed-health rollback |
| Treating idempotency as retry safety | Introduce stale ETag and competing writer | No overwrite |
| Conflating NETCONF with RESTCONF | Inspect original XML and data model | Mapping exercise |
| Credential exposure | No live endpoints or secrets | Source inspection |
| Accessibility | Text, JSON, standard library, no vendor license needed | Run from clean Python environment |

Review check: inspect source and expected results; run all tests; ensure each outcome has a measurable submission; confirm optional extensions are labelled. Mock validation does not replace network-device validation. YANG syntax is illustrative; actual tooling validation is not claimed.
