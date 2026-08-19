#!/usr/bin/env python3
"""
Canvas-parameterized email funnel metrics extraction (M2 / REDEEM-1037 + REDEEM-585).

Usage:
  python fetch_metrics.py <canvas_api_id>
  python fetch_metrics.py <canvas_api_id> --out metrics_output.json

Writes metrics_output.json and runs MVP data-quality gates. Exit codes:
  0 — OK
  1 — DQ ERROR (agent must stop; do not build slides)
  2 — connection / runtime failure
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    import snowflake.connector
except ImportError:  # pragma: no cover
    snowflake = None  # type: ignore


REPO_ROOT = Path(__file__).resolve().parent
DEFAULT_OUT = REPO_ROOT / "metrics_output.json"

# Defaults match the local JWT setup used for this project; override via env.
SNOWFLAKE_DEFAULTS = {
    "account": "TGNDAUR-PRB00779",
    "user": "siri",
    "warehouse": "COMPUTE_WH",
    "role": "ADMIN_READONLY",
    "private_key_file": str(Path.home() / ".snowflake" / "keys" / "rsa_key.p8"),
}

# Event ID is globally unique — COUNT(*) is sufficient and much faster than COUNT(DISTINCT ID).
FUNNEL_SQL = """
-- Assumptions: open rate excludes MACHINE_OPEN; click rate excludes suspected bot clicks.
-- Rates = count / deliveries. Filter on CANVAS_API_ID (Braze UUID), not numeric CANVAS_ID.
WITH params AS (
  SELECT %s AS canvas_api_id
),
meta AS (
  SELECT c.NAME AS campaign_name
  FROM braze.datalake_sharing.CHANGELOGS_CANVAS_SHARED c
  JOIN params p ON c.API_ID = p.canvas_api_id
  QUALIFY ROW_NUMBER() OVER (PARTITION BY c.API_ID ORDER BY c.TIME DESC) = 1
),
bounds AS (
  SELECT
    MIN(TO_TIMESTAMP_NTZ(s.TIME)) AS first_send_ts,
    MAX(TO_TIMESTAMP_NTZ(s.TIME)) AS last_send_ts,
    COUNT(*) AS touches
  FROM braze.datalake_sharing.USERS_MESSAGES_EMAIL_SEND_SHARED s
  JOIN params p ON s.CANVAS_API_ID = p.canvas_api_id
),
deliv AS (
  SELECT COUNT(*) AS deliveries
  FROM braze.datalake_sharing.USERS_MESSAGES_EMAIL_DELIVERY_SHARED d
  JOIN params p ON d.CANVAS_API_ID = p.canvas_api_id
),
opens AS (
  SELECT COUNT(*) AS opens
  FROM braze.datalake_sharing.USERS_MESSAGES_EMAIL_OPEN_SHARED o
  JOIN params p ON o.CANVAS_API_ID = p.canvas_api_id
  WHERE COALESCE(o.MACHINE_OPEN, 'false') <> 'true'
),
clicks AS (
  SELECT COUNT(*) AS clicks
  FROM braze.datalake_sharing.USERS_MESSAGES_EMAIL_CLICK_SHARED c
  JOIN params p ON c.CANVAS_API_ID = p.canvas_api_id
  WHERE COALESCE(c.IS_SUSPECTED_BOT_CLICK, FALSE) = FALSE
),
unsubs AS (
  SELECT COUNT(*) AS unsubs
  FROM braze.datalake_sharing.USERS_MESSAGES_EMAIL_UNSUBSCRIBE_SHARED u
  JOIN params p ON u.CANVAS_API_ID = p.canvas_api_id
),
entries AS (
  SELECT COUNT(DISTINCT e.EXTERNAL_USER_ID) AS entry_users
  FROM braze.datalake_sharing.USERS_CANVAS_ENTRY_SHARED e
  JOIN params p ON e.CANVAS_API_ID = p.canvas_api_id
),
claims AS (
  SELECT COUNT(DISTINCT c.EXTERNAL_USER_ID) AS claim_users
  FROM braze.datalake_sharing.USERS_CANVAS_CONVERSION_SHARED c
  JOIN params p ON c.CANVAS_API_ID = p.canvas_api_id
  WHERE c.CONVERSION_BEHAVIOR ILIKE '%%offer_claimed%%'
),
redeems AS (
  SELECT COUNT(DISTINCT r.EXTERNAL_USER_ID) AS redeem_users
  FROM braze.datalake_sharing.USERS_CANVAS_CONVERSION_SHARED r
  JOIN params p ON r.CANVAS_API_ID = p.canvas_api_id
  WHERE r.CONVERSION_BEHAVIOR ILIKE '%%credit_redeemed%%'
)
SELECT
  COALESCE(m.campaign_name, 'UNKNOWN') AS campaign_name,
  p.canvas_api_id AS canvas_id,
  b.first_send_ts,
  b.last_send_ts,
  COALESCE(b.touches, 0) AS touches,
  COALESCE(d.deliveries, 0) AS deliveries,
  COALESCE(o.opens, 0) AS opens,
  COALESCE(c.clicks, 0) AS clicks,
  COALESCE(u.unsubs, 0) AS unsubs,
  COALESCE(en.entry_users, 0) AS entry_users,
  COALESCE(cl.claim_users, 0) AS claim_users,
  COALESCE(rd.redeem_users, 0) AS redeem_users
FROM params p
CROSS JOIN bounds b
CROSS JOIN deliv d
CROSS JOIN opens o
CROSS JOIN clicks c
CROSS JOIN unsubs u
CROSS JOIN entries en
CROSS JOIN claims cl
CROSS JOIN redeems rd
LEFT JOIN meta m ON TRUE
"""


def _der_private_key_from_pem(pem: str) -> bytes:
    """Load a PEM private key (Cloud Agent secret) into DER PKCS8 bytes."""
    try:
        from cryptography.hazmat.backends import default_backend
        from cryptography.hazmat.primitives import serialization
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError(
            "cryptography is required for SNOWFLAKE_PRIVATE_KEY. "
            "pip install -r requirements.txt"
        ) from exc

    pem_text = pem.strip().replace("\\n", "\n")
    passphrase = os.environ.get("SNOWFLAKE_PRIVATE_KEY_PASSPHRASE")
    password_bytes = passphrase.encode("utf-8") if passphrase else None
    key = serialization.load_pem_private_key(
        pem_text.encode("utf-8"),
        password=password_bytes,
        backend=default_backend(),
    )
    return key.private_bytes(
        encoding=serialization.Encoding.DER,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )


def connect() -> Any:
    if snowflake is None:
        raise RuntimeError(
            "snowflake-connector-python is not installed. "
            "pip install -r requirements.txt"
        )
    account = os.environ.get("SNOWFLAKE_ACCOUNT", SNOWFLAKE_DEFAULTS["account"])
    user = os.environ.get("SNOWFLAKE_USER", SNOWFLAKE_DEFAULTS["user"])
    warehouse = os.environ.get("SNOWFLAKE_WAREHOUSE", SNOWFLAKE_DEFAULTS["warehouse"])
    role = os.environ.get("SNOWFLAKE_ROLE", SNOWFLAKE_DEFAULTS["role"])
    password = os.environ.get("SNOWFLAKE_PASSWORD")
    pem = os.environ.get("SNOWFLAKE_PRIVATE_KEY")
    key_file = os.environ.get("SNOWFLAKE_PRIVATE_KEY_PATH") or SNOWFLAKE_DEFAULTS[
        "private_key_file"
    ]

    kwargs: Dict[str, Any] = {
        "account": account,
        "user": user,
        "warehouse": warehouse,
        "role": role,
    }
    if password:
        kwargs["password"] = password
    elif pem:
        kwargs["authenticator"] = "SNOWFLAKE_JWT"
        kwargs["private_key"] = _der_private_key_from_pem(pem)
    elif key_file and Path(key_file).is_file():
        kwargs["authenticator"] = "SNOWFLAKE_JWT"
        kwargs["private_key_file"] = key_file
    else:
        raise RuntimeError(
            "Snowflake JWT auth needs SNOWFLAKE_PRIVATE_KEY (PEM text, for Cloud Agents) "
            "or SNOWFLAKE_PRIVATE_KEY_PATH pointing at a key file. "
            "Set SNOWFLAKE_PASSWORD only for password auth."
        )

    return snowflake.connector.connect(**kwargs)


def fetch_row(canvas_id: str) -> Dict[str, Any]:
    conn = connect()
    try:
        cur = conn.cursor()
        cur.execute(FUNNEL_SQL, (canvas_id,))
        cols = [c[0].lower() for c in cur.description]
        row = cur.fetchone()
        if not row:
            return {}
        return dict(zip(cols, row))
    finally:
        conn.close()


def _rate(num: int, den: int) -> Optional[float]:
    if den <= 0:
        return None
    return round(num / den, 6)


def _fmt_ts(val: Any) -> Optional[str]:
    if val is None:
        return None
    if hasattr(val, "isoformat"):
        return val.isoformat()
    return str(val)


def build_metrics(canvas_id: str, row: Dict[str, Any]) -> Dict[str, Any]:
    touches = int(row.get("touches") or 0)
    deliveries = int(row.get("deliveries") or 0)
    opens = int(row.get("opens") or 0)
    clicks = int(row.get("clicks") or 0)
    unsubs = int(row.get("unsubs") or 0)
    entry_users = int(row.get("entry_users") or 0)
    claim_users = int(row.get("claim_users") or 0)
    redeem_users = int(row.get("redeem_users") or 0)

    first_ts = _fmt_ts(row.get("first_send_ts"))
    last_ts = _fmt_ts(row.get("last_send_ts"))
    if first_ts and last_ts:
        date_range = f"{first_ts[:10]} → {last_ts[:10]}"
    else:
        date_range = None

    return {
        "canvas_id": canvas_id,
        "campaign_name": row.get("campaign_name") or "UNKNOWN",
        "date_range": date_range,
        "audience_size": entry_users or None,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "email": {
            "touches": touches,
            "deliveries": deliveries,
            "opens": opens,
            "open_rate": _rate(opens, deliveries),
            "clicks": clicks,
            "click_rate": _rate(clicks, deliveries),
            "unsubs": unsubs,
            "unsub_rate": _rate(unsubs, deliveries),
        },
        "claims": {
            "users": claim_users,
            "claim_rate": _rate(claim_users, deliveries),
        },
        "transactions": {
            "users": redeem_users,
            "redeem_rate": _rate(redeem_users, deliveries),
            "claim_to_redeem_rate": _rate(redeem_users, claim_users),
        },
        "canvas": {
            "entry_users": entry_users,
        },
        "definitions": {
            "touches": "COUNT(*) on USERS_MESSAGES_EMAIL_SEND_SHARED (event ID unique)",
            "deliveries": "COUNT(*) on USERS_MESSAGES_EMAIL_DELIVERY_SHARED",
            "opens": "non-MACHINE_OPEN opens on USERS_MESSAGES_EMAIL_OPEN_SHARED",
            "clicks": "non-bot clicks on USERS_MESSAGES_EMAIL_CLICK_SHARED",
            "unsubs": "COUNT(*) on USERS_MESSAGES_EMAIL_UNSUBSCRIBE_SHARED",
            "open_rate": "opens / deliveries",
            "click_rate": "clicks / deliveries",
            "unsub_rate": "unsubs / deliveries",
            "claim_users": "DISTINCT EXTERNAL_USER_ID on USERS_CANVAS_CONVERSION_SHARED where behavior offer_claimed",
            "claim_rate": "claim_users / deliveries",
            "redeem_users": "DISTINCT EXTERNAL_USER_ID on USERS_CANVAS_CONVERSION_SHARED where behavior credit_redeemed",
            "redeem_rate": "redeem_users / deliveries",
            "claim_to_redeem_rate": "redeem_users / claim_users",
            "entry_users": "DISTINCT EXTERNAL_USER_ID on USERS_CANVAS_ENTRY_SHARED",
        },
        "source_tables": [
            "braze.datalake_sharing.CHANGELOGS_CANVAS_SHARED",
            "braze.datalake_sharing.USERS_MESSAGES_EMAIL_SEND_SHARED",
            "braze.datalake_sharing.USERS_MESSAGES_EMAIL_DELIVERY_SHARED",
            "braze.datalake_sharing.USERS_MESSAGES_EMAIL_OPEN_SHARED",
            "braze.datalake_sharing.USERS_MESSAGES_EMAIL_CLICK_SHARED",
            "braze.datalake_sharing.USERS_MESSAGES_EMAIL_UNSUBSCRIBE_SHARED",
            "braze.datalake_sharing.USERS_CANVAS_ENTRY_SHARED",
            "braze.datalake_sharing.USERS_CANVAS_CONVERSION_SHARED",
        ],
        "dq": {"status": "PENDING", "checks": []},
    }


def run_dq(metrics: Dict[str, Any]) -> Tuple[str, List[Dict[str, str]]]:
    """Return (status, checks). status in OK | WARNING | ERROR."""
    checks: List[Dict[str, str]] = []
    email = metrics.get("email") or {}
    required = [
        "campaign_name",
        "canvas_id",
        "email.touches",
        "email.deliveries",
        "email.opens",
        "email.clicks",
        "email.open_rate",
        "email.click_rate",
        "email.unsub_rate",
    ]

    def _get(path: str) -> Any:
        cur: Any = metrics
        for part in path.split("."):
            if not isinstance(cur, dict) or part not in cur:
                return None
            cur = cur[part]
        return cur

    worst = "OK"

    def bump(level: str) -> None:
        nonlocal worst
        order = {"OK": 0, "WARNING": 1, "ERROR": 2}
        if order[level] > order[worst]:
            worst = level

    for key in required:
        val = _get(key)
        if val is None or val == "":
            checks.append(
                {
                    "name": f"required_key:{key}",
                    "level": "ERROR",
                    "message": f"Missing required key {key}",
                }
            )
            bump("ERROR")

    deliveries = int(email.get("deliveries") or 0)
    touches = int(email.get("touches") or 0)
    opens = int(email.get("opens") or 0)
    clicks = int(email.get("clicks") or 0)

    if deliveries <= 0:
        checks.append(
            {
                "name": "deliveries_gt_0",
                "level": "ERROR",
                "message": f"deliveries={deliveries}; expected > 0 for Canvas {metrics.get('canvas_id')}",
            }
        )
        bump("ERROR")
    else:
        checks.append(
            {
                "name": "deliveries_gt_0",
                "level": "OK",
                "message": f"deliveries={deliveries}",
            }
        )

    # Funnel sanity: touches ≥ deliveries ≥ opens ≥ clicks
    if not (touches >= deliveries >= opens >= clicks):
        checks.append(
            {
                "name": "funnel_sanity",
                "level": "ERROR",
                "message": (
                    f"Funnel violated: touches={touches}, deliveries={deliveries}, "
                    f"opens={opens}, clicks={clicks} "
                    "(expected touches ≥ deliveries ≥ opens ≥ clicks)"
                ),
            }
        )
        bump("ERROR")
    else:
        checks.append(
            {
                "name": "funnel_sanity",
                "level": "OK",
                "message": (
                    f"touches={touches} ≥ deliveries={deliveries} ≥ "
                    f"opens={opens} ≥ clicks={clicks}"
                ),
            }
        )

    open_rate = email.get("open_rate")
    click_rate = email.get("click_rate")
    unsub_rate = email.get("unsub_rate")
    if open_rate is not None and not (0 <= open_rate <= 1):
        checks.append(
            {
                "name": "open_rate_bounds",
                "level": "WARNING",
                "message": f"open_rate={open_rate} outside [0,1]",
            }
        )
        bump("WARNING")
    if click_rate is not None and not (0 <= click_rate <= 1):
        checks.append(
            {
                "name": "click_rate_bounds",
                "level": "WARNING",
                "message": f"click_rate={click_rate} outside [0,1]",
            }
        )
        bump("WARNING")
    if unsub_rate is not None and unsub_rate > 0.05:
        # Informational guardrail flag — does not block slides (rates can be valid).
        checks.append(
            {
                "name": "unsub_rate_elevated",
                "level": "INFO",
                "message": f"unsub_rate={unsub_rate} > 5% — call out in Guardrail section",
            }
        )

    if metrics.get("campaign_name") == "UNKNOWN":
        checks.append(
            {
                "name": "campaign_name_resolved",
                "level": "WARNING",
                "message": "Canvas name not found in CHANGELOGS_CANVAS_SHARED",
            }
        )
        bump("WARNING")

    return worst, checks


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "canvas_id",
        help="Braze CANVAS_API_ID (UUID). Do not pass numeric CANVAS_ID.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUT,
        help=f"Output JSON path (default: {DEFAULT_OUT})",
    )
    args = parser.parse_args(argv)

    canvas_id = args.canvas_id.strip()
    if not canvas_id:
        print("ERROR: empty canvas_id", file=sys.stderr)
        return 2

    try:
        row = fetch_row(canvas_id)
    except Exception as exc:  # noqa: BLE001 — surface to agent clearly
        print(f"ERROR: Snowflake query failed: {exc}", file=sys.stderr)
        return 2

    if not row:
        print("ERROR: no rows returned for canvas", file=sys.stderr)
        return 2

    metrics = build_metrics(canvas_id, row)
    status, checks = run_dq(metrics)
    metrics["dq"] = {"status": status, "checks": checks}

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")

    print(f"Wrote {args.out}")
    print(f"DQ status: {status}")
    for c in checks:
        print(f"  [{c['level']}] {c['name']}: {c['message']}")

    email = metrics["email"]
    print(
        f"Summary: {metrics['campaign_name']} | "
        f"deliv={email['deliveries']} open%={email['open_rate']} "
        f"click%={email['click_rate']} unsub%={email['unsub_rate']}"
    )

    # Agent must stop on WARNING or ERROR (per REDEEM-585 / orchestration rule).
    if status in ("WARNING", "ERROR"):
        print(
            f"\nSTOP: DQ {status} — do not run build_slides.py until resolved.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
