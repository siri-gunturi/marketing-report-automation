# Metrics ↔ PPT token contract (REDEEM-589)

Source of truth in code: `token_map.py` (must match report-headers Skills).

## Flow

`fetch_metrics.py` → `metrics_output.json` → `build_slides.py` + `token_map.py` → `report_<canvas_id>.pptx`

Template: `report_template.pptx` (regenerate with `python create_report_template.py`).

## Mapping (summary)

| `{{token}}` | JSON path | Format | Tier |
|-------------|-----------|--------|------|
| `campaign_name` | `campaign_name` | string | MVP |
| `canvas_id` | `canvas_id` | string | MVP |
| `date_range` | `date_range` | string | MVP |
| `audience_size` | `audience_size` | int | MVP |
| `offer_summary` | `mechanic.offer_summary` | string | MVP* |
| `percent_back_rate` | `mechanic.percent_back_rate` | % mechanic | MVP* |
| `treatment_size` | `audience.treatment_size` | int | MVP* |
| `control_size` | `audience.control_size` | int | MVP* |
| `email_touches` | `email.touches` | int | MVP |
| `email_deliveries` | `email.deliveries` | int | MVP |
| `email_opens` | `email.opens` | int | MVP |
| `email_open_rate` | `email.open_rate` | % | MVP |
| `email_clicks` | `email.clicks` | int | MVP |
| `email_click_rate` | `email.click_rate` | % | MVP |
| `email_unsub_rate` | `email.unsub_rate` | % | MVP |
| `claim_rate` / `claims_count` | `claims.*` | % / int | Later |
| `redeem_rate` / `redemptions_count` / `claim_to_redeem_rate` | `transactions.*` | | Later |
| `overspend` / `dollars_per_user` | `revenue.*` | money | Later |
| `lift_*` | `incrementality.*` | % | Later |

\* Mechanic-specific; shows `n/a` when absent from JSON.

Missing values always render as `n/a`.
