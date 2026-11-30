"""Extract funded-company cards from CV VC reports, column-safe.

Fix vs cards2.py: left and right halves are processed as separate, independently sorted streams of
words, so a "Headquarters:" line can only ever pair with words from its own column. Money lines are
paired with the caption that sits within +/-22pt vertically in the same column, and the reporting-year
figure ("FUNDING Q1 - Q4 2022") is kept separately from the lifetime total.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pdfplumber

ROOT = Path(__file__).resolve().parent.parent
MONEY = re.compile(r"^\$[\d,]{4,}$")
CAPT = re.compile(r"(TOTAL FUNDING|FUNDING Q1\s*-\s*Q4\s*(20\d\d)|FUNDING Q1\s*(20\d\d))", re.I)
STOP = {"Founded:", "Headquarters:", "LAST FUNDING TYPE", "TOTAL FUNDING"}


def column_lines(page, left: bool):
    ws = [w for w in page.extract_words() if (w["x0"] < page.width / 2) == left]
    rows: dict[int, list] = {}
    for w in ws:
        rows.setdefault(round(w["top"] / 2) * 2, []).append(w)
    return [(y, " ".join(w["text"] for w in sorted(rows[y], key=lambda w: w["x0"])).strip())
            for y in sorted(rows)]


def parse(path: Path, pages: list[int]) -> list[dict]:
    out = []
    with pdfplumber.open(path) as pdf:
        for pno in pages:
            page = pdf.pages[pno - 1]
            for left in (True, False):
                col = column_lines(page, left)
                # index name lines: short, capitalised, followed by money
                for i, (y, text) in enumerate(col):
                    if not text or len(text) > 34 or MONEY.match(text):
                        continue
                    if text in STOP or CAPT.search(text) or text[0].isdigit():
                        continue
                    if i + 1 >= len(col) or not MONEY.match(col[i + 1][1]):
                        continue
                    name = text
                    block = col[i:min(i + 34, len(col))]
                    money: list[tuple[int, int]] = []  # (y, amount)
                    for by, btext in block:
                        if MONEY.match(btext):
                            money.append((by, int(btext.replace("$", "").replace(",", ""))))
                    # attach captions: nearest money above within 22pt
                    total = period = None
                    period_year = None
                    for by, amt in money:
                        cap = None
                        for cy, ctext in block:
                            if abs(cy - by) <= 22:
                                m = CAPT.search(ctext)
                                if m:
                                    cap = m.group(0)
                                    break
                        if cap is None:
                            continue
                        if cap.upper() == "TOTAL FUNDING":
                            total = amt
                        else:
                            ym = re.search(r"(20\d\d)", cap)
                            if ym:
                                period, period_year = amt, int(ym.group(1))
                    founded = hq = rnd = None
                    for k, (by, btext) in enumerate(block):
                        if btext.startswith("Founded:") and k + 1 < len(block):
                            yy = re.search(r"(20\d\d)", block[k + 1][1])
                            if yy:
                                founded = int(yy.group(1))
                        if btext.startswith("Headquarters:") and k + 1 < len(block):
                            parts = block[k + 1][1]
                            m = re.match(r"(.+?)\s+(Seed Round|Pre Seed Round|Pre-Seed.*|Venture Round|"
                                         r"Series [A-C].*|Private.*|Angel.*|Grant.*)$", parts)
                            if m:
                                hq, rnd = m.group(1).strip(), m.group(2).strip()
                            else:
                                hq = parts.strip()
                    if period or total:
                        out.append({"name": name, "amount_total": total, "amount_period": period,
                                    "period_year": period_year, "founded": founded, "hq": hq,
                                    "round": rnd, "page": pno, "col": "L" if left else "R"})
    # dedupe by name keeping the largest evidence
    best: dict[str, dict] = {}
    for r in out:
        k = r["name"].lower()
        if k not in best or (r["amount_period"] or 0) > (best[k]["amount_period"] or 0):
            best[k] = r
    return list(best.values())


def main() -> None:
    jobs = {
        "cvvc2022": ("raw/reports/bitcoinke-io-wp-content-uploads-2023-04-CV-VC-African-Blockchain-Report-1-pdf-56534a63.pdf",
                     list(range(30, 39))),
    }
    res = {}
    for tag, (rel, pages) in jobs.items():
        p = ROOT / rel
        rows = parse(p, pages)
        res[tag] = rows
        print(f"{tag}: {len(rows)} cards")
        for r in rows:
            print(f"  {r['name']:20} period={str(r['amount_period']):>12} ({r['period_year']}) "
                  f"total={str(r['amount_total']):>12} {r['hq']} | {r['round']}")
    (ROOT / "notes_tmp" / "cards3.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
