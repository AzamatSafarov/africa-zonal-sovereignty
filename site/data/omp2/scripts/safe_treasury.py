"""Pull DAO treasury facts from Safe so treasury_address / treasury_usd stop being empty.

For each DAO we know a Safe address for, record: owners (signer count), threshold, nonce
(number of executed transactions), and the balance of the native token plus the stablecoin the DAO
reports in. Balances are read from the Safe service 'balances' endpoint, which is the same data the
Safe UI shows.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
U = {"User-Agent": "Mozilla/5.0 omp2-research/1.0"}

# Safe addresses found in primary DAO documents (forum proposals), not guessed.
SAFES = {
    "Celo Africa DAO": ("celo", "0xeF88FB545C62226EF0E3304aE411dcCb865319Ee",
                        "https://forum.celo.org/t/celo-africa-h1-2024-regional-dao-final/7497"),
}
BASES = {"celo": "https://safe-transaction-celo.safe.global/api/v1"}


def get(url: str) -> dict | list | None:
    try:
        r = requests.get(url, headers=U, timeout=40)
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None


def main() -> None:
    out = []
    for name, (chain, addr, src) in SAFES.items():
        base = BASES[chain]
        info = get(f"{base}/safes/{addr}/")
        bals = get(f"{base}/safes/{addr}/balances/usd/?trusted=true")
        meta = info if isinstance(info, dict) else {}
        owners = meta.get("owners", [])
        rec = {
            "dao": name, "chain": chain, "treasury_address": addr, "source_url": src,
            "owners": len(owners), "threshold": meta.get("threshold"),
            "nonce": meta.get("nonce"),
            "balances": [],
        }
        if isinstance(bals, list):
            for b in bals[:12]:
                rec["balances"].append({
                    "token": (b.get("token") or {}).get("symbol"),
                    "balance": b.get("balance"),
                    "fiat_usd": b.get("fiatBalance"),
                })
        out.append(rec)
        print(json.dumps(rec, ensure_ascii=False, indent=1)[:1200])
    (ROOT / "notes_tmp" / "safe_treasuries.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
