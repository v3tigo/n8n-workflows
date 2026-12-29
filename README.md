# n8n Workflows

Four prototype n8n workflows, built with AI assistance. Test data only.

## Status

All four imported into n8n 2.49.9 without errors (29 December 2026). Importing is **not** an end-to-end test: they have not been run with real credentials as part of that check.

| Workflow | What it is designed to do | Needs | End-to-end run |
| --- | --- | --- | --- |
| [Shared error workflow](https://github.com/v3tigo/n8n-error-workflow) `00` | On a workflow error, post to Slack and log to Google Sheets | Slack, Sheets | Not confirmed |
| [GitHub PR to Slack](https://github.com/v3tigo/n8n-github-pr-to-slack) `07` | Receive a GitHub webhook, classify the event and route a Slack message | GitHub webhook, Slack | Not confirmed |
| [Support ticket triage](https://github.com/v3tigo/n8n-support-ticket-triage) `09` | Validate and redact a ticket, classify it with OpenAI, log it, escalate to a human if needed | Header auth, OpenAI, Sheets, Slack | Not confirmed |
| [Receipt to Google Sheets](https://github.com/v3tigo/n8n-receipt-to-sheets) `12` | Take receipts from Gmail or Drive, extract fields with OpenAI, deduplicate, send doubtful ones to review | Gmail, Drive, OpenAI, Sheets, Slack | Not confirmed |

The workflow files are linked above while they are being moved into this repository.

## Setup
1. In n8n, import the JSON file.
2. Replace each `REPLACE_WITH_...` credential with your own.
3. Set your Slack channels and spreadsheet, then test with sample data before publishing.

## Limitations
- No automated tests or recorded demo.
- Redaction and AI extraction can miss things; keep human review.
