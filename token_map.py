"""
Token contract: report-headers Skills ↔ metrics_output.json ↔ PPT {{tokens}}.

REDEEM-589 — single source of truth for build_slides.py and template generation.
"""

from __future__ import annotations

from typing import Any, Callable, Dict, Optional

# Missing / later fields render as this placeholder in slides.
NA = "n/a"


def _get(obj: Dict[str, Any], path: str) -> Any:
    cur: Any = obj
    for part in path.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def fmt_int(val: Any) -> str:
    if val is None:
        return NA
    try:
        return f"{int(val):,}"
    except (TypeError, ValueError):
        return str(val)


def fmt_pct(val: Any) -> str:
    if val is None:
        return NA
    try:
        return f"{float(val) * 100:.2f}%"
    except (TypeError, ValueError):
        return str(val)


def fmt_money(val: Any) -> str:
    if val is None:
        return NA
    try:
        return f"${float(val):,.2f}"
    except (TypeError, ValueError):
        return str(val)


def fmt_str(val: Any) -> str:
    if val is None or val == "":
        return NA
    return str(val)


def fmt_pct_mechanic(val: Any) -> str:
    """Offer mechanic % (e.g. 0.25 → 25% back), not engagement rate."""
    if val is None:
        return NA
    try:
        return f"{float(val) * 100:.0f}%"
    except (TypeError, ValueError):
        return str(val)


# token_name (without braces) → (json_path, formatter)
TOKEN_MAP: Dict[str, tuple] = {
    # Title / overview (shared MVP)
    "campaign_name": ("campaign_name", fmt_str),
    "canvas_id": ("canvas_id", fmt_str),
    "date_range": ("date_range", fmt_str),
    "audience_size": ("audience_size", fmt_int),
    # Mechanic-specific overview
    "percent_back_rate": ("mechanic.percent_back_rate", fmt_pct_mechanic),
    "treatment_size": ("audience.treatment_size", fmt_int),
    "control_size": ("audience.control_size", fmt_int),
    "offer_summary": ("mechanic.offer_summary", fmt_str),
    # Engagement MVP
    "email_touches": ("email.touches", fmt_int),
    "email_deliveries": ("email.deliveries", fmt_int),
    "email_opens": ("email.opens", fmt_int),
    "email_open_rate": ("email.open_rate", fmt_pct),
    "email_clicks": ("email.clicks", fmt_int),
    "email_click_rate": ("email.click_rate", fmt_pct),
    # Guardrail MVP
    "email_unsub_rate": ("email.unsub_rate", fmt_pct),
    # Claims / transactions (MVP — from Canvas conversions)
    "claim_rate": ("claims.claim_rate", fmt_pct),
    "claims_count": ("claims.users", fmt_int),
    "redeem_rate": ("transactions.redeem_rate", fmt_pct),
    "redemptions_count": ("transactions.users", fmt_int),
    "claim_to_redeem_rate": ("transactions.claim_to_redeem_rate", fmt_pct),
    # Revenue (Later)
    "overspend": ("revenue.overspend", fmt_money),
    "dollars_per_user": ("revenue.dollars_per_user", fmt_money),
    # Incrementality (Later)
    "lift_overspend": ("incrementality.lift_overspend", fmt_pct),
    "lift_dollars_per_user": ("incrementality.lift_dollars_per_user", fmt_pct),
    "lift_txn_per_user": ("incrementality.lift_txn_per_user", fmt_pct),
}


def resolve_tokens(metrics: Dict[str, Any]) -> Dict[str, str]:
    """Return {token_name: display_value} for every known token."""
    out: Dict[str, str] = {}
    for name, (path, formatter) in TOKEN_MAP.items():
        out[name] = formatter(_get(metrics, path))
    return out


def apply_replacements(text: str, values: Dict[str, str]) -> str:
    """Replace {{token}} placeholders. Longer names first to avoid partial clashes."""
    result = text
    for name in sorted(values.keys(), key=len, reverse=True):
        result = result.replace("{{" + name + "}}", values[name])
    return result
