---
name: braze-tables
description: >-
  Query and analyze Braze Currents / Snowflake Data Share tables in
  braze.datalake_sharing. Use when writing Snowflake SQL against Braze events,
  campaigns, Canvas, message engagement (email, push, SMS, RCS, WhatsApp, LINE,
  webhook, content cards, banners, IAM), custom events, purchases, subscriptions,
  profile updates, Agent Console, or when the user mentions Braze tables, Currents,
  or datalake_sharing.
---

# Braze Tables (Snowflake Data Share)

## Location

All shared tables live in:

```sql
braze.datalake_sharing.<TABLE_NAME>
```

Table names end in `_SHARED`. Prefer fully qualified names in generated SQL.

For the full table list, see [table-index.md](table-index.md).
For column-level schemas, see [schemas.md](schemas.md).

## Core conventions

### Event time vs ingest time

| Column | Meaning |
|--------|---------|
| `TIME` | UNIX epoch **seconds** when the event happened. Use for analytics. |
| `TIME_MS` | Milliseconds (only on a few tables, e.g. push token / profile update). |
| `SF_CREATED_AT` | Snowpipe pickup time (`TIMESTAMP_NTZ` or `TIMESTAMP_LTZ`). Use for pipeline lag, not user behavior. |

Convert event time:

```sql
TO_TIMESTAMP_NTZ(TIME) AS event_ts
-- or
DATEADD('second', TIME, '1970-01-01'::TIMESTAMP_NTZ)
```

Always filter on `TIME` (or derived date) for range queries — not `SF_CREATED_AT`.

### Identity keys

| Key | Use |
|-----|-----|
| `USER_ID` | Braze internal user ID. Primary join across event tables. **PII**. |
| `EXTERNAL_USER_ID` | Customer-known ID. Prefer for joining to first-party data. **PII**. May be null for anonymous users. |
| `DEVICE_ID` | Device-scoped identity. |
| `APP_GROUP_ID` / `APP_GROUP_API_ID` | Workspace (app group). Filter if multiple workspaces exist. |
| `APP_API_ID` | Specific app within the group. |

Prefer `EXTERNAL_USER_ID` when joining outside Braze; use `USER_ID` for Braze-only joins.

### Campaign / Canvas / message keys

| Key | Use |
|-----|-----|
| `CAMPAIGN_API_ID` / `CAMPAIGN_ID` | Campaign identity (`API_ID` preferred for joining to changelogs/snapshots). |
| `MESSAGE_VARIATION_API_ID` | Campaign message variation. |
| `CANVAS_API_ID` / `CANVAS_ID` | Canvas identity. |
| `CANVAS_VARIATION_API_ID` | Canvas path / variation. |
| `CANVAS_STEP_API_ID` | Canvas step. |
| `CANVAS_STEP_MESSAGE_VARIATION_API_ID` | Message variation within a Canvas step. |
| `DISPATCH_ID` | Single dispatch / send wave. Join send → open/click/delivery within a dispatch. |
| `SEND_ID` | Message send ID. |
| `CONTENT_CARD_ID` | Content card instance (impression/click/dismiss/send). |

Human-readable names (`CAMPAIGN_NAME`, `CANVAS_NAME`, `*_VARIATION_NAME`, `*_STEP_NAME`) are denormalized onto many event rows — convenient for reporting, but IDs are stable for joins.

### Metadata tables (not user events)

Use changelogs/snapshots for names and structure — not for engagement counts:

- `CHANGELOGS_CAMPAIGN_SHARED`, `CHANGELOGS_CANVAS_SHARED`, `CHANGELOGS_GLOBALCONTROLGROUP_SHARED`
- `SNAPSHOTS_APP_SHARED`, `SNAPSHOTS_CANVAS_*`, `SNAPSHOTS_CAMPAIGN_MESSAGE_VARIATION_SHARED`, `SNAPSHOTS_EXPERIMENT_STEP_SHARED`

Join pattern: event `CAMPAIGN_API_ID` → changelog `API_ID` (same for Canvas).

## PII policy

Fields marked **[PII]** in schemas (and commonly: `USER_ID`, `EXTERNAL_USER_ID`, `EMAIL_ADDRESS`, phone fields, names, `DOB`, location, `AD_ID`, LLM `INPUT`/`OUTPUT`, message bodies) must not appear in defaults for shared reports.

Default SQL rules:

1. Aggregate unless the user explicitly asks for user-level rows.
2. Do not `SELECT *` on message/profile/agent tables in exploratory queries.
3. Prefer counts, rates, and IDs like `CAMPAIGN_API_ID` over emails/phones/content.
4. Call out PII columns when returning sample rows.

## Table domains (choose the right table)

| Domain | Prefix / examples | Typical questions |
|--------|-------------------|-------------------|
| Message engagement | `USERS_MESSAGES_<CHANNEL>_<ACTION>_SHARED` | Sends, opens, clicks, bounces, deliveries |
| Canvas journey | `USERS_CANVAS_*`, `USERS_CANVASSTEP_*` | Entry, exit, conversion, progression, revenue |
| Campaign outcomes | `USERS_CAMPAIGNS_*` | Conversion, control enrollment, frequency cap, revenue |
| Behaviors | `USERS_BEHAVIORS_*` | Sessions, custom events, purchases, uninstalls, geofence |
| Subscriptions | `USERS_BEHAVIORS_SUBSCRIPTION*` | Global / group subscribe state changes |
| Profile | `USERS_PROFILE_UPDATE_SHARED` | Attribute changes (event stream, not a dim table) |
| User lifecycle | `USERS_USERDELETEREQUEST_*`, `USERS_USERORPHAN_*`, `USERS_RANDOMBUCKETNUMBERUPDATE_*` | Deletes, merges, bucket changes |
| Agent Console | `AGENTCONSOLE_*` | LLM agent runs and tool calls |
| Metadata | `CHANGELOGS_*`, `SNAPSHOTS_*` | Campaign/Canvas definitions |

Channel × action matrix for messages: **email, push, SMS, RCS, WhatsApp, LINE, webhook, content card, banner, in-app, newsfeed, live activity, feature flag** × actions like `SEND`, `OPEN`, `CLICK`, `DELIVERY`, `BOUNCE`, `ABORT`, `RETRY`, etc. See [table-index.md](table-index.md).

## Query patterns

### 1. Pick channel + funnel stage tables

Example email funnel for a campaign:

```sql
-- sends
FROM braze.datalake_sharing.USERS_MESSAGES_EMAIL_SEND_SHARED
-- deliveries
FROM braze.datalake_sharing.USERS_MESSAGES_EMAIL_DELIVERY_SHARED
-- opens (exclude machine opens when measuring human engagement)
FROM braze.datalake_sharing.USERS_MESSAGES_EMAIL_OPEN_SHARED
-- clicks (optionally exclude bot clicks)
FROM braze.datalake_sharing.USERS_MESSAGES_EMAIL_CLICK_SHARED
```

Join engagement to sends with `DISPATCH_ID` and/or `USER_ID` + `CAMPAIGN_API_ID` + time window. Prefer `DISPATCH_ID` when present.

### 2. Always date-filter on TIME

```sql
WHERE TIME >= DATE_PART('epoch_second', '2026-01-01'::TIMESTAMP_NTZ)
  AND TIME <  DATE_PART('epoch_second', '2026-02-01'::TIMESTAMP_NTZ)
```

### 3. Campaign vs Canvas attribution

- Campaign-only rows: `CAMPAIGN_API_ID` populated, Canvas fields null.
- Canvas-only rows: `CANVAS_API_ID` populated.
- Some message events can carry both depending on send path — filter explicitly.

### 4. Email open quality

- `MACHINE_OPEN = 'true'` → privacy/proxy opens (e.g. Apple MPP). Report separately from human opens.
- Click bot flags: `IS_SUSPECTED_BOT_CLICK` on email/SMS/RCS/LINE click tables.

### 5. Custom events & purchases

```sql
-- Custom events
FROM braze.datalake_sharing.USERS_BEHAVIORS_CUSTOMEVENT_SHARED
-- filter: NAME = 'your_event'
-- props: PARSE_JSON(PROPERTIES)

-- Purchases
FROM braze.datalake_sharing.USERS_BEHAVIORS_PURCHASE_SHARED
-- PRODUCT_ID, PRICE, CURRENCY, PROPERTIES (JSON string)
```

Campaign/Canvas attributed revenue (USD **cents**):

- `USERS_CAMPAIGNS_REVENUE_SHARED.REVENUE`
- `USERS_CANVAS_REVENUE_SHARED.REVENUE`

### 6. Subscription state

- Global channel status: `USERS_BEHAVIORS_SUBSCRIPTION_GLOBALSTATECHANGE_SHARED`
  - `SUBSCRIPTION_STATUS` ∈ `Subscribed`, `Unsubscribed`, `Opted In`
  - `CHANNEL`, `STATE_CHANGE_SOURCE`
- Subscription groups: `USERS_BEHAVIORS_SUBSCRIPTIONGROUP_STATECHANGE_SHARED`
  - key: `SUBSCRIPTION_GROUP_API_ID`

These are **change events**, not a current-state dimension. For “current status”, take the latest event per user/group by `TIME`.

### 7. Profile updates

`USERS_PROFILE_UPDATE_SHARED` is an update stream. `CUSTOM_ATTRIBUTES` is a JSON string of **changed** attributes for that event — not a full profile snapshot.

### 8. Agent Console

- Executions: `AGENTCONSOLE_AGENTEXECUTED_SHARED` — tokens, model, cache, errors, Canvas context, `INPUT`/`OUTPUT` (PII).
- Tool calls: `AGENTCONSOLE_TOOLINVOCATION_SHARED` — join to executions on `REQUEST_ID`.

### 9. Control groups & experiments

- Campaign control enrollment: `USERS_CAMPAIGNS_ENROLLINCONTROL_SHARED`
- Canvas entry control flag: `USERS_CANVAS_ENTRY_SHARED.IN_CONTROL_GROUP`
- Experiment splits: `USERS_CANVAS_EXPERIMENTSTEP_*`
- Global control bucket changes: `CHANGELOGS_GLOBALCONTROLGROUP_SHARED`, `USERS_RANDOMBUCKETNUMBERUPDATE_SHARED`

### 10. Geofence caveat

- `USERS_BEHAVIORS_GEOFENCE_RECORDEVENT_SHARED` — near real-time; may miss rate-limited events.
- `USERS_BEHAVIORS_GEOFENCE_DATAEVENT_SHARED` — batched; complete but delayed. Prefer DataEvent for completeness.

## SQL style for this project

1. Fully qualify `braze.datalake_sharing.*`.
2. Alias tables with short domain prefixes (`email_send`, `canvas_entry`, `custom_evt`).
3. Convert `TIME` once in a CTE as `event_ts`.
4. Deduplicate only when necessary — `ID` is the globally unique event id; use `COUNT(DISTINCT ID)` or `COUNT(DISTINCT USER_ID)` deliberately.
5. State assumptions (timezone, machine opens excluded, bot clicks excluded) in a short comment above the query.
6. Until Snowflake is connected, produce valid Snowflake SQL the user can run later — do not invent warehouse/database names outside `braze.datalake_sharing`.

## Workflow

When asked a Braze analytics question:

1. Identify domain (message channel, Canvas, campaign, behavior, subscription, agent).
2. Confirm the exact `_SHARED` table(s) from [table-index.md](table-index.md).
3. Check columns in [schemas.md](schemas.md) before referencing obscure fields.
4. Write SQL with `TIME` filters, stable API IDs, and PII-safe projections.
5. Note metric definitions (e.g. open rate = opens / deliveries vs sends) when ambiguous.

## Still unknown (ask if needed)

- Primary `APP_GROUP_API_ID` / workspace to filter on
- Canonical custom event names and `PROPERTIES` keys
- Whether reporting timezone is UTC or a local zone
- Preferred open/click definitions (exclude machine opens / bot clicks?)
