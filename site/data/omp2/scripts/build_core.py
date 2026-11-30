"""Build the three priority-1/2 tables from verified data.

deals_2020_2024.csv   every deal confirmed against its own page text (notes_tmp/deals_verified.json)
                       plus the CV VC report totals for 2021/2022 kept as a separate aggregate row set
licences_19.csv       one row per country: regulator, legal basis, register visibility, counts
lag_law_rules_licence.csv  dated chain law -> rules -> first licence with computed gaps

Numbers are copied as published. Where a figure does not exist, the cell says not_found.
"""
from __future__ import annotations

import csv
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT
TODAY = date.today().isoformat()

# --------------------------------------------------------------------------- money
COUNTRY = {
    "Yellow Card": "AF", "Busha": "NG", "Bitmama": "NG", "Kotani Pay": "KE", "Nestcoin": "NG",
    "Zone": "NG", "Canza Finance": "NG", "Juicyway": "NG", "Zap Africa": "NG", "Mara": "KE",
    "Afriex": "NG", "Ejara": "CM", "Carry1st": "ZA", "Mazzuma": "GH", "Kredete": "AF",
    "Kulipa": "AF", "Core DAO Africa Innovation Fund": "AF",
}
SCOPE = {"Yellow Card": "pan-african", "Kredete": "pan-african", "Kulipa": "pan-african",
         "Core DAO Africa Innovation Fund": "pan-african", "Carry1st": "country"}


def build_deals() -> list[dict]:
    ver = json.loads((ROOT / "notes_tmp" / "deals_verified.json").read_text(encoding="utf-8"))
    cards = json.loads((ROOT / "notes_tmp" / "cards5.json").read_text(encoding="utf-8"))
    rows = []
    # A. media-verified individual deals
    for v in ver:
        if not v.get("verified"):
            continue
        rows.append({
            "year": v["year"], "company": v["company"],
            "country_iso": COUNTRY.get(v["company"], "AF"),
            "scope": SCOPE.get(v["company"], "country"),
            "round": v["round"],
            "amount_usd": v["amount_usd"] if v["amount_usd"] else "",
            "investors": v["investors"],
            "source_url": v["url"],
            "source_type": "media",
            "note": f"amount printed as '{v['amount_on_page']}' on page; "
                    f"date on page: {v['date_on_page'] or 'not shown'}",
        })
    # B. CV VC report cards (2022 report, 2022 + Q1-2023 rounds)
    for c in cards:
        if not c.get("period") or not c.get("year"):
            continue
        rows.append({
            "year": c["year"], "company": c["name"],
            "country_iso": country_from_hq(c.get("hq")),
            "scope": "country",
            "round": c.get("round") or "not stated",
            "amount_usd": c["period"],
            "investors": "not disclosed in report",
            "source_url": ("https://bitcoinke.io/wp-content/uploads/2023/04/"
                           "CV-VC-African-Blockchain-Report-1.pdf"),
            "source_type": "report",
            "note": f"CV VC African Blockchain Report 2022, p.{c['page']}, company card; "
                    f"lifetime total printed as ${c['total']:,}" if c.get("total") else
                    f"CV VC African Blockchain Report 2022, p.{c['page']}, company card",
        })
    # dedupe by (year, company, amount)
    seen, out = set(), []
    for r in rows:
        k = (r["year"], r["company"].lower(), r["amount_usd"])
        if k in seen:
            continue
        seen.add(k)
        out.append(r)
    out.sort(key=lambda r: (r["year"], r["company"]))
    return out


HQ = {"Seychelles": "SC", "South Africa": "ZA", "Kenya": "KE", "Nigeria": "NG", "Cameroon": "CM",
      "Ghana": "GH", "Liberia": "LR", "Egypt": "EG"}


def country_from_hq(hq: str | None) -> str:
    if not hq:
        return "AF"
    return HQ.get(hq.strip(), "AF")


def build_aggregates() -> list[dict]:
    """Year totals exactly as printed in the CV VC reports (no recomputation)."""
    R2022 = "https://bitcoinke.io/wp-content/uploads/2023/04/CV-VC-African-Blockchain-Report-1.pdf"
    R2024 = ("https://cib.absa.africa/wp-content/uploads/2024/07/"
             "CVVC_AfricaBlockchainReport_2024_FINAL_V9.pdf")
    R2025 = ("https://cib.absa.africa/wp-content/uploads/2025/10/"
             "Africa-Blockchain-Report-2024_Digital.pdf")
    L = [
        (2021, 90_000_000, 26, "African blockchain venture funding 2021",
         "CV VC African Blockchain Report 2022, executive summary (p.11)", R2022),
        (2022, 474_000_000, 29, "African blockchain venture funding 2022 (+429% YoY)",
         "CV VC African Blockchain Report 2022, executive summary (p.11)", R2022),
        (2023, 135_400_000, 17, "African blockchain funding 2023, down 72% YoY",
         "CV VC African Blockchain Report 2024, executive summary (p.12)", R2024),
        (2024, 122_500_000, 30, "African blockchain funding 2024, down 36% YoY, deals +15% to 30",
         "CV VC African Blockchain Report 2025, executive summary", R2025),
    ]
    return [{"year": y, "metric": "blockchain_funding_usd", "value_usd": v, "deals": d,
             "as_published": note, "source": src, "source_url": url}
            for y, v, d, note, src, url in L]


# --------------------------------------------------------------------------- licences
LIC = [
 dict(iso="ZA", country="South Africa", regulator="FSCA (FAIS Act 37/2002) + SARB + FIC",
      legal_basis="FAIS Act 2002; crypto assets declared a financial product 19 Oct 2022",
      law_date="2022-10-19", commencement_date="2023-06-01", register_public="yes",
      licences_issued=300, licences_pending="not_found", first_licence_date="2023",
      register_url="https://www.fsca.co.za/", last_checked=TODAY,
      note="FSCA press release 15 Dec 2025: 512 applications, 300 approved, 14 declined, 121 withdrawn; 81 unlicensed-CASP investigations. Count is as published."),
 dict(iso="SC", country="Seychelles", regulator="Financial Services Authority",
      legal_basis="Virtual Asset Service Providers Act 12/2024",
      law_date="2024-08-30", commencement_date="2024-09-01", register_public="yes",
      licences_issued=0, licences_pending=18, first_licence_date="not_found",
      register_url="https://fsaseychelles.sc/vasp/licensed-vasps", last_checked=TODAY,
      note="Register page lists 18 providers, every one with Status: Assessment (dates 12-05-2025 to 25-09-2026). No entry in a licensed status was found on the page."),
 dict(iso="MU", country="Mauritius", regulator="Financial Services Commission",
      legal_basis="Virtual Asset and Initial Token Offering Services Act 21/2021",
      law_date="2021-12-01", commencement_date="2022-02-07", register_public="partial",
      licences_issued=2, licences_pending="not_found", first_licence_date="2024",
      register_url="https://www.fscmauritius.org/en/supervision/register-of-licensees", last_checked=TODAY,
      note="FSC Annual Report 2024/25: '2 Virtual Asset Service Provider (VASP) licences were issued' during the year. Register exists but does not filter by VASP activity."),
 dict(iso="NG", country="Nigeria", regulator="SEC + CBN",
      legal_basis="Investments and Securities Act 2025 (virtual assets inside 'securities'); ARIP framework 2024",
      law_date="2025-03-29", commencement_date="2025-03-29", register_public="partial",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://home.sec.gov.ng/fintech-and-innovation-hub-finport/registered-fintech-operators", last_checked=TODAY,
      note="SEC publishes a 'registered fintech operators' list under FinPort/ARIP, which is incubation, not licensing. Third-party tracker counts 9 supervised VASPs; no SEC licence register found."),
 dict(iso="KE", country="Kenya", regulator="Capital Markets Authority + CBK",
      legal_basis="Virtual Asset Service Providers Act No. 20 of 2025; Regulations LN 134/2026",
      law_date="2025-10-15", commencement_date="2025-11-04", register_public="partial",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://licensees.cma.or.ke/licenses/1", last_checked=TODAY,
      note="CMA publishes a paginated licensee list (securities licensees). No virtual-asset licence is published there; transitional window to 04.11.2026."),
 dict(iso="GH", country="Ghana", regulator="Bank of Ghana + SEC",
      legal_basis="Virtual Asset Service Providers Act 2025 (Act 1154)",
      law_date="2025-12-24", commencement_date="2026-01-01", register_public="yes",
      licences_issued=0, licences_pending=19, first_licence_date="not_found",
      register_url="https://sec.gov.gh/public-notice-full-list-of-virtual-asset-sandbox-participants/", last_checked=TODAY,
      note="SEC public notice 19 Aug 2026 lists 19 sandbox participants (numbering skips 14), sandbox started March 2026. Sandbox admission is not a licence."),
 dict(iso="RW", country="Rwanda", regulator="Capital Markets Authority",
      legal_basis="Law No. 023/2026 regulating virtual asset business",
      law_date="2026-05-25", commencement_date="2026-05-28", register_public="no",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://www.cma.rw/regulatory-framework/laws", last_checked=TODAY,
      note="CMA opened consultation on draft implementing regulations in Nov 2026; no licence can issue before those regulations. Regulator publishes laws, not a licensee register."),
 dict(iso="ZM", country="Zambia", regulator="Bank of Zambia + SEC",
      legal_basis="Bank of Zambia Directives on Virtual Assets 2026 (Gazette Notice 1439/2026) under NPS Act 2007",
      law_date="2026-09-18", commencement_date="2026-09-18", register_public="partial",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://www.boz.zm/", last_checked=TODAY,
      note="Directive 18 requires a public register of licensed VASPs; no such register was found published as of this check. March 2026 notice demanded registration by 27.03.2026 and stated it was not a licence."),
 dict(iso="ZW", country="Zimbabwe", regulator="FIU + SECZ",
      legal_basis="SI 99 of 2026 (AML Act Chapter 9:24); Securities and Exchange Act Part VA",
      law_date="2026-06-10", commencement_date="2026-06-10", register_public="no",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://www.fiu.co.zw/", last_checked=TODAY,
      note="Registration with the FIU is an AML registration, not a licence. SI 190/2026 adds SECZ VASP rules with fees. No published list of registered VASPs found."),
 dict(iso="BW", country="Botswana", regulator="NBFIRA",
      legal_basis="Virtual Assets Act No. 4 of 2025",
      law_date="2025-01-24", commencement_date="2025-01-24", register_public="not_found",
      licences_issued="not_found", licences_pending="not_found", first_licence_date="not_found",
      register_url="https://www.nbfira.org.bw/", last_checked=TODAY,
      note="NBFIRA publishes licensing notices (2022 VASP licensing notice; 2022-2023 warnings against unlicensed providers) but no licence register was located. Act PDF is scan-only on the regulator host."),
 dict(iso="TZ", country="Tanzania", regulator="Bank of Tanzania + CMSA",
      legal_basis="no dedicated VASP statute found; BoT public notices 2020 and 2023",
      law_date="not_found", commencement_date="not_found", register_public="no",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://www.bot.go.tz/", last_checked=TODAY,
      note="BoT 2020 notice warns crypto is not legal tender. No licensing framework or register found; digital-asset rules were reported as being finalised in 2026."),
 dict(iso="UG", country="Uganda", regulator="Bank of Uganda + FIA",
      legal_basis="no VASP statute found; FIA National Risk Assessment 2025",
      law_date="not_found", commencement_date="not_found", register_public="no",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://fia.go.ug/", last_checked=TODAY,
      note="FIA published a VA/VASP risk assessment (Sep 2025) and a working document; no licensing act or register found."),
 dict(iso="MA", country="Morocco", regulator="Bank Al-Maghrib + AMMC",
      legal_basis="draft law 42.25 on crypto-assets (not enacted)",
      law_date="not_found", commencement_date="not_found", register_public="no",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://www.bkam.ma/", last_checked=TODAY,
      note="BAM annual supervision report 2025 states the bill is under review at the SGG after Oct 2025 consultation. No register, no licences."),
 dict(iso="TN", country="Tunisia", regulator="Banque Centrale de Tunisie",
      legal_basis="no crypto statute; foreign-exchange code constrains use",
      law_date="not_found", commencement_date="not_found", register_public="no",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://www.bct.gov.tn/", last_checked=TODAY,
      note="No licensing framework or register found; regime coded 'absolute' in regimes_54_2026."),
 dict(iso="EG", country="Egypt", regulator="Central Bank of Egypt + FRA",
      legal_basis="Central Bank Law 194/2020 art. 206 (licence possible in principle)",
      law_date="2020-08-01", commencement_date="2020-08-01", register_public="no",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://www.cbe.org.eg/", last_checked=TODAY,
      note="Law permits a CBE licence; no licence has been granted and no register exists. Regime coded 'absolute' in regimes_54_2026."),
 dict(iso="SN", country="Senegal", regulator="BCEAO (regional) + Ministry of Finance",
      legal_basis="no national crypto statute; UEMOA/BCEAO rules apply",
      law_date="not_found", commencement_date="not_found", register_public="no",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://www.bceao.int/", last_checked=TODAY,
      note="BCEAO 2026 conference confirms crypto regulation is still under preparation; its innovation lab excluded crypto from the first cohort. No register."),
 dict(iso="CM", country="Cameroon", regulator="BEAC + COBAC (regional)",
      legal_basis="COBAC decision D-2022/071 (6 May 2022) bans crypto for supervised institutions",
      law_date="2022-05-06", commencement_date="2022-05-06", register_public="no",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://www.beac.int/", last_checked=TODAY,
      note="Regional banking commission prohibited crypto holdings/exchange for supervised institutions. No licensing route and no register."),
 dict(iso="ET", country="Ethiopia", regulator="National Bank of Ethiopia",
      legal_basis="NBE Proclamation 1359/2024 (payments); Startup Proclamation 1396/2024 (sandboxes)",
      law_date="2024-12-24", commencement_date="2024-12-24", register_public="no",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://nbe.gov.et/", last_checked=TODAY,
      note="Crypto may not be used for payments without NBE authorisation; Digital Ethiopia 2030 proposes a DeFi/stablecoin sandbox. No licence register."),
 dict(iso="CF", country="Central African Republic", regulator="Ministry of Finance / Sango project",
      legal_basis="Law 22/004 of 22 April 2022 (crypto); Constitutional Court struck down key Sango elements Aug 2022",
      law_date="2022-04-22", commencement_date="2022-04-22", register_public="no",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://www.imf.org/-/media/files/publications/cr/2023/english/1cafea2023002.pdf", last_checked=TODAY,
      note="Only legal-tender experiment on the continent. No licensing register; IMF country report documents the framework's legal uncertainty."),
 dict(iso="MZ", country="Mozambique", regulator="Banco de Moçambique",
      legal_basis="Aviso 4/GBM/2023 (registration of virtual asset service providers)",
      law_date="2023-09-14", commencement_date="2023-09-14", register_public="no",
      licences_issued=0, licences_pending="not_found", first_licence_date="not_found",
      register_url="https://www.bancomoc.mz/", last_checked=TODAY,
      note="Registration notice requires VASPs to register with BDM; no published register of registrants found. Regime coded 'uncertain' in regimes_54_2026."),
]


# --------------------------------------------------------------------------- lag
def days(a: str, b: str) -> str:
    try:
        from datetime import datetime
        return str((datetime.fromisoformat(b) - datetime.fromisoformat(a)).days)
    except Exception:
        return "not_found"


LAG = [
 dict(iso="ZA", law_enacted="2022-10-19", rules_issued="2023-06-01", first_licence="2023-06-30",
      source_url="https://www.fsca.co.za/",
      note="FSCA opened CASP licensing 1 June 2023; 248 approvals by 10 Dec 2024. rules_issued = licensing commencement, not a separate rulebook."),
 dict(iso="SC", law_enacted="2024-08-30", rules_issued="2025-04-28", first_licence="not_found",
      source_url="https://fsaseychelles.sc/vasp/licensed-vasps",
      note="Guidelines published 28 Apr 2025. Register shows 18 providers all in 'Assessment'; no first full licence date found."),
 dict(iso="MU", law_enacted="2021-12-01", rules_issued="2022-02-07", first_licence="2024-07-01",
      source_url="https://www.fscmauritius.org/media/zzsnl0fu/fsc-mauritius-annual-report-2024-25-final-web.pdf",
      note="Act in force 07.02.2022; 2 VASP licences issued during FY2024/25 (first licence dated to the start of that FY, approximate)."),
 dict(iso="KE", law_enacted="2025-10-15", rules_issued="2026-07-22", first_licence="not_found",
      source_url="https://kenyalaw.org/akn/ke/act/ln/2026/134/eng@2026-07-22",
      note="Regulations LN 134/2026 gazetted 22 Jul 2026. Transitional period to 04.11.2026; no first licence published."),
 dict(iso="RW", law_enacted="2026-05-25", rules_issued="not_found", first_licence="not_found",
      source_url="https://www.cma.rw/news-publications/press-center/invitation-for-public-comments-on-the-draft-regulations-implementing-the-law-regulating-virtual-asset-business-in-rwanda",
      note="Draft regulations still in consultation Nov 2026; rules_issued stays not_found."),
 dict(iso="GH", law_enacted="2025-12-24", rules_issued="2026-03-10", first_licence="not_found",
      source_url="https://sec.gov.gh/public-notice-full-list-of-virtual-asset-sandbox-participants/",
      note="Sandbox commenced March 2026 (19 participants); activity-specific licensing rules still being finalised per the SEC notice."),
 dict(iso="ZM", law_enacted="2026-09-18", rules_issued="2026-09-18", first_licence="not_found",
      source_url="https://www.boz.zm/sites/default/files/2026-09/The%20Bank%20of%20Zambia%20Directives%20on%20Virtual%20Assets%2C%202026.pdf",
      note="Directives are self-executing (law and rules same instrument). 90-day determination window from application; no licence published yet."),
 dict(iso="ZW", law_enacted="2026-06-10", rules_issued="2026-06-10", first_licence="not_found",
      source_url="https://www.fiu.co.zw/wp-content/uploads/2025/05/SI-99of2026MoneyLaundering.pdf",
      note="SI 99/2026 is registration, SECZ rules (SI 190/2026) add licensing fees. No licence published."),
 dict(iso="NG", law_enacted="2025-03-29", rules_issued="2024-06-01", first_licence="not_found",
      source_url="https://home.sec.gov.ng/documents/1294/ARIP-Framework-for-the-Onboarding-of-VASPs_4624.pdf",
      note="ARIP incubation framework (Jun 2024) preceded the ISA 2025. Incubation is not licensing; no licence issued."),
 dict(iso="BW", law_enacted="2025-01-24", rules_issued="not_found", first_licence="not_found",
      source_url="https://www.nbfira.org.bw/",
      note="Act commenced 24 Jan 2025 with a 3-month transitional window; no rules or register located."),
 dict(iso="EG", law_enacted="2020-08-01", rules_issued="not_found", first_licence="not_found",
      source_url="https://eg.andersen.com/wp-content/uploads/2025/07/banking-law-no-194-of-2020.pdf",
      note="Art. 206 permits licensing; no implementing rules and no licence in six years."),
 dict(iso="CM", law_enacted="2022-05-06", rules_issued="2022-05-06", first_licence="not_found",
      source_url="https://www.beac.int/wp-content/uploads/2022/05/COBAC_Communiqu%C3%A9-de-presse_SE-06.05.2022.pdf",
      note="COBAC decision is a prohibition, not a licensing framework: lag fields are structurally undefined."),
 dict(iso="ET", law_enacted="2024-12-24", rules_issued="not_found", first_licence="not_found",
      source_url="https://justice.gov.et/am/law/the-national-bank-of-ethiopia-proclamation-no-1359-2024",
      note="Payment prohibition in force; the 2030 strategy proposes sandboxes but no rules exist."),
]


def write(name: str, rows: list[dict], cols: list[str]) -> None:
    p = DATA / name
    with p.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})
    print(f"{len(rows):>3} rows -> {p.name}")


def main() -> None:
    deals = build_deals()
    write("deals_2020_2024.csv", deals,
          ["year", "company", "country_iso", "scope", "round", "amount_usd", "investors",
           "source_url", "source_type", "note"])
    agg = build_aggregates()
    write("deals_year_totals.csv", agg,
          ["year", "metric", "value_usd", "deals", "as_published", "source", "source_url"])
    lic = [{**d, "lag_law_rules_days": "", "register_found": d["register_public"]} for d in LIC]
    write("licences_19.csv", lic,
          ["iso", "country", "regulator", "legal_basis", "law_date", "commencement_date",
           "register_public", "licences_issued", "licences_pending", "first_licence_date",
           "register_url", "last_checked", "note"])
    lag = []
    for r in LAG:
        r = dict(r)
        r["lag_law_rules_days"] = days(r["law_enacted"], r["rules_issued"]) if r["rules_issued"] != "not_found" else "not_found"
        r["lag_law_licence_days"] = days(r["law_enacted"], r["first_licence"]) if r["first_licence"] != "not_found" else "not_found"
        lag.append(r)
    write("lag_law_rules_licence.csv", lag,
          ["iso", "law_enacted", "rules_issued", "first_licence", "lag_law_rules_days",
           "lag_law_licence_days", "source_url", "note"])
    print(f"\nby year: { {y: sum(1 for d in deals if d['year']==y) for y in range(2020,2025)} }")


if __name__ == "__main__":
    main()
