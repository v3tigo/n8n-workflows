# Meeting follow-up actions

Take meeting notes/transcript text, pull out lines marked Action:/Todo:, create tasks, and draft (not auto-send, unless you choose) a follow-up summary.

## Import
In n8n: Workflows → Import from File → `workflows/meeting-follow-up.json`.

## Setup
1. Review the summary draft before it goes to clients.
2. Map owners/dates in the code node if your notes follow a format.
3. Keep transcripts access-controlled; they often contain sensitive detail.

## Sample payload
See `samples/meeting-follow-up.json` — sample data only, no real people.

## Guardrails
- Placeholder URLs/credentials only; add real credentials inside n8n, never in the JSON.
- Test with the sample payload before connecting live traffic.
- Working prototype template, not a production system; add retries/logging for real use.
