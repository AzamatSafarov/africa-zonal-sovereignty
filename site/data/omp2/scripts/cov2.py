"""Fast covariates pull: one request per (country, indicator), no per-year loop."""
import csv, sys, time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
U = {"User-Agent": "Mozilla/5.0 omp2-research/1.0"}
ISO = {"ZA":"ZAF","SC":"SYC","MU":"MUS","NG":"NGA","KE":"KEN","GH":"GHA","RW":"RWA","ZM":"ZMB",
       "ZW":"ZWE","BW":"BWA","TZ":"TZA","UG":"UGA","MA":"MAR","TN":"TUN","EG":"EGY","SN":"SEN",
       "CM":"CMR","ET":"ETH","CF":"CAF","MZ":"MOZ"}
IND = {"FP.CPI.TOTL.ZG":("inflation_cpi_pct","%"),
       "PA.NUS.FCRF":("official_exchange_rate_lcu_usd","LCU/USD"),
       "BX.TRF.PWKR.DT.GD.ZS":("remittances_pct_gdp","% GDP"),
       "IT.NET.USER.ZS":("internet_users_pct","% pop"),
       "FX.OWN.TOTL.ZS":("account_ownership_pct","% age 15+"),
       "NY.GDP.PCAP.CD":("gdp_per_capita_usd","USD")}

rows=[]
for iso2,iso3 in ISO.items():
    for code,(var,unit) in IND.items():
        url=f"https://api.worldbank.org/v2/country/{iso3}/indicator/{code}?format=json&per_page=200&date=2013:2026"
        try:
            j=requests.get(url,headers=U,timeout=40).json()
            series={int(x["date"]):x["value"] for x in (j[1] or [])} if len(j)>1 and j[1] else {}
        except Exception:
            series={}
        for y in range(2013,2027):
            v=series.get(y)
            rows.append({"iso":iso2,"iso3":iso3,"year":y,"variable":var,
                         "value":"" if v is None else round(v,4),"unit":unit,
                         "source":f"World Bank WDI {code}",
                         "url":f"https://api.worldbank.org/v2/country/{iso3}/indicator/{code}?format=json&date={y}",
                         "status":"verified" if v is not None else "not_found"})
    print(iso2,"done",flush=True)
p=ROOT/"covariates_19.csv"
cols=["iso","iso3","year","variable","value","unit","source","url","status"]
with p.open("w",newline="",encoding="utf-8") as fh:
    w=csv.DictWriter(fh,fieldnames=cols); w.writeheader(); w.writerows(rows)
ok=sum(1 for r in rows if r["status"]=="verified")
print(f"{len(rows)} rows, {ok} values ({ok/len(rows):.0%})")
