---
name: report-headers-percent-back
description: >-
  Mandatory Confluence section headers, PowerPoint {{token}} names, and
  metrics_output.json ↔ KPI mapping for Percentage Back / % Back Bonus /
  Fixed-%-back campaigns. Requires Confluence campaign-doc lookup, answering
  that campaign’s KPI questions, and open rates on every report. Use when
  building or extending a percent-back campaign report, report_template.pptx
  tokens, build_slides.py, or Confluence post-campaign write-up for
  Fixed-%-back mechanics.
---

# Report Headers — Percent Back

## Scope

**Mechanic aliases:** Percentage Back Offers · % Back Bonus · Fixed-%-back · Percent Back (0T2R Campaign Type)

**Not this skill:** Flash / prepurchase → `report-headers-flash-sale`. Fixed-$-off / Universal Offer → `report-headers-fixed-dollar-offer`.

## Deliverables

1. **Primary:** Confluence page using the mandatory headers below (exact H2/H3 names).
2. **Optional:** PowerPoint only if the user explicitly asks for slides (`report_template.pptx` / `build_slides.py`).

Never invent section titles. Extend this skill first if a new field is needed.

## Campaign knowledge + KPI questions (required)

Before writing the report, **search Confluence** for this campaign (name, Canvas name, 0T2R type). Read the pages that define success — typically **Campaign Summary** (KPI / success-criteria section), **Testing Spec**, **Offer Spec**, and **Braze Setup**. Use Atlassian search / `search-company-knowledge`; do not skip this because the user only asked for “a report.”

1. Extract every **KPI question**, success criterion, and **requested comparison** (treatment vs control, prior % back, window lift, etc.).
2. Answer each in the matching header below (Overview / Engagement / Transactions / Revenue / Incrementality / Key findings). Quote or paraphrase the question so the reader can see it was addressed.
3. Add tables or ranks the docs ask for from computed metrics.
4. If a documented KPI cannot be computed, say so under that question — never invent a number. Link the source Confluence page in Appendix.

## Open rates (required on every campaign)

**Every campaign report must include open rates.** Do not leave Engagement as pending if sends exist.

| Channel | Required? | Definition |
|---------|-----------|------------|
| Email | Always, if any email send | Human open rate = opens excluding `MACHINE_OPEN = 'true'` / deliveries. Also report raw opens and rate. |
| Push | Always, if any push send | Unique open rate = distinct open users / distinct send users. Also note event/send if useful. |
| SMS / RCS / WhatsApp / webhook | No open event | Write **N/A — no open event**; still report sends/deliveries under Other channels. |

Put email under **Email funnel** and other channels under **Other channels (if measured)**. If a channel sent, that subsection is required (not optional).

## Mandatory Confluence headers

Use this order. Omit body under Later sections only if metrics are unavailable — keep the header with `_Pending — post-MVP_`.

```markdown
## Campaign Overview
## Engagement Driving Success
### Email funnel
### Other channels (if measured)
## Guardrail — Unsubscribe / Opt-out
## Transactions Driving Success
## Revenue Driving Success
## Incrementality Driving Success
## Percent-back mechanics
## Key findings
## Appendix
```

### Header intent

| Header | KPI (Confluence) | Percent-back note |
|--------|------------------|-------------------|
| Campaign Overview | — | Name, Canvas ID(s), % back rate, dates, audience, treatment vs control sizes; link Campaign Summary |
| Engagement Driving Success | **Open rates required** + clicks vs delivered | Email human open rate always; push unique open rate if push sent |
| Guardrail — Unsubscribe / Opt-out | Unsub rate per channel | Especially SMS on reminder waves |
| Transactions Driving Success | Redeemed / received | Dining during elevated-% window (often early-week) |
| Revenue Driving Success | Overspend; $/user | Overspend attributable to elevated % back |
| Incrementality Driving Success | Treatment vs control | **Core** for this mechanic when holdout exists |
| Percent-back mechanics | — | % rate, eligible restaurants, window, stacking rules |
| Key findings | — | 3–5 bullets synthesizing Confluence KPI answers; no new metrics |
| Appendix | — | Definitions, cohort table names, caveats |

**Claims:** Most % back elevates cash-back at pay — there is often no separate claim step. Do **not** force a Claims section unless the campaign used an explicit claimable offer; if present, add `## Claims Driving Success` after Guardrail and document why.

## PPT slide sections + tokens

| Slide / section | Label (human) | Token | `metrics_output.json` key | Tier |
|-----------------|---------------|-------|---------------------------|------|
| Title | Campaign name | `{{campaign_name}}` | `campaign_name` | MVP |
| Title | Canvas ID | `{{canvas_id}}` | `canvas_id` | MVP |
| Title | Date range | `{{date_range}}` | `date_range` | MVP |
| Overview | Audience size | `{{audience_size}}` | `audience_size` | MVP |
| Overview | % back rate | `{{percent_back_rate}}` | `mechanic.percent_back_rate` | MVP |
| Overview | Treatment size | `{{treatment_size}}` | `audience.treatment_size` | MVP |
| Overview | Control size | `{{control_size}}` | `audience.control_size` | MVP |
| Engagement | Touches | `{{email_touches}}` | `email.touches` | MVP |
| Engagement | Deliveries | `{{email_deliveries}}` | `email.deliveries` | MVP |
| Engagement | Opens | `{{email_opens}}` | `email.opens` | MVP |
| Engagement | Open rate | `{{email_open_rate}}` | `email.open_rate` | MVP |
| Engagement | Clicks | `{{email_clicks}}` | `email.clicks` | MVP |
| Engagement | Click rate | `{{email_click_rate}}` | `email.click_rate` | MVP |
| Guardrail | Unsub rate | `{{email_unsub_rate}}` | `email.unsub_rate` | MVP |
| Transactions | Redemptions (users) | `{{redemptions_count}}` | `transactions.users` | MVP |
| Transactions | Redeem rate | `{{redeem_rate}}` | `transactions.redeem_rate` | MVP |
| Revenue | Overspend $ | `{{overspend}}` | `revenue.overspend` | Later |
| Revenue | $/user | `{{dollars_per_user}}` | `revenue.dollars_per_user` | Later |
| Incrementality | Lift overspend | `{{lift_overspend}}` | `incrementality.lift_overspend` | Later |
| Incrementality | Lift $/user | `{{lift_dollars_per_user}}` | `incrementality.lift_dollars_per_user` | Later |
| Incrementality | Lift txn/user | `{{lift_txn_per_user}}` | `incrementality.lift_txn_per_user` | Later |

Rates are decimals in JSON (e.g. `0.214`); format as `%` in slides/Confluence. `percent_back_rate` is the offer mechanic (e.g. `0.25` for 25% back), not an engagement rate.

## MVP vs later

**MVP:** Campaign Overview (incl. % rate + treatment/control when known) + Engagement (**open rates** + email funnel + every channel that sent) + Guardrail + **Transactions (redemptions)** + **answers to Confluence KPI questions**.

**Later:** Revenue, Incrementality, and any documented KPI that needs DW joins not yet available (`_Pending — post-MVP_` under that question).

## Redemption metrics (required in Confluence)

| Metric | Definition | Denominator |
|--------|------------|-------------|
| Redemptions (users) | Distinct users with Canvas conversion `credit_redeemed` (or dining in elevated-% window via DW) | — |
| Redeem rate | Redeem users / email deliveries (“received campaign”) | Deliveries |

Prefer unique **users**. For pure % back with no claim step, skip Claims (see note under headers). When a claimable offer is attached, also report claim metrics like fixed-dollar.

## Type-specific rules

* Always surface **treatment vs control** cohort sizes in Overview when a holdout exists (common for % back).
* Filter behavior metrics to the **elevated-% window**, not the full month.
* Incrementality is the strategic headline for this mechanic — keep the section even if pending; answer Testing Spec incrementality questions there.
* Do not invent SQL; use the `braze-tables` skill for Braze share queries.

## Source tables

All Braze paths are `braze.datalake_sharing.<TABLE>`.

| Metric / section | Table(s) | Notes |
|------------------|----------|-------|
| Campaign name / Canvas meta | `CHANGELOGS_CANVAS_SHARED` | Join on `API_ID` = `CANVAS_API_ID` |
| Email touches (sends) | `USERS_MESSAGES_EMAIL_SEND_SHARED` | Filter `CANVAS_API_ID` |
| Email deliveries | `USERS_MESSAGES_EMAIL_DELIVERY_SHARED` | Denominator for redeem rates |
| Email opens / **open rate** | `USERS_MESSAGES_EMAIL_OPEN_SHARED` | Exclude `MACHINE_OPEN = 'true'` for human open rate — **required** |
| Email clicks | `USERS_MESSAGES_EMAIL_CLICK_SHARED` | Optionally exclude bot clicks |
| Email unsubscribes | `USERS_MESSAGES_EMAIL_UNSUBSCRIBE_SHARED` | Guardrail |
| Push sends / **open rate** | `USERS_MESSAGES_PUSHNOTIFICATION_SEND_SHARED`, `USERS_MESSAGES_PUSHNOTIFICATION_OPEN_SHARED` | Unique users; required if any push send |
| Treatment / control audience sizes | `INKIND_DW.MARKETING_COHORTS.<campaign>_25PERCENTBACK` (+ `_CONTROL`) | Campaign-specific |
| Canvas entries | `USERS_CANVAS_ENTRY_SHARED` | Audience entered Canvas |
| Redemptions | `USERS_CANVAS_CONVERSION_SHARED` | Prefer `credit_redeemed`; else DW redemption marts vs cohort |
| Claims (if claimable) | `USERS_CANVAS_CONVERSION_SHARED` | `offer_claimed` — usually N/A for pure % back |
| Revenue / incrementality (Later) | First-party DW redemption/overspend marts vs control cohort | |
