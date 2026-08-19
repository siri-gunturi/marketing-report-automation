# Campaign reports — Slack trigger

Stakeholders can request a report from Slack once the Cursor Slack integration is wired (REDEEM-1038).

## Channel

- Public channel: `#campaign-reports` (create if missing)
- Wire Cursor Slack integration to this repo
- Channel default: `@Cursor` → this Marketing Automation workspace

## Trigger (request format)

```
@Cursor make the report for Canvas <CANVAS_API_ID>
```

Optional mechanic hint (otherwise agent infers from Confluence/Canvas name):

```
@Cursor make the flash-sale report for Canvas <CANVAS_API_ID>
@Cursor make the percent-back report for Canvas <CANVAS_API_ID>
@Cursor make the fixed-dollar report for Canvas <CANVAS_API_ID>
```

## What the agent does

Same pipeline as IDE (see `.cursor/rules/campaign-report-orchestration.mdc`):

1. Resolve mechanic → report-headers Skill (infer from campaign docs when possible)
2. `python fetch_metrics.py <canvas_id>` (use `.venv/bin/python` if needed)
3. Stop if DQ status is WARNING or ERROR
4. **Create Confluence page** with that Skill’s mandatory headers (primary deliverable)
5. Reply in-thread with Confluence link + one-line metrics
6. PowerPoint only if explicitly requested

## Cloud Agent secrets

Set in Cursor Cloud Agent / Slack integration env (mirror `.env.example`):

| Secret | Purpose |
|--------|---------|
| `SNOWFLAKE_ACCOUNT` | e.g. `TGNDAUR-PRB00779` |
| `SNOWFLAKE_USER` | service or user account |
| `SNOWFLAKE_WAREHOUSE` | e.g. `COMPUTE_WH` |
| `SNOWFLAKE_ROLE` | read role with Braze share access |
| `SNOWFLAKE_PRIVATE_KEY` or key file mount | JWT auth |
| Optional `SNOWFLAKE_PASSWORD` | password auth instead of JWT |

## Linear Automation (primary M4 path)

Preferred trigger is a Linear issue with label `campaign-report`, not a Slack message. See `docs/linear-automation.md`.

Manual Slack `@Cursor` still works with the request format above.

## Quality gate

DQ checks in `fetch_metrics.py` (deliveries > 0, funnel sanity, required keys).
