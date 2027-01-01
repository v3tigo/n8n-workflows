# Support ticket triage

Triage incoming support requests: simple keyword urgency check first, alert a human for high priority, and create the ticket either way. Swap the code node for an AI classifier if you want, with the keyword rule as fallback.

## Import
In n8n: Workflows → Import from File → `workflows/support-ticket-triage.json`.

## Setup
1. Tune the urgency keywords to your product.
2. Keep a human in the loop for refunds/account changes.
3. Log the classification so you can audit mistakes.

## Sample payload
See `samples/support-ticket-triage.json` — sample data only, no real people.

## Guardrails
- Placeholder URLs/credentials only; add real credentials inside n8n, never in the JSON.
- Test with the sample payload before connecting live traffic.
- Working prototype template, not a production system; add retries/logging for real use.
