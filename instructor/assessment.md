# Evaluation plan and worked answers

| Criterion | Points | Full credit evidence |
|---|---:|---|
| Intent and schema | 20 | Correct representation, negative cases, normalization |
| API behavior | 20 | Explains statuses, conditional writes, safe retries |
| Model-driven protocols | 15 | Distinguishes YANG, NETCONF, RESTCONF and operational state |
| Change lifecycle | 25 | Verified dry-run/apply/no-change/rollback/conflict |
| Testing and documentation | 20 | Runs tests, adds a negative regression case, documents limitations |

Pre-course questions: What is JSON boolean? What is GET versus PUT? Why store intent in Git? Post-course use a distinct fixture and evaluate transfer rather than memorized output.

Worked answers: reordered list has no change; string "false" is not a boolean; stale etag requires refreshing rather than overwriting; failed health check restores state only if version matches; operational state is not always configured state. Candidate datastore may not exist on particular NETCONF servers. A mocked success proves logic, not network performance.

Submit intent, plan, test logs and concise engineering rationale. Grade full/partial/no evidence for each criterion. Separate group implementation from individual oral explanation.
