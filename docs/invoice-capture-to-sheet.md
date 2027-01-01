# Invoice capture to spreadsheet

Receive parsed invoice data (e.g. from an email/OCR step), flag anything missing a vendor or total for human review, and append clean rows to a spreadsheet.

## Import
In n8n: Workflows → Import from File → `workflows/invoice-capture-to-sheet.json`.

## Setup
1. Feed this from your OCR/email parser; this template does not read PDFs itself.
2. Replace the sheet ID and use a Google credential.
3. Route the review branch to a person, not straight to payment.

## Sample payload
See `samples/invoice-capture-to-sheet.json` — sample data only, no real people.

## Guardrails
- Placeholder URLs/credentials only; add real credentials inside n8n, never in the JSON.
- Test with the sample payload before connecting live traffic.
- Working prototype template, not a production system; add retries/logging for real use.
