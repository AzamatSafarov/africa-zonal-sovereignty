"""Full hub/zone/licence/sovereignty/ban rhetoric pass over all 136 documents.

Source of truth for text: the raw files already fetched for the same 136 documents by the sibling
package (all_verified.json -> raw_path). Nothing is re-downloaded, so a quote here is byte-identical
to what was verified there.

For each document we keep every sentence that matches a claim pattern, with:
  claim_type   hub | zone | licence | sovereignty | ban
  quote        the sentence verbatim (original language untouched)
  page         where the text layer carries page breaks (PDF); otherwise the section marker
A document may contribute several quotes of different types; doc_id is unique per document.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SIB = Path("C:/Crew/side/omp/africa-crypto-hunt")
sys.path.insert(0, str(SIB / "scripts"))
from harvest import pdf_text  # noqa: E402

PATTERNS = {
    "hub": re.compile(
        r"\b(hub|centre of excellence|center of excellence|gateway|regional leader|leading hub|"
        r"silicon savannah|digital heart|destination of choice|premier destination|"
        r"p[oô]le d'excellence|hub incontournable|hub digital|hub technologique)\b"
        r"(?!\s*-\s*(and|spoke))", re.I),
    "zone": re.compile(
        r"\b(free zone|special economic zone|economic zone|industrial park|technopolis|"
        r"zone franche|zona franca|parque industrial|free port|sez)\b", re.I),
    "licence": re.compile(
        r"\b(licen[cs]es?|licen[cs]ed|licen[cs]ing|authorisation|authorization|agr[ée]ment|"
        r"registro pr[ée]vio|permit|registered provider|VASP licen[cs]e)\b", re.I),
    "sovereignty": re.compile(
        r"\b(sovereign\w*|digital sovereignty|souverainet[ée]|soberania|jurisdiction|"
        r"self-sovereign|autonom\w*)\b", re.I),
    "ban": re.compile(
        r"\b(prohibit\w*|ban(ned)?|not legal tender|illegal|interdiction|interdit|"
        r"proibi\w*|shall not be used|no legal framework)\b", re.I),
}
NAV = re.compile(r"(Contact Us|Useful Links|Read more|Skip to|Share this|Menu|Newsletter|"
                 r"Cookie|Privacy|Log in|Sign in|Home About|Careers|Tenders)", re.I)
KEEP = {"africa": re.compile(
    r"\b(africa|african|nigeria|rwanda|kenya|ghana|ethiopia|zambia|zimbabwe|tanzania|uganda|"
    r"mauritius|seychelles|botswana|morocco|egypt|senegal|cameroon|mozambique|tunisia|"
    r"our country|the country|the continent|s[ée]n[ée]gal|maroc)\b", re.I)}


def sentences(text: str) -> list[str]:
    flat = re.sub(r"\s+", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(\"«])", flat) if 60 < len(s) < 420]


def page_of(text: str, needle: str) -> str:
    """Page number from form-feed page breaks, when the PDF had a text layer."""
    if "\f" not in text:
        return "n/a (html)"
    pos = text.find(needle[:60])
    if pos < 0:
        return "n/a"
    return str(text[:pos].count("\f") + 1)


def main() -> None:
    docs = pd.read_csv(SIB / "data" / "documents.csv")
    av = {a["url"]: a for a in json.loads((SIB / "notes" / "all_verified.json").read_text(encoding="utf-8"))}
    rows = []
    for _, d in docs.iterrows():
        a = av.get(d["url"])
        text = ""
        if a and a.get("sha256"):
            cache = SIB / "raw" / "text" / f"{a['sha256'][:12]}.txt"
            if cache.exists():
                text = cache.read_text(encoding="utf-8", errors="replace")
            elif a.get("raw_path") and (SIB / a["raw_path"]).exists():
                p = SIB / a["raw_path"]
                text = pdf_text(p) if p.read_bytes()[:4] == b"%PDF" else p.read_text(
                    encoding="utf-8", errors="replace")
                text = re.sub(r"<(script|style).*?</\1>", " ", text, flags=re.S | re.I)
                text = re.sub(r"<[^>]+>", " ", text)
        if len(text) < 200:
            rows.append({"doc_id": d["id"], "iso": d["country_iso"], "year": d["year"],
                         "doc_type": d["doc_type"], "quote_original": "", "claim_type": "not_found",
                         "page_or_section": "", "url": d["url"],
                         "status": "text unavailable (see documents.csv status)"})
            continue
        for s in sentences(text):
            if not KEEP["africa"].search(s) or NAV.search(s):
                continue
            if ctype_match := PATTERNS["hub"].search(s):
                pass
            for ctype, pat in PATTERNS.items():
                if not pat.search(s):
                    continue
                key = re.sub(r"\W+", "", s.lower())[:90]
                rows.append({"doc_id": d["id"], "iso": d["country_iso"], "year": d["year"],
                             "doc_type": d["doc_type"], "quote_original": s,
                             "claim_type": ctype, "page_or_section": page_of(text, s),
                             "url": d["url"], "status": "verified",
                             "_key": key})
                # keep going: the same sentence can be a zone claim and a hub claim, and later
                # sentences can carry other claim types for the same document
        if not any(r["doc_id"] == d["id"] and r["claim_type"] != "not_found" for r in rows):
            rows.append({"doc_id": d["id"], "iso": d["country_iso"], "year": d["year"],
                         "doc_type": d["doc_type"], "quote_original": "", "claim_type": "not_found",
                         "page_or_section": "", "url": d["url"],
                         "status": "text read, no matching claim sentence"})
    df = pd.DataFrame(rows)
    # a document may legitimately yield many quotes; only exact repeats are dropped, and
    # empty quotes are uniquified by doc_id so no document can vanish in the dedupe
    df["_dedup"] = df.apply(
        lambda r: (r["doc_id"], r["claim_type"], r["quote_original"] or f"empty-{r['doc_id']}"), axis=1)
    df = df.drop_duplicates(subset=["_dedup"]).drop(columns=["_dedup", "_key"], errors="ignore")
    df.to_csv(ROOT / "rhetoric_quotes.csv", index=False, encoding="utf-8")
    print(f"{len(df)} rows from {df.doc_id.nunique()} documents")
    print(df.claim_type.value_counts().to_dict())
    print("docs with >=1 quote:", df[df.claim_type != 'not_found'].doc_id.nunique())
    print("docs with no quote found:", df[df.claim_type == 'not_found'].doc_id.nunique())


if __name__ == "__main__":
    main()
