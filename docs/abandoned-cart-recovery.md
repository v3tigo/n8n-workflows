# Abandoned cart recovery

Periodically pull carts abandoned for over 2 hours and send a single recovery email with the checkout link. Stop the sequence as soon as an order is placed.

## Import
In n8n: Workflows → Import from File → `workflows/abandoned-cart-recovery.json`.

## Setup
1. Check consent/marketing rules for your region before sending.
2. Cap at 1-2 reminders; more reads as spam.
3. Exclude carts that converted after the fetch.

## Sample payload
See `samples/abandoned-cart-recovery.json` — sample data only, no real people.

## Guardrails
- Placeholder URLs/credentials only; add real credentials inside n8n, never in the JSON.
- Test with the sample payload before connecting live traffic.
- Working prototype template, not a production system; add retries/logging for real use.
