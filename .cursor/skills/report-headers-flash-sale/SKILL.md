---
name: report-headers-flash-sale
description: >-
  Mandatory Confluence section headers, PowerPoint {{token}} names, and
  metrics_output.json ↔ KPI mapping for Flash Sale / prepurchase campaigns
  (inKind Cash bonus, one-day or short-window sales). Requires Confluence
  campaign-doc lookup, answering that campaign’s KPI questions, and open
  rates on every report. Use when building or extending a flash-sale
  campaign report, report_template.pptx tokens, build_slides.py, or
  Confluence post-campaign write-up for Flash Sale mechanics.
---

# Report Headers — Flash Sale

## Scope

**Mechanic aliases:** Flash Sale · Prepurchase · inKind Cash bonus (time-boxed) · BFCM / tentpole flash

**Not this skill:** Fixed-%-back → `report-headers-percent-back`. Fixed-$-off / Universal Offer → `report-headers-fixed-dollar-offer`.

## Deliverables

1. **Primary:** Confluence page using the mandatory headers below (exact H2/H3 names).
2. **Optional:** PowerPoint only if the user explicitly asks for slides (`report_template.pptx` / `build_slides.py`).

Never invent section titles. Extend this skill first if a new field is needed.

## Campaign knowledge + KPI questions (required)

Before writing the report, **search Confluence** for this campaign (name, Canvas name, 0T2R type). Read the pages that define success — typically **Campaign Summary** (KPI / success-criteria section), **Testing Spec**, **Offer Spec**, and **Braze Setup**. Use Atlassian search / `search-company-knowledge`; do not skip this because the user only asked for “a report.”

1. Extract every **KPI question**, success criterion, and **requested comparison** (prior flash sales, bonus %, take rate, prepaid vs never-prepaid, etc.).
2. Answer each in the matching header below (Overview / Engagement / Transactions / Revenue / Key findings). Quote or paraphrase the question so the reader can see it was addressed.
3. Add tables or ranks the docs ask for (e.g. offer extended vs bought, peer flash ranking) from computed metrics.
4. If a documented KPI cannot be computed, say so under that question — never invent a number. Link the source Confluence page in Appendix.

## Open rates (required on every campaign)

**Every campaign report must include open rates.** Do not leave Engagement as pending if sends exist.

| Channel | Required? | Definition |
|---------|-----------|------------|
| Email | Always, if any email send | Human open rate = opens excluding `MACHINE_OPEN = 'true'` / deliveries. Also report raw opens and rate. |
| Push | Always, if any push send | Unique open rate = distinct open users / distinct send users. Also note event/send if useful. |
| SMS / RCS / WhatsApp / webhook | No open event | Write **N/A — no open event**; still report sends/deliveries under Other channels. |

Put email under **Email funnel** and other channels under **Other channels (if measured)**. If a channel sent, that subsection is required (not optional). Overall + wave/week split when staggered.

## Mandatory Confluence headers

Use this order. Omit body under Later sections only if metrics are unavailable — keep the header with `_Pending — post-MVP_`.

```markdown
## Campaign Overview
## Engagement Driving Success
### Email funnel
### Other channels (if measured)
## Guardrail — Unsubscribe / Opt-out
## Claims Driving Success
## Transactions Driving Success
## Revenue Driving Success
## Incrementality Driving Success
## Flash-window notes
## Key findings
## Appendix
```

### Header intent

| Header | KPI (Confluence) | Flash-sale note |
|--------|------------------|-----------------|
| Campaign Overview | — | Name, Canvas ID(s), dates, offer value, audience size, channels; link Campaign Summary |
| Engagement Driving Success | **Open rates required** + clicks vs delivered | Email human open rate always; push unique open rate if push sent |
| Guardrail — Unsubscribe / Opt-out | Unsub rate per channel | Watch SMS volume on launch day |
| Claims Driving Success | Claimed / received | Bonus claim rate during flash window |
| Transactions Driving Success | Redeemed / received | Redemptions in flash window vs lookback |
| Revenue Driving Success | Overspend; $/user | Overspend on flash-claimed balances |
| Incrementality Driving Success | Treatment vs control | Required when a holdout exists |
| Flash-window notes | — | Daypart, staggered sends, sell-through pacing |
| Key findings | — | 3–5 bullets synthesizing Confluence KPI answers; no new metrics |
| Appendix | — | Definitions, Canvas links, caveats |

## PPT slide sections + tokens

| Slide / section | Label (human) | Token | `metrics_output.json` key | Tier |
|-----------------|---------------|-------|---------------------------|------|
| Title | Campaign name | `{{campaign_name}}` | `campaign_name` | MVP |
| Title | Canvas ID | `{{canvas_id}}` | `canvas_id` | MVP |
| Title | Date range | `{{date_range}}` | `date_range` | MVP |
| Overview | Audience size | `{{audience_size}}` | `audience_size` | MVP |
| Engagement | Touches | `{{email_touches}}` | `email.touches` | MVP |
| Engagement | Deliveries | `{{email_deliveries}}` | `email.deliveries` | MVP |
| Engagement | Opens | `{{email_opens}}` | `email.opens` | MVP |
| Engagement | Open rate | `{{email_open_rate}}` | `email.open_rate` | MVP |
| Engagement | Clicks | `{{email_clicks}}` | `email.clicks` | MVP |
| Engagement | Click rate | `{{email_click_rate}}` | `email.click_rate` | MVP |
| Guardrail | Unsub rate | `{{email_unsub_rate}}` | `email.unsub_rate` | MVP |
| Claims | Claims (users) | `{{claims_count}}` | `claims.users` | MVP |
| Claims | Claim rate | `{{claim_rate}}` | `claims.claim_rate` | MVP |
| Transactions | Redemptions (users) | `{{redemptions_count}}` | `transactions.users` | MVP |
| Transactions | Redeem rate | `{{redeem_rate}}` | `transactions.redeem_rate` | MVP |
| Revenue | Overspend $ | `{{overspend}}` | `revenue.overspend` | Later |
| Revenue | $/user | `{{dollars_per_user}}` | `revenue.dollars_per_user` | Later |
| Incrementality | Lift overspend | `{{lift_overspend}}` | `incrementality.lift_overspend` | Later |
| Incrementality | Lift $/user | `{{lift_dollars_per_user}}` | `incrementality.lift_dollars_per_user` | Later |
| Incrementality | Lift txn/user | `{{lift_txn_per_user}}` | `incrementality.lift_txn_per_user` | Later |

Rates are decimals in JSON (e.g. `0.214`); format as `%` in slides/Confluence.

## MVP vs later

**MVP:** Campaign Overview + Engagement (**open rates** + email funnel + every channel that sent) + Guardrail + **Claims** + **Transactions (redemptions)** + **answers to Confluence KPI questions**.

**Later:** Revenue, Incrementality, and any documented KPI that needs DW joins not yet available (`_Pending — post-MVP_` under that question).

## Redemption metrics (required in Confluence)

| Metric | Definition | Denominator |
|--------|------------|-------------|
| Claims (users) | Distinct users with Canvas conversion `offer_claimed` (when claimable) | — |
| Claim rate | Claim users / email deliveries | Deliveries |
| Redemptions (users) | Distinct users with Canvas conversion `credit_redeemed` | — |
| Redeem rate | Redeem users / email deliveries | Deliveries |

Prefer unique **users** over event counts.

## Type-specific rules

* Prefer **flash window** (launch → end) for funnel and redemption filters, not calendar month.
* If staggered one-day waves exist, report overall + wave-level **open rates** and note the split in Flash-window notes / Appendix.
* Control holdout → always include Incrementality headers even if values are pending.
* Flash purchases are often `inkind_cash_purchased` (exit), not `offer_claimed` — if Confluence / Canvas conversions say so, report that under Claims/Transactions and do not treat 0 claims as “no sales.”
* Do not invent SQL; use the `braze-tables` skill for Braze share queries.

## Source tables

All Braze paths are `braze.datalake_sharing.<TABLE>`.

| Metric / section | Table(s) | Notes |
|------------------|----------|-------|
| Campaign name / Canvas meta | `CHANGELOGS_CANVAS_SHARED` | Join on `API_ID` = `CANVAS_API_ID` |
| Email touches (sends) | `USERS_MESSAGES_EMAIL_SEND_SHARED` | Filter `CANVAS_API_ID` |
| Email deliveries | `USERS_MESSAGES_EMAIL_DELIVERY_SHARED` | Denominator for claim/redeem rates |
| Email opens / **open rate** | `USERS_MESSAGES_EMAIL_OPEN_SHARED` | Exclude `MACHINE_OPEN = 'true'` for human open rate — **required** |
| Email clicks | `USERS_MESSAGES_EMAIL_CLICK_SHARED` | Optionally exclude bot clicks |
| Email unsubscribes | `USERS_MESSAGES_EMAIL_UNSUBSCRIBE_SHARED` | Guardrail |
| Push sends / **open rate** | `USERS_MESSAGES_PUSHNOTIFICATION_SEND_SHARED`, `USERS_MESSAGES_PUSHNOTIFICATION_OPEN_SHARED` | Unique users; required if any push send |
| Canvas entries | `USERS_CANVAS_ENTRY_SHARED` | Audience entered Canvas |
| Claims | `USERS_CANVAS_CONVERSION_SHARED` | `CONVERSION_BEHAVIOR` contains `offer_claimed` |
| Redemptions | `USERS_CANVAS_CONVERSION_SHARED` | `CONVERSION_BEHAVIOR` contains `credit_redeemed` |
| Revenue / incrementality (Later) | First-party DW (e.g. `analytics.dbt_prod.*`, offer/redemption marts) + Braze↔DW joins | |

Audience / control sizes (when present): campaign cohort tables in `INKIND_DW.MARKETING_COHORTS` (campaign-specific).
