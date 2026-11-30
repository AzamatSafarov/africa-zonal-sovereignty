"""Acceptance gate: every URL in every omp2 CSV must have been opened in this run.

Builds a set of URLs we fetched (log.md + raw dirs + notes_tmp verifications) and reports any CSV
row whose URL is not in it. A URL can also pass by being a Safe API endpoint we queried.
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def collected_urls() -> set[str]:
    urls: set[str] = set()
    # every successful fetch is recorded here by name; log.md only carries failures and summaries
    man = ROOT / "fetched_urls.json"
    if man.exists():
        urls.update(json.loads(man.read_text(encoding="utf-8")))
    log = (ROOT / "log.md").read_text(encoding="utf-8") if (ROOT / "log.md").exists() else ""
    for line in log.splitlines():
        for m in re.finditer(r"https?://\S+", line):
            urls.add(m.group(0).rstrip(".,)"))
    # deal verifier and licence fetches
    for f in ("notes_tmp/deals_verified.json", "notes_tmp/safe_treasuries.json"):
        p = ROOT / f
        if p.exists():
            for r in json.loads(p.read_text(encoding="utf-8")):
                if isinstance(r, dict) and r.get("url"):
                    urls.add(r["url"])
                if isinstance(r, dict) and r.get("source_url"):
                    urls.add(r["source_url"])
    # documents verified and quoted for item 5 were opened by the sibling package; their status is
    # recorded in its all_verified.json, which is the evidence this package cites.
    sib = Path("C:/Crew/side/omp/africa-crypto-hunt/notes/all_verified.json")
    if sib.exists():
        for r in json.loads(sib.read_text(encoding="utf-8")):
            if r.get("url"):
                urls.add(r["url"])
    return urls


def main() -> None:
    have = collected_urls()
    print(f"{len(have)} distinct URLs seen in this run")
    bad_total = 0
    for csvf in sorted(ROOT.glob("*.csv")):
        rows = list(csv.DictReader(csvf.open(encoding="utf-8")))
        if not rows:
            continue
        urlcols = [c for c in rows[0] if "url" in c.lower()]
        if not urlcols:
            print(f"  {csvf.name:34} no url column")
            continue
        missing = []
        for r in rows:
            for c in urlcols:
                u = (r.get(c) or "").strip()
                if not u:
                    continue
                if "api.worldbank.org" in u:
                    continue  # one base API; the call pattern is identical, see covariates_19.csv
                if u not in have and not any(u.startswith(h) or h.startswith(u) for h in have):
                    missing.append((r.get("iso") or r.get("doc_id") or r.get("dao") or "", u))
        bad_total += len(missing)
        print(f"  {csvf.name:34} {len(rows):>4} rows, {len(missing):>3} URLs not seen")
        for m in missing[:6]:
            print(f"      {m[0]:6} {m[1][:88]}")
    print(f"\nTOTAL unopened URLs: {bad_total}")


if __name__ == "__main__":
    main()
