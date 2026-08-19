# Campaign reports — Linear → Cloud Agent

Cursor Automation: a Linear **`campaign-report`** ticket starts a Cloud Agent. The agent uses report-headers Skills + Confluence campaign docs, runs `fetch_metrics.py`, publishes Confluence, then posts the URL to Slack.

## Ticket contract

Create a Linear issue with:

| Field | Value |
|-------|--------|
| Label | `campaign-report` (required — Automation / agent skip without it) |
| Title | Campaign name, e.g. `Campaign report: July One Day Flash Sale` |
| Description | Must include a Canvas id |

Description example:

```
Canvas: 584d28e7-64be-4547-8a1f-dd5ee00e93f8
```

Also accepted: `CANVAS_API_ID: <uuid>`, a Braze UUID anywhere in the body, or a short Braze `CANVAS_ID` (agent resolves to UUID).

Optional: mechanic hint (`flash-sale` / `percent-back` / `fixed-dollar`). Otherwise infer from Confluence / Canvas name.

## Automation prompt (paste into Cursor Automations)

```
You generate inKind campaign reports from Linear tickets.

ONLY proceed if the triggering Linear issue has the label campaign-report. If not, comment on the issue that you skipped it and stop.

Read the issue. Extract the Braze Canvas id from title or description (Canvas:, CANVAS_API_ID:, a UUID, or a short CANVAS_ID). If none is present, comment on the Linear issue asking for Canvas: <id> and stop. Do not post to Slack.

Follow .cursor/rules/campaign-report-orchestration.mdc and the matching report-headers Skill (flash-sale, percent-back, or fixed-dollar-offer). Use braze-tables for Snowflake table names.

Search Confluence for this campaign (Campaign Summary, Testing Spec, Offer Spec, Braze Setup). Answer every KPI question and comparison those pages define. Always include open rates (email human open rate if email sent; push unique open rate if push sent).

Run: python fetch_metrics.py <CANVAS_API_ID>
Snowflake auth is env SNOWFLAKE_PRIVATE_KEY (PEM) or SNOWFLAKE_PRIVATE_KEY_PATH. pip install -r requirements.txt if needed.

Stop on DQ WARNING or ERROR in metrics_output.json. Comment the failure on Linear. Do not invent numbers. Do not Slack a report link.

If metrics pass: create a Confluence page with that Skill’s mandatory headers (exact H2/H3 names). Nest under Automating Reports unless the ticket names another parent. Do not build PowerPoint. Do not open a GitHub pull request.

When the Confluence page exists: comment the URL + one-line metrics + Skill name on the Linear issue, and send the same message to Slack channel #campaign-reports.
```

## Agent behavior

Same pipeline as IDE (orchestration rule):

1. Label + Canvas id gates
2. Mechanic → report-headers Skill
3. Confluence campaign docs → KPI answers
4. `fetch_metrics.py` → stop on DQ fail
5. Confluence page
6. Linear comment + Slack post

## Cloud Agent secrets

See `.env.example`. Cloud Agents **must** use `SNOWFLAKE_PRIVATE_KEY` (full PEM text). Laptop file paths will not exist on the VM.

## Quality gate

DQ checks in `fetch_metrics.py` (deliveries > 0, funnel sanity, required keys).
