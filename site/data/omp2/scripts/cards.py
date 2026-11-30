"""Extract company cards from CV VC reports using pdfplumber column geometry.

Each card is one cell of a 2-column grid: a company name, a description, "Founded: YYYY",
"Headquarters: Country", and money blocks ("$X TOTAL FUNDING" / "$Y FUNDING Q1-Q4 2022").

The money printed directly under a name belongs to that name. Text-only extraction scrambles
this, which is why every card here is validated by x-position against the page midpoint.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pdfplumber

ROOT = Path(__file__).resolve().parent.parent
MONEY = re.compile(r"\$[\d,]{4,}")
YEAR_IN = re.compile(r"FUNDING\s+Q1\s*-\s*Q4\s*(20\d\d)|FUNDING\s+Q1\s*(20\d\d)")


def page_cards(page) -> list[dict]:
    words = page.extract_words()
    if not words:
        return []
    mid = page.width / 2
    # cluster by vertical bands: a card starts at a line whose text looks like a company name
    lines: dict[float, list] = {}
    for w in words:
        lines.setdefault(round(w["top"] / 3) * 3, []).append(w)
    ys = sorted(lines)
    cards = []
    cur: dict = {"left": {}, "right": {}}
    for idx, y in enumerate(ys):
        ws = sorted(lines[y], key=lambda w: w["x0"])
        left = [w for w in ws if w["x0"] < mid]
        right = [w for w in ws if w["x0"] >= mid]
        for side, group in (("left", left), ("right", right)):
            if not group:
                continue
            text = " ".join(w["text"] for w in group)
            money = MONEY.findall(text)
            if money and "TOTAL FUNDING" in text.upper():
                cur[side] = cur.get(side) or {}
                cur[side].setdefault("total", money[0])
            elif money and "FUNDING" in text.upper():
                cur[side] = cur.get(side) or {}
                m = YEAR_IN.search(text.upper())
                yr = (m.group(1) or m.group(2)) if m else None
                cur[side].setdefault("rounds", []).append({"amount": money[0], "year": yr})
            elif re.fullmatch(r"[A-Z][A-Za-z0-9&.'\- ]{2,28}", text.strip()) and side:
                # candidate company name: short capitalised line, no digits-heavy content
                if not any(k in text for k in ("FUNDING", "Founded", "Headquarters", "LAST")):
                    if cur[side]:
                        cards.append(cur[side])
                    cur[side] = {"name": text.strip(), "rounds": []}
    for side in ("left", "right"):
        if cur.get(side):
            cards.append(cur[side])
    return [c for c in cards if c.get("name")]


def main() -> None:
    reports = {
        "cvvc2022": "raw/reports/bitcoinke-io-wp-content-uploads-2023-04-CV-VC-African-Blockchain-Report-1-pdf-56534a63.pdf",
        "cvvc2024": "raw/reports/cib-absa-africa-wp-content-uploads-2024-07-CVVC-AfricaBlockchainReport-2024-FINA-89c1014a.pdf",
    }
    out = {}
    for tag, rel in reports.items():
        p = ROOT / rel
        if not p.exists():
            print("missing", rel)
            continue
        rows = []
        with pdfplumber.open(p) as pdf:
            for i, pg in enumerate(pdf.pages):
                txt = (pg.extract_text() or "").lower()
                if "funded blockchain compan" not in txt and "total funding" not in txt:
                    continue
                for c in page_cards(pg):
                    c["page"] = i + 1
                    rows.append(c)
        out[tag] = rows
        print(f"{tag}: {len(rows)} cards")
        for r in rows[:12]:
            print("  ", r)
    (ROOT / "notes_tmp" / "cards.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
