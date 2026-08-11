#!/usr/bin/env python3
"""
Generate report_template.pptx with {{token}} placeholders (REDEEM-587).

Tokens align with report-headers Skills + token_map.py.
Run:  python create_report_template.py
"""

from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

REPO = Path(__file__).resolve().parent
OUT = REPO / "report_template.pptx"

# inKind-ish deep teal — avoid purple/cream AI defaults
TEAL = RGBColor(0x0B, 0x3D, 0x3A)
INK = RGBColor(0x1A, 0x1A, 0x1A)
MUTED = RGBColor(0x5C, 0x5C, 0x5C)


def _set_run(run, text: str, size: int, bold: bool = False, color=INK) -> None:
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = "Calibri"


def add_title_block(slide, title: str, subtitle: str = "") -> None:
    box = slide.shapes.add_textbox(Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.7))
    tf = box.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    _set_run(p.add_run(), title, 28, bold=True, color=TEAL)
    if subtitle:
        p2 = tf.add_paragraph()
        _set_run(p2.add_run(), subtitle, 14, color=MUTED)


def add_body(slide, lines: list[str], top: float = 1.2) -> None:
    box = slide.shapes.add_textbox(Inches(0.6), Inches(top), Inches(12.1), Inches(5.8))
    tf = box.text_frame
    tf.word_wrap = True
    tf.clear()
    first = True
    for line in lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(8)
        _set_run(p.add_run(), line, 16, color=INK)


def build() -> Path:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]  # blank

    # 1 — Title
    s = prs.slides.add_slide(blank)
    add_title_block(s, "Campaign Report", "inKind · Automated metrics")
    add_body(
        s,
        [
            "{{campaign_name}}",
            "Canvas: {{canvas_id}}",
            "Dates: {{date_range}}",
            "Audience: {{audience_size}}",
        ],
        top=1.5,
    )

    # 2 — Overview / mechanic
    s = prs.slides.add_slide(blank)
    add_title_block(s, "Campaign Overview")
    add_body(
        s,
        [
            "Offer summary: {{offer_summary}}",
            "% back rate: {{percent_back_rate}}",
            "Treatment size: {{treatment_size}}",
            "Control size: {{control_size}}",
            "Audience size: {{audience_size}}",
        ],
    )

    # 3 — Engagement
    s = prs.slides.add_slide(blank)
    add_title_block(s, "Engagement Driving Success", "Email funnel (MVP)")
    add_body(
        s,
        [
            "Touches: {{email_touches}}",
            "Deliveries: {{email_deliveries}}",
            "Opens: {{email_opens}}  ·  Open rate: {{email_open_rate}}",
            "Clicks: {{email_clicks}}  ·  Click rate: {{email_click_rate}}",
        ],
    )

    # 4 — Guardrail
    s = prs.slides.add_slide(blank)
    add_title_block(s, "Guardrail — Unsubscribe / Opt-out")
    add_body(
        s,
        [
            "Email unsubscribe rate: {{email_unsub_rate}}",
            "(opens exclude machine opens; clicks exclude suspected bots)",
        ],
    )

    # 5 — Claims (Later)
    s = prs.slides.add_slide(blank)
    add_title_block(s, "Claims Driving Success", "Pending — post-MVP")
    add_body(
        s,
        [
            "Claims: {{claims_count}}",
            "Claim rate: {{claim_rate}}",
        ],
    )

    # 6 — Transactions (Later)
    s = prs.slides.add_slide(blank)
    add_title_block(s, "Transactions Driving Success", "Pending — post-MVP")
    add_body(
        s,
        [
            "Redemptions: {{redemptions_count}}",
            "Redeem rate: {{redeem_rate}}",
            "Claim → redeem: {{claim_to_redeem_rate}}",
        ],
    )

    # 7 — Revenue (Later)
    s = prs.slides.add_slide(blank)
    add_title_block(s, "Revenue Driving Success", "Pending — post-MVP")
    add_body(
        s,
        [
            "Overspend: {{overspend}}",
            "Dollars per user: {{dollars_per_user}}",
        ],
    )

    # 8 — Incrementality (Later)
    s = prs.slides.add_slide(blank)
    add_title_block(s, "Incrementality Driving Success", "Pending — post-MVP")
    add_body(
        s,
        [
            "Lift overspend: {{lift_overspend}}",
            "Lift $/user: {{lift_dollars_per_user}}",
            "Lift txn/user: {{lift_txn_per_user}}",
        ],
    )

    prs.save(OUT)
    return OUT


if __name__ == "__main__":
    path = build()
    print(f"Wrote {path}")
