"""Covariates for the 19-country panel, 2013-2026, from open APIs only.

Sources and their exact indicator codes are recorded per row, so the model can cite them:
  FP.CPI.TOTL.ZG          inflation, consumer prices (annual %)
  PA.NUS.FCRF             official exchange rate (LCU per USD, period average)
  BX.TRF.PWKR.DT.GD.ZS    personal remittances received (% of GDP)
  IT.NET.USER.ZS          individuals using the Internet (% of population)
  FX.OWN.TOTL.ZS          account ownership (% age 15+)  [Findex, triennial - sparse on purpose]
  NY.GDP.PCAP.CD          GDP per capita (current USD)
Missing values stay empty and are reported as not_found in the note column of the summary.
"""
from __future__ import annotations

import csv
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
U = {"User-Agent": "Mozilla/5.0 omp2-research/1.0"}

ISO = {
    "ZA": "ZAF", "SC": "SYC", "MU": "MUS", "NG": "NGA", "KE": "KEN", "GH": "GHA", "RW": "RWA",
    "ZM": "ZMB", "ZW": "ZWE", "BW": "BWA", "TZ": "TZA", "UG": "UGA", "MA": "MAR", "TN": "TUN",
    "EG": "EGY", "SN": "SEN", "CM": "CMR", "ET": "ETH", "CF": "CAF", "MZ": "MOZ",
}
INDICATORS = {
    "FP.CPI.TOTL.ZG": ("inflation_cpi_pct", "%"),
    "PA.NUS.FCRF": ("official_exchange_rate_lcu_usd", "LCU/USD"),
    "BX.TRF.PWKR.DT.GD.ZS": ("remittances_pct_gdp", "% GDP"),
    "IT.NET.USER.ZS": ("internet_users_pct", "% pop"),
    "FX.OWN.TOTL.ZS": ("account_ownership_pct", "% age 15+"),
    "NY.GDP.PCAP.CD": ("gdp_per_capita_usd", "USD"),
}


def pull(iso3: str, code: str) -> dict[int, float | None]:
    url = (f"https://api.worldbank.org/v2/country/{iso3}/indicator/{code}"
           f"?format=json&per_page=100&date=2013:2026")
    try:
        r = requests.get(url, headers=U, timeout=40)
        if r.status_code != 200:
            return {}
        j = r.json()
        if len(j) < 2 or not j[1]:
            return {}
        return {int(x["date"]): x["value"] for x in j[1]}
    except Exception:
        return {}


def main() -> None:
    rows = []
    for iso2, iso3 in ISO.items():
        for code, (var, unit) in INDICATORS.items():
            series = pull(iso3, code)
            for year in range(2013, 2027):
                v = series.get(year)
                rows.append({
                    "iso": iso2, "iso3": iso3, "year": year, "variable": var,
                    "value": "" if v is None else round(v, 4),
                    "unit": unit, "source": f"World Bank WDI {code}",
                    "url": (f"https://api.worldbank.org/v2/country/{iso3}/indicator/{code}"
                            f"?format=json&date={year}&per_page=5"),
                    "status": "verified" if v is not None else "not_found",
                })
            time.sleep(0.25)
        print(f"{iso2} done", flush=True)
    p = ROOT / "covariates_19.csv"
    cols = ["iso", "iso3", "year", "variable", "value", "unit", "source", "url", "status"]
    with p.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows([{c: r.get(c, "") for c in cols} for r in rows])
    ok = sum(1 for r in rows if r["status"] == "verified")
    print(f"{len(rows)} rows, {ok} with a value ({ok/len(rows):.0%}) -> {p.name}")


if __name__ == "__main__":
    main()
