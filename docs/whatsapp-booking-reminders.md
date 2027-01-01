# WhatsApp booking reminders

On a schedule, find bookings in the next 24 hours and send an approved WhatsApp template reminder. Drafts only until you connect a real WhatsApp Business number.

## Import
In n8n: Workflows → Import from File → `workflows/whatsapp-booking-reminders.json`.

## Setup
1. Use an approved WhatsApp template message; free-form text only works inside the 24h window.
2. Store the access token as an n8n credential.
3. Add a sent-flag in your booking system so reminders are idempotent.

## Sample payload
See `samples/whatsapp-booking-reminders.json` — sample data only, no real people.

## Guardrails
- Placeholder URLs/credentials only; add real credentials inside n8n, never in the JSON.
- Test with the sample payload before connecting live traffic.
- Working prototype template, not a production system; add retries/logging for real use.
