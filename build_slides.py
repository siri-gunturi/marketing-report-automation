#!/usr/bin/env python3
"""
Fill report_template.pptx from metrics_output.json (REDEEM-588 / REDEEM-589).

Usage:
  python build_slides.py <canvas_id>
  python build_slides.py <canvas_id> --metrics metrics_output.json --out report_<id>.pptx

Deterministic: same JSON → same deck. No Snowflake, no LLM.
Requires DQ OK from fetch_metrics.py before calling (orchestration rule).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict

from pptx import Presentation

from token_map import apply_replacements, resolve_tokens

REPO = Path(__file__).resolve().parent
DEFAULT_TEMPLATE = REPO / "report_template.pptx"
DEFAULT_METRICS = REPO / "metrics_output.json"


def _replace_in_paragraph(paragraph, values: Dict[str, str]) -> None:
    """Replace tokens across runs while preserving run formatting where possible."""
    if not paragraph.runs:
        return
    full = "".join(run.text for run in paragraph.runs)
    if "{{" not in full:
        return
    new_text = apply_replacements(full, values)
    if new_text == full:
        return
    # Put all text in first run; clear the rest (keeps first-run font styling).
    paragraph.runs[0].text = new_text
    for run in paragraph.runs[1:]:
        run.text = ""


def _replace_in_shape(shape, values: Dict[str, str]) -> None:
    if not shape.has_text_frame:
        return
    for paragraph in shape.text_frame.paragraphs:
        _replace_in_paragraph(paragraph, values)


def _replace_in_table(shape, values: Dict[str, str]) -> None:
    if not shape.has_table:
        return
    for row in shape.table.rows:
        for cell in row.cells:
            for paragraph in cell.text_frame.paragraphs:
                _replace_in_paragraph(paragraph, values)


def fill_presentation(template: Path, metrics: Dict[str, Any], out: Path) -> Path:
    values = resolve_tokens(metrics)
    prs = Presentation(str(template))
    for slide in prs.slides:
        for shape in slide.shapes:
            _replace_in_shape(shape, values)
            if shape.has_table:
                _replace_in_table(shape, values)
    out.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out))
    return out


def load_metrics(path: Path, canvas_id: str) -> Dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Run: python fetch_metrics.py {canvas_id}"
        )
    data = json.loads(path.read_text(encoding="utf-8"))
    file_id = data.get("canvas_id")
    if file_id and file_id != canvas_id:
        print(
            f"WARNING: metrics canvas_id={file_id} != arg={canvas_id}; using file metrics.",
            file=sys.stderr,
        )
    dq = (data.get("dq") or {}).get("status")
    if dq in ("WARNING", "ERROR"):
        raise SystemExit(
            f"STOP: metrics DQ status is {dq}. Fix fetch_metrics / data before building slides."
        )
    return data


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("canvas_id", help="Braze CANVAS_API_ID (for output naming)")
    parser.add_argument(
        "--metrics",
        type=Path,
        default=DEFAULT_METRICS,
        help=f"metrics JSON (default: {DEFAULT_METRICS})",
    )
    parser.add_argument(
        "--template",
        type=Path,
        default=DEFAULT_TEMPLATE,
        help=f"PPT template (default: {DEFAULT_TEMPLATE})",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output path (default: report_<canvas_id>.pptx)",
    )
    args = parser.parse_args(argv)

    canvas_id = args.canvas_id.strip()
    safe = re.sub(r"[^a-zA-Z0-9_-]+", "_", canvas_id)[:48]
    out = args.out or (REPO / f"report_{safe}.pptx")

    if not args.template.exists():
        print(
            f"Template missing: {args.template}\n"
            "Run: python create_report_template.py",
            file=sys.stderr,
        )
        return 2

    try:
        metrics = load_metrics(args.metrics, canvas_id)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    path = fill_presentation(args.template, metrics, out)
    values = resolve_tokens(metrics)
    print(f"Wrote {path}")
    print(
        f"Summary: {values['campaign_name']} | "
        f"deliv={values['email_deliveries']} "
        f"open={values['email_open_rate']} "
        f"click={values['email_click_rate']} "
        f"unsub={values['email_unsub_rate']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
