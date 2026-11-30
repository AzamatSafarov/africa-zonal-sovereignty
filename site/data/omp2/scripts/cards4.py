"""Extract funded-company cards from CV VC reports (final, geometry-verified).

Page structure on the 'funded companies' spreads is two cards side by side, each card being:
    [band]  <Company>        <- x~28 (left card) or x~426 (right card)
            $TOTAL           <- x~318 / x~722, 6-8pt below the name
            TOTAL FUNDING
            <description, starting with the company name again at x~101 / x~500>
            $PERIOD          <- second money block, with caption FUNDING Q1-Q4 YYYY / FUNDING Q1 YYYY
            Founded: YYYY
            Headquarters: Country <round type>

Anchoring rule: a card exists where a short name line is followed within 15pt by a money line in
the SAME x-band. That avoids the description's repeated company name (which sits *below* the money).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pdfplumber

ROOT = Path(__file__).resolve().parent.parent
MONEY = re.compile(r"^\$[\d,]{4,}$")
CAPT = re.compile(r"(TOTAL FUNDING|FUNDING Q1\s*-\s*Q4\s*(20\d\d)|FUNDING Q1\s*(20\d\d))", re.I)
BAND = 410  # page width 842; left card < 410, right card >= 410


def card_band(w):
    return "L" if w["x0"] < BAND else "R"


def parse_page(page) -> list[dict]:
    words = page.extract_words()
    bands: dict[str, dict[int, list]] = {"L": {}, "R": {}}
    for w in words:
        b = card_band(w)
        bands[b].setdefault(round(w["top"]), []).append(w)
    found = []
    for band, rows in bands.items():
        ys = sorted(rows)
        lines = [(y, " ".join(x["text"] for x in sorted(rows[y], key=lambda w: w["x0"])).strip()) for y in ys]
        for i, (y, text) in enumerate(lines):
            if not text or len(text) > 32 or MONEY.match(text):
                continue
            if not text[0].isupper() or text.endswith(".") or text[0].isdigit():
                continue
            if text in ("Founded:", "Headquarters:", "LAST FUNDING TYPE", "TOTAL FUNDING"):
                continue
            if CAPT.search(text):
                continue
            # money must sit just below in the same band
            money_y = None
            for j in range(i + 1, min(i + 4, len(lines))):
                if MONEY.match(lines[j][1]) and lines[j][0] - y <= 15:
                    money_y = j
                    break
            if money_y is None:
                continue
            total = int(lines[money_y][1].replace("$", "").replace(",", ""))
            # walk forward until the next anchor (next name+money pair) to collect period + metadata
            period = period_year = None
            founded = hq = rnd = None
            k = money_y + 1
            while k < len(lines):
                yy, tt = lines[k]
                if MONEY.match(tt):
                    # caption within +/-25pt below
                    for m2 in range(k + 1, min(k + 4, len(lines))):
                        c = CAPT.search(lines[m2][1])
                        if c and lines[m2][0] - yy <= 25:
                            if c.group(1).upper() != "TOTAL FUNDING":
                                ym = re.search(r"(20\d\d)", c.group(0))
                                if ym and period is None:
                                    period, period_year = int(tt.replace("$", "").replace(",", "")), int(ym.group(1))
                            break
                if tt.startswith("Founded:") and k + 1 < len(lines):
                    ym = re.search(r"(20\d\d)", lines[k + 1][1])
                    if ym and founded is None:
                        founded = int(ym.group(1))
                if tt.startswith("Headquarters:") and k + 1 < len(lines) and hq is None:
                    parts = lines[k + 1][1]
                    m = re.match(r"(.+?)\s+(Seed Round|Pre Seed Round|Pre-Seed.*|Venture Round|Series [A-C].*)$", parts)
                    hq, rnd = (m.group(1).strip(), m.group(2).strip()) if m else (parts.strip(), None)
                # stop at next name+money anchor
                if (k + 1 < len(lines) and MONEY.match(lines[k + 1][1])
                        and lines[k + 1][0] - yy <= 15 and 0 < len(tt) <= 32
                        and tt[0].isupper() and not tt.endswith(".") and not CAPT.search(tt)):
                    break
                k += 1
            found.append({"name": text, "total": total, "period": period, "period_year": period_year,
                          "founded": founded, "hq": hq, "round": rnd,
                          "page": page.page_number, "band": band})
    return found


def main() -> None:
    rel = ("raw/reports/bitcoinke-io-wp-content-uploads-2023-04-CV-VC-African-Blockchain-Report-1-pdf-"
           "56534a63.pdf")
    p = ROOT / rel
    rows: list[dict] = []
    with pdfplumber.open(p) as pdf:
        for pno in range(30, 39):
            rows.extend(parse_page(pdf.pages[pno - 1]))
    best: dict[str, dict] = {}
    for r in rows:
        k = r["name"].lower()
        score = (r["period"] or 0) + (r["total"] or 0)
        if k not in best or score > (best[k]["period"] or 0) + (best[k]["total"] or 0):
            best[k] = r
    out = list(best.values())
    print(f"{len(out)} cards")
    for r in out:
        print(f"  {r['name']:20} TOTAL={str(r['total']):>11} PERIOD={str(r['period']):>11} "
              f"({r['period_year']}) {str(r['hq']):16} {str(r['round'])[:16]}")
    (ROOT / "notes_tmp" / "cards4.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
