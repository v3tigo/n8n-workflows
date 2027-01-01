# n8n Workflow Templates

Importable n8n workflow templates for common business automations, each with a
setup guide and a sample payload. Working prototype templates on sample data —
placeholder URLs and credentials only, nothing here talks to a real account
until you connect your own.

New here? Start with the [demo walkthrough](DEMO.md).

## Template library (`workflows/`)

| Workflow | What it does | Guide |
|---|---|---|
| [Lead intake to CRM](workflows/lead-intake-to-crm.json) | Validate a form lead, create a CRM contact, notify sales | [docs](docs/lead-intake-to-crm.md) |
| [WhatsApp booking reminders](workflows/whatsapp-booking-reminders.json) | Scheduled reminders for bookings in the next 24h | [docs](docs/whatsapp-booking-reminders.md) |
| [Invoice capture to spreadsheet](workflows/invoice-capture-to-sheet.json) | Flag incomplete invoices for review, append clean rows | [docs](docs/invoice-capture-to-sheet.md) |
| [Support ticket triage](workflows/support-ticket-triage.json) | Keyword urgency check, alert on high priority, create ticket | [docs](docs/support-ticket-triage.md) |
| [Review request after service](workflows/review-request-after-service.json) | One review request after a completed job | [docs](docs/review-request-after-service.md) |
| [Abandoned cart recovery](workflows/abandoned-cart-recovery.json) | Single recovery email for carts idle 2h+ | [docs](docs/abandoned-cart-recovery.md) |
| [Meeting follow-up actions](workflows/meeting-follow-up.json) | Extract Action:/Todo: lines into tasks + summary draft | [docs](docs/meeting-follow-up.md) |
| [Global error handler](workflows/global-error-handler.json) | Error workflow: alert + incident log for silent failures | [docs](docs/global-error-handler.md) |

Each template has a matching sample payload in `samples/` — test with that
before connecting live traffic.

## Original workflows (repo root)

Four earlier prototype workflows. All four imported into n8n 2.49.9 without
errors (29 December 2026). Importing is **not** an end-to-end test: they have
not been run with real credentials as part of that check.

| Workflow | What it is designed to do | Needs | End-to-end run |
| --- | --- | --- | --- |
| [Shared error workflow](00-error-workflow.json) `00` | On a workflow error, post to Slack and log to Google Sheets | Slack, Sheets | Not confirmed |
| [GitHub PR to Slack](07-github-pr-to-slack.json) `07` | Receive a GitHub webhook, classify the event and route a Slack message | GitHub webhook, Slack | Not confirmed |
| [Support ticket triage](09-support-ticket-triage.json) `09` | Validate and redact a ticket, classify it with OpenAI, log it, escalate to a human if needed | Header auth, OpenAI, Sheets, Slack | Not confirmed |
| [Receipt to Google Sheets](12-receipt-to-sheets.json) `12` | Take receipts from Gmail or Drive, extract fields with OpenAI, deduplicate, send doubtful ones to review | Gmail, Drive, OpenAI, Sheets, Slack | Not confirmed |

```mermaid
flowchart LR
    A[Trigger: webhook / schedule / error] --> B[Validate + guardrails]
    B --> C{Needs a human?}
    C -- yes --> D[Alert / review queue]
    C -- no --> E[CRM / sheet / ticket]
    A -. failure .-> F[Global error handler]
```

## Quickstart

1. In n8n: Workflows → Import from File → pick a file from `workflows/`
   (or a numbered file at the root).
2. Follow its guide in `docs/`; replace placeholder URLs and each
   `REPLACE_WITH_...` credential inside n8n (never paste keys into the JSON).
3. Test with the matching payload in `samples/` before live traffic.

## Validation

Every workflow JSON in this repo (templates + numbered root workflows) is
checked in CI: it parses, node connections reference existing nodes, every
non-trigger node is reachable, credential ids are `REPLACE_WITH_...`
placeholders only, and no secret-looking strings are present.

Run it locally (no n8n needed, Python 3.11+ stdlib only):

```bash
python3 scripts/validate_workflows.py
python3 -m unittest discover -s tests
```

Real output from a local run:

```text
OK  workflows/abandoned-cart-recovery.json
OK  workflows/global-error-handler.json
OK  workflows/invoice-capture-to-sheet.json
OK  workflows/lead-intake-to-crm.json
OK  workflows/meeting-follow-up.json
OK  workflows/review-request-after-service.json
OK  workflows/support-ticket-triage.json
OK  workflows/whatsapp-booking-reminders.json
OK  00-error-workflow.json
OK  07-github-pr-to-slack.json
OK  09-support-ticket-triage.json
OK  12-receipt-to-sheets.json
12 workflows, 0 errors
```

## Guardrails

- Placeholder credentials only; the validator fails on a real-looking
  credential id or secret-looking string.
- Human-in-the-loop where it matters: invoice review branch, meeting summary
  drafts, high-priority support alerts.
- Idempotency notes in each guide (send once per job/cart/booking).
- Drafts and payloads only where sending would affect people, until you
  connect your own accounts and approve the flow.

## Status and limitations

Prototype template library, tested by structural validation (JSON shape,
node connections, placeholder-only config) rather than against live accounts.
Redaction and AI extraction in the numbered workflows can miss things; keep
human review. Roadmap: end-to-end runs with test credentials recorded per
workflow, retry/backoff patterns per template, Make and Zapier equivalents.
