# Demo — Import & Test Walkthrough

Back to the [README](README.md) for status and limitations.

**Status, honestly:** all four workflows imported into n8n 2.49.9 without
errors (29 December 2026). Importing is **not** an end-to-end test — they have
not been run with real credentials as part of that check. This walkthrough is
how to test each one yourself with test accounts. Test data only; never paste
real credentials into the JSON files.

## Import (same for every workflow)

1. In n8n: **Workflows → Import from file**, choose the JSON.
2. Open each node with a credential and replace the `REPLACE_WITH_...`
   placeholder with your own test credential.
3. Set your test Slack channel / spreadsheet IDs where the nodes ask.
4. Use **Execute workflow** / the webhook **Test URL** with the sample
   payloads below before activating anything.

## 00 — Shared Error Workflow (`00-error-workflow.json`)

Nodes: `Error Trigger → Slack #automation-errors → Append to Errors Sheet`.

Test: create a throwaway workflow with a Code node that throws
(`throw new Error("demo failure")`), set its **Error Workflow** setting to
this workflow, and execute it. Expected: a Slack message in your test channel
and one new row in the errors sheet. Then point your real workflows' error
setting here.

## 07 — GitHub PR to Slack (`07-github-pr-to-slack.json`)

Nodes: `GitHub Webhook → Filter & Classify Event → Route by Event →
Slack #ci-alerts / Slack Review Requested / Slack #pr-reviews`.

Test: copy the webhook Test URL and POST a minimal pull-request payload:

```bash
curl -X POST <WEBHOOK_TEST_URL> -H "Content-Type: application/json" -d '{
  "action": "review_requested",
  "pull_request": {"title": "Demo PR", "html_url": "https://example.com/pr/1",
                   "user": {"login": "demo-user"}},
  "repository": {"full_name": "demo/repo"}
}'
```

Expected: the event is classified and routed to the review-requested Slack
node. Try `"action": "closed"` to see a different route.

## 09 — Support Ticket Triage (`09-support-ticket-triage.json`)

Nodes: `Webhook /support/intake → Validate & Redact PII → Is Valid? →
OpenAI Classify → Apply SLA & Guardrails → Append to Tickets →
Needs Human? → Slack #support-escalations`, with `Respond 400/200`.

Test: POST a fake ticket (header auth as configured on the webhook node):

```bash
curl -X POST <WEBHOOK_TEST_URL> -H "Content-Type: application/json" -d '{
  "subject": "Double-charged on monthly invoice",
  "body": "Hi, I was charged twice. Reach me at demo@example.com or 555-0100.",
  "priority_hint": "high"
}'
```

Expected: email/phone redacted before classification, ticket logged to the
sheet with category/SLA fields, and — for billing/high-priority — a Slack
escalation. POST an empty body to see the `Respond 400` path. Keep human
review: redaction and classification can miss things.

## 12 — Receipt to Google Sheets (`12-receipt-to-sheets.json`)

Nodes: Drive/Gmail triggers → `Download Receipt → Hash & Dedupe →
Extract Receipt JSON → Validate Receipt → Needs Review?` → review queue +
Slack, or `Append to Receipts`.

Test: put a fake receipt image/PDF (invented vendor, amount, date) in the
watched Drive folder or email it to the test inbox. Expected: extracted
fields appended to the receipts sheet; upload the same file again to watch
hash dedupe reject it; use a blurry/ambiguous receipt to see the review-queue
+ Slack path instead of a silent bad row.

## What to look at

1. **Guardrails, not just happy paths** — redaction before AI, validation
   before logging, human review queues, dedupe hashes.
2. **Placeholder credentials** — every secret is `REPLACE_WITH_...`; the JSON
   is safe to share and diff.
3. **Open issues** — end-to-end test recording and CI JSON validation are
   tracked as roadmap issues on this repo.
