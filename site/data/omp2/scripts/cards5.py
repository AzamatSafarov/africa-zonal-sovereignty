"""Final CV VC card extractor: segment each card by its name anchor, then read inside the segment.

Left card anchor: name word with x0 < 60. Right card anchor: 420 < x0 < 450.
A card spans from its name anchor to the next anchor in the same column.
Inside the segment: money lines are pure "$N" strings; the first is the lifetime total, the second
is the period figure whose year comes from the 'FUNDING Q1 - Q4 YYYY' caption in the same segment.
Founded / Headquarters are read from the metadata block. Nothing crosses a card boundary.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pdfplumber

ROOT = Path(__file__).resolve().parent.parent
MONEY = re.compile(r"^\$[\d,]{4,}$")
CAPT_Q = re.compile(r"FUNDING Q1\s*-\s*Q4\s*(20\d\d)", re.I)
CAPT_Q1 = re.compile(r"FUNDING Q1\s+(20\d\d)", re.I)
ROUNDS = r"(Seed Round|Pre Seed Round|Pre-Seed Round|Venture Round|Series [A-C]|Private Round|Grant)"


def lines(page, band: str):
    """Lines restricted to ONE card column, so left and right cards never mix."""
    rows: dict[int, list] = {}
    for w in page.extract_words():
        left = w["x0"] < 410
        if (band == "L") != left:
            continue
        rows.setdefault(round(w["top"]), []).append(w)
    out = []
    for y in sorted(rows):
        ws = sorted(rows[y], key=lambda w: w["x0"])
        out.append((y, ws[0]["x0"], " ".join(w["text"] for w in ws)))
    return out


def anchors(ls, band: str):
    A = []
    for i, (y, x0, text) in enumerate(ls):
        if band == "L":
            ok = x0 < 40
        else:
            ok = 405 < x0 < 460
        if ok and 2 < len(text) <= 32:
            if i + 1 < len(ls) and MONEY.match(ls[i + 1][2]) and ls[i + 1][0] - y <= 16:
                A.append(i)
    return A


def parse_page(page):
    out = []
    for band in ("L", "R"):
        out += parse_band(page, band)
    return out


def parse_band(page, band):
    ls = lines(page, band)
    A = anchors(ls, band)
    out = []
    for n, ai in enumerate(A):
        y0 = ls[ai][0]
        y1 = ls[A[n + 1]][0] if n + 1 < len(A) else y0 + 220
        seg = [l for l in ls if y0 <= l[0] < y1]
        name = ls[ai][2]
        money = [(y, t) for y, _, t in seg if MONEY.match(t)]
        total = int(money[0][1][1:].replace(",", "")) if money else None
        period = int(money[1][1][1:].replace(",", "")) if len(money) > 1 else None
        year = None
        for _, _, t in seg:
            m = CAPT_Q.search(t) or CAPT_Q1.search(t)
            if m:
                year = int(m.group(1))
                break
        founded = None
        for k, (yy, _, t) in enumerate(seg):
            if t.startswith("Founded:") and k + 1 < len(seg):
                mm = re.search(r"(20\d\d)", seg[k + 1][2])
                if mm:
                    founded = int(mm.group(1))
                    break
        hq = rnd = None
        for k, (yy, _, t) in enumerate(seg):
            if t.startswith("Headquarters:") and k + 1 < len(seg):
                parts = seg[k + 1][2]
                m = re.search(ROUNDS, parts)
                if m:
                    hq = parts[: m.start()].strip()
                    rnd = m.group(1)
                else:
                    hq = parts.strip()
                break
        out.append({"name": name, "total": total, "period": period, "year": year,
                    "founded": founded, "hq": hq, "round": rnd, "page": page.page_number})
    return out


def main():
    rel = ("raw/reports/bitcoinke-io-wp-content-uploads-2023-04-CV-VC-African-Blockchain-Report-1-pdf-"
           "56534a63.pdf")
    rows = []
    with pdfplumber.open(ROOT / rel) as pdf:
        for pno in list(range(30, 39)):
            rows += parse_page(pdf.pages[pno - 1])
    best: dict[str, dict] = {}
    for r in rows:
        k = r["name"].lower()
        if k not in best or (r["period"] or 0) > (best[k]["period"] or 0):
            best[k] = r
    out = list(best.values())
    print(f"{len(out)} cards")
    for r in out:
        print(f"  {r['name']:18} total={str(r['total']):>11} period={str(r['period']):>11} "
              f"y={r['year']} founded={r['founded']} {str(r['hq']):14} {str(r['round'])[:14]}")
    (ROOT / "notes_tmp" / "cards5.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
