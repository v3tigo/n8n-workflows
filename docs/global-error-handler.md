# Global error handler

Attach as the Error Workflow for your other workflows: formats the failure, alerts the team, and logs an incident record so silent failures stop being silent.

## Import
In n8n: Workflows → Import from File → `workflows/global-error-handler.json`.

## Setup
1. In each workflow's settings, set Error Workflow to this one.
2. Include the execution link in the alert for fast debugging.
3. Test it by forcing a failure in a copy, not in production.

## Sample payload
See `samples/global-error-handler.json` — sample data only, no real people.

## Guardrails
- Placeholder URLs/credentials only; add real credentials inside n8n, never in the JSON.
- Test with the sample payload before connecting live traffic.
- Working prototype template, not a production system; add retries/logging for real use.
