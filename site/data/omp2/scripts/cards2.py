"""Extract one row per funded company from the CV VC 'Funded companies at a glance' pages.

Layout per card (verified on cvvc2022 p30-38):
    <Company>            <- name line, x < or >= page mid
    $X                   <- money line immediately below the name
    TOTAL FUNDING | FUNDING Q1 - Q4 2022 | FUNDING Q1 2023   <- caption below/next to money
    <description ...>
    Founded: <year>
    Headquarters: <country> <round type>

So: name->money pairing is positional (same column, next line down), and the period comes from
the caption that sits within the same card block. Nothing is inferred from reading order.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pdfplumber

ROOT = Path(__file__).resolve().parent.parent
MONEY = re.compile(r"^\$[\d,]{4,}$")
CAPT = re.compile(r"(TOTAL FUNDING|FUNDING Q1\s*-\s*Q4\s*(20\d\d)|FUNDING Q1\s*(20\d\d))", re.I)
YEAR = re.compile(r"Q1\s*-\s*Q4\s*(20\d\d)|Q1\s*(20\d\d)")


def lines_of(page):
    bucket: dict[int, list] = {}
    for w in page.extract_words():
        bucket.setdefault(round(w["top"] / 2) * 2, []).append(w)
    out = []
    for y in sorted(bucket):
        ws = sorted(bucket[y], key=lambda w: w["x0"])
        left = " ".join(w["text"] for w in ws if w["x0"] < page.width / 2).strip()
        right = " ".join(w["text"] for w in ws if w["x0"] >= page.width / 2).strip()
        out.append((y, left, right))
    return out


def parse_pages(path: Path, pages: list[int]) -> list[dict]:
    rows = []
    with pdfplumber.open(path) as pdf:
        for pno in pages:
            ls = lines_of(pdf.pages[pno - 1])
            for side in (1, 2):  # 1=left, 2=right
                col = [(y, l if side == 1 else r) for y, l, r in ls]
                i = 0
                while i < len(col):
                    y, text = col[i]
                    # a card starts with a short non-money, non-caption name line
                    if (text and len(text) <= 32 and not MONEY.match(text)
                            and not CAPT.search(text) and not text[0].isdigit()
                            and text not in ("Founded:", "Headquarters:", "LAST FUNDING TYPE")
                            and "TOTAL FUNDING" not in text.upper()):
                        # next line in this column must be money
                        nxt = col[i + 1] if i + 1 < len(col) else (0, "")
                        if MONEY.match(nxt[1]):
                            amount = nxt[1].replace("$", "").replace(",", "")
                            # caption: scan next 8 lines in the column for the period
                            period, caption = None, None
                            for k in range(i + 2, min(i + 12, len(col))):
                                c = col[k][1]
                                m = CAPT.search(c)
                                if m:
                                    caption = m.group(0)
                                    ym = YEAR.search(c)
                                    if m.group(1).upper() == "TOTAL FUNDING":
                                        period = "total"
                                    elif ym:
                                        period = ym.group(1) or ym.group(2)
                                    break
                            # company metadata: Founded / Headquarters within the block
                            founded, hq, funding_year = None, None, None
                            for k in range(i, min(i + 30, len(col))):
                                c = col[k][1]
                                fm = re.match(r"Founded:\s*$", c)
                                if fm and k + 1 < len(col):
                                    yy = re.findall(r"20\d\d", col[k + 1][1])
                                    if yy:
                                        founded = int(yy[0])
                                hm = re.match(r"Headquarters:\s*$", c)
                                if hm and k + 1 < len(col):
                                    hqpart = col[k + 1][1]
                                    hq = re.sub(r"\s+(Seed|Pre Seed|Venture|Series.*|Private.*)$", "", hqpart).strip()
                            rows.append({"name": text, "amount_usd": int(amount), "period": period,
                                         "caption": caption, "founded": founded, "hq": hq,
                                         "page": pno, "column": side})
                            i += 2
                            continue
                    i += 1
    return rows


def main() -> None:
    jobs = {
        "cvvc2022": ("raw/reports/bitcoinke-io-wp-content-uploads-2023-04-CV-VC-African-Blockchain-Report-1-pdf-56534a63.pdf",
                     list(range(30, 39))),
        "cvvc2024": ("raw/reports/cib-absa-africa-wp-content-uploads-2024-07-CVVC-AfricaBlockchainReport-2024-FINA-89c1014a.pdf",
                     None),
        "cvvc2025": ("raw/reports/cib-absa-africa-wp-content-uploads-2025-10-Africa-Blockchain-Report-2024_Digital-01875a17.pdf",
                     None),
    }
    allrows = {}
    for tag, (rel, pages) in jobs.items():
        p = ROOT / rel
        if not p.exists():
            print("missing", rel)
            continue
        if pages is None:
            pages = []
            with pdfplumber.open(p) as pdf:
                for i, pg in enumerate(pdf.pages):
                    t = (pg.extract_text() or "")
                    if "TOTAL FUNDING" in t and "$" in t:
                        pages.append(i + 1)
        rows = parse_pages(p, pages)
        allrows[tag] = rows
        print(f"{tag}: {len(rows)} cards on pages {pages[:3]}...{pages[-2:]}")
        for r in rows[:8]:
            print("   ", r)
    (ROOT / "notes_tmp" / "cards2.json").write_text(
        json.dumps(allrows, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
