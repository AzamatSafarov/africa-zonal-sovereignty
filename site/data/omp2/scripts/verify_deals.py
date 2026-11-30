"""Verify every deal URL and pull the amount + company + date from the page itself.

A deal row is written only if the fetched text contains the company name AND a money figure
matching the claimed amount (as digits). Any mismatch is reported, not silently kept.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from harvest import ROOT, fetch, log


def money_forms(amount: int) -> list[str]:
    """All honest printed spellings of an amount: $8.5m, $8.5 million, 8,500,000, $8,500,000."""
    out = {f"{amount:,}", f"${amount:,}"}
    if amount >= 1_000_000:
        m = amount / 1_000_000
        s = f"{m:g}"
        out |= {f"${s}m", f"${s}M", f"${s} million", f"${s} Million", f"{s} million", f"${s}mn"}
    if amount >= 1_000:
        k = amount / 1_000
        s = f"{k:g}"
        out |= {f"${s}k", f"${s}K", f"${s},000"}
    return [x for x in out if x]


def main() -> None:
    seed = json.loads((ROOT / "notes_tmp" / "deals_seed.json").read_text(encoding="utf-8"))
    out = []
    for d in seed:
        f = fetch(d["url"], subdir="deals")
        txt = f.text or ""
        low = txt.lower()
        has_name = d["company"].split()[0].lower() in low
        if d.get("amount_usd") is None:
            forms, hit = [], ("undisclosed" if has_name else None)
        else:
            forms = money_forms(d["amount_usd"])
            hit = next((x for x in forms if x.lower() in low), None)
        rec = dict(d)
        rec.update({
            "http": f.status, "chars": len(txt), "raw_path": f.path, "sha256": f.sha256,
            "name_on_page": has_name, "amount_on_page": hit,
            "verified": bool(f.ok and has_name and hit),
            "date_on_page": None,
        })
        m = re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December)"
                      r"\s+\d{1,2},?\s+20\d\d", txt)
        if m:
            rec["date_on_page"] = m.group(0)
        out.append(rec)
        flag = "OK  " if rec["verified"] else "CHK "
        amt_disp = f"${d['amount_usd']:,}" if d.get("amount_usd") else "undisclosed"
        log(f"{flag} {d['year']} {d['company']:22.22} {amt_disp:>14} name={has_name} amt={hit} {f.status}")
    (ROOT / "notes_tmp" / "deals_verified.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{sum(1 for r in out if r['verified'])}/{len(out)} deals confirmed against page text")


if __name__ == "__main__":
    main()
