# Lead intake to CRM

Capture a website/form lead, validate it, create/update a CRM contact and notify sales. Duplicate emails should update rather than create a second contact.

## Import
In n8n: Workflows → Import from File → `workflows/lead-intake-to-crm.json`.

## Setup
1. Point your form webhook at the Webhook node URL.
2. Replace the CRM URL and add your CRM credential in n8n (never paste keys into the JSON).
3. Map your CRM's field names in the HTTP node body.

## Sample payload
See `samples/lead-intake-to-crm.json` — sample data only, no real people.

## Guardrails
- Placeholder URLs/credentials only; add real credentials inside n8n, never in the JSON.
- Test with the sample payload before connecting live traffic.
- Working prototype template, not a production system; add retries/logging for real use.
