# Review request after service

When a job/appointment is marked completed, send one polite review request. Includes an eligibility check so cancelled jobs never get asked.

## Import
In n8n: Workflows → Import from File → `workflows/review-request-after-service.json`.

## Setup
1. Add a delay node (e.g. 2 hours) before sending if that fits your service.
2. Send once per job — key it on job ID to stay idempotent.
3. Never gate reviews on a positive rating; ask everyone.

## Sample payload
See `samples/review-request-after-service.json` — sample data only, no real people.

## Guardrails
- Placeholder URLs/credentials only; add real credentials inside n8n, never in the JSON.
- Test with the sample payload before connecting live traffic.
- Working prototype template, not a production system; add retries/logging for real use.
