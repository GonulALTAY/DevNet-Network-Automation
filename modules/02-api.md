# 02 — API interaction, HTTP and safe error handling

**Time:** 3 hours.

An API contract defines resources, allowed methods, representations, error semantics and authorization. GET reads; PUT can replace the target resource and should have an idempotent intended effect; PATCH changes part of a resource (semantics depend on patch format). A successful transport request does not prove service health. Model a safe workflow with GET, plan, explicit approval, conditional write, and post-change verification.

| Condition | Typical status | Appropriate client response |
|---|---:|---|
| Successful GET/PUT in this mock | 200 | Validate representation and verify state |
| Invalid payload | 400 | Fix input; do not retry blindly |
| Unknown resource | 404 | Confirm inventory and resource path |
| Stale conditional version | 412 | Refresh state, recompute plan, obtain approval |
| Missing If-Match (mock policy) | 428 | Obtain current state/version |
| Unsupported method | 405 | Check interface contract |
| Transient rate limit / service failure (conceptual) | 429 / 503 | Bounded retry with backoff if safe |

A real device uses authenticated encrypted transport, authorization and certificate verification. Never embed passwords or tokens in a repo. Keep configuration and credentials separate, avoid logging secrets, use least privilege. After a timeout, read current state before retrying a change; network uncertainty is not proof of failure.

## Lab

Use MockAPI.request("GET", "/interfaces"), inspect body and etag, provide it as if_match on PUT. Then use an old etag to simulate concurrent writers. Observe 412 and assert no state mutation. Invalid JSON examples are represented by invalid Python data structures in this in-process exercise; real clients must also handle content type, parsing failures and transport timeouts.

**Exit ticket:** distinguish idempotency of PUT from permission to blindly retry it while another operator changes the same resource.
