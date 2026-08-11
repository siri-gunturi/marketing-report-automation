---
name: report-headers-fixed-dollar-offer
description: >-
  Mandatory Confluence section headers, PowerPoint {{token}} names, and
  metrics_output.json ↔ KPI mapping for Standard / Universal / Fixed-$-off
  offers (inKind Cash Offer $ off $, Restaurant Week, personalized dollar-off).
  Requires Confluence campaign-doc lookup, answering that campaign’s KPI
  questions, and open rates on every report. Use when building or extending
  a fixed-dollar offer campaign report, report_template.pptx tokens,
  build_slides.py, or Confluence post-campaign write-up for Fixed-$-off
  mechanics.
---

# Report Headers — Fixed-Dollar Offer

## Scope

**Mechanic aliases:** Standard Offers · inKind Cash Offer ($ off $) · Fixed-$-off · Universal Offer · Offer (0T2R) · Restaurant Week (when run as universal $ off)

**Not this skill:** Flash / prepurchase → `report-headers-flash-sale`. Fixed-%-back → `report-headers-percent-back`.

## Deliverables

1. **Primary:** Confluence page using the mandatory headers below (exact H2/H3 names).
2. **Optional:** PowerPoint only if the user explicitly asks for slides (`report_template.pptx` / `build_slides.py`).

Never invent section titles. Extend this skill first if a new field is needed.

## Campaign knowledge + KPI questions (required)

Before writing the report, **search Confluence** for this campaign (name, Canvas name, 0T2R type). Read the pages that define success — typically **Campaign Summary** (KPI / success-criteria section), **Testing Spec**, **Offer Spec**, and **Braze Setup**. Use Atlassian search / `search-company-knowledge`; do not skip this because the user only asked for “a report.”

1. Extract every **KPI question**, success criterion, and **requested comparison** (prior offers, claim→redeem, geo/Restaurant Week, personalized tiers, etc.).
2. Answer each in the matching header below (Overview / Engagement / Claims / Transactions / Revenue / Key findings). Quote or paraphrase the question so the reader can see it was addressed.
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
## Claims Driving Success
## Transactions Driving Success
## Revenue Driving Success
## Incrementality Driving Success
## Offer mechanics
## Key findings
## Appendix
```

### Header intent

| Header | KPI (Confluence) | Fixed-$-off note |
|--------|------------------|------------------|
| Campaign Overview | — | Name, Canvas ID(s), offer amount / min spend (or personalized), dates, geo if Restaurant Week; link Campaign Summary |
| Engagement Driving Success | **Open rates required** + clicks vs delivered | Email human open rate always; push unique open rate if push sent |
| Guardrail — Unsubscribe / Opt-out | Unsub rate per channel | Longer windows → watch fatigue |
| Claims Driving Success | Claimed / received | **Core** funnel step for claimable $ offers |
| Transactions Driving Success | Redeemed / received | Claim → redeem conversion also useful in Appendix |
| Revenue Driving Success | Overspend; $/user | Overspend on redeemed offer balances; $/user by offer when split |
| Incrementality Driving Success | Treatment vs control | When holdout / test groups exist |
| Offer mechanics | — | Amount, min spend, eligibility, expiry, brand/geo limits |
| Key findings | — | 3–5 bullets synthesizing Confluence KPI answers; no new metrics |
| Appendix | — | Offer IDs/codes, definitions, caveats |

## PPT slide sections + tokens

| Slide / section | Label (human) | Token | `metrics_output.json` key | Tier |
|-----------------|---------------|-------|---------------------------|------|
| Title | Campaign name | `{{campaign_name}}` | `campaign_name` | MVP |
| Title | Canvas ID | `{{canvas_id}}` | `canvas_id` | MVP |
| Title | Date range | `{{date_range}}` | `date_range` | MVP |
| Overview | Audience size | `{{audience_size}}` | `audience_size` | MVP |
| Overview | Offer summary | `{{offer_summary}}` | `mechanic.offer_summary` | MVP |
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
| Transactions | Claim→redeem | `{{claim_to_redeem_rate}}` | `transactions.claim_to_redeem_rate` | MVP |
| Revenue | Overspend $ | `{{overspend}}` | `revenue.overspend` | Later |
| Revenue | $/user | `{{dollars_per_user}}` | `revenue.dollars_per_user` | Later |
| Incrementality | Lift overspend | `{{lift_overspend}}` | `incrementality.lift_overspend` | Later |
| Incrementality | Lift $/user | `{{lift_dollars_per_user}}` | `incrementality.lift_dollars_per_user` | Later |
| Incrementality | Lift txn/user | `{{lift_txn_per_user}}` | `incrementality.lift_txn_per_user` | Later |

Rates are decimals in JSON (e.g. `0.214`); format as `%` in slides/Confluence. `offer_summary` is a short string (e.g. `$20 off $60+ · NYC`).

## MVP vs later

**MVP:** Campaign Overview + Engagement (**open rates** + email funnel + every channel that sent) + Guardrail + **Claims** + **Transactions (redemptions)** + **answers to Confluence KPI questions**.

**Later:** Revenue, Incrementality, and any documented KPI that needs DW joins not yet available (`_Pending — post-MVP_` under that question).

## Redemption metrics (required in Confluence)

| Metric | Definition | Denominator |
|--------|------------|-------------|
| Claims (users) | Distinct users with Canvas conversion `offer_claimed` | — |
| Claim rate | Claim users / email deliveries (“received campaign”) | Deliveries |
| Redemptions (users) | Distinct users with Canvas conversion `credit_redeemed` | — |
| Redeem rate | Redeem users / email deliveries | Deliveries |
| Claim → redeem | Redeem users / claim users | Claim users |

Prefer unique **users** over event counts. Note Canvas entry count in Appendix when useful.

## Type-specific rules

* Claims → Transactions is the defining funnel; fill both from Braze Canvas conversions when available.
* Personalized dollar amounts: report aggregate rates; break down by offer tier only in Appendix if needed (or in Transactions if the Confluence spec asks for per-offer take rates).
* Restaurant Week / geo offers: state market and participating set under Offer mechanics.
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
| Revenue / incrementality (Later) | First-party DW offer/redemption marts + Braze↔DW joins | e.g. campaign-specific `*_OFFER_REDEMPTIONS` |
| Offer meta (amount, code, geo) | Campaign Offer Spec / admin offer tables | Document under Offer mechanics |
