"""Check every 0x address harvested from DAO documents against the Safe transaction service.

A Safe is only recorded as a DAO treasury if the service recognises it (200) — that means it is a
deployed Safe with owners and a threshold, not an EOA or a random hex string. Chain is probed in
order; Celo first because the corpus is Celo-heavy.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
U = {"User-Agent": "Mozilla/5.0 omp2-research/1.0"}
CHAINS = {
    "celo": "https://safe-transaction-celo.safe.global/api/v1",
    "ethereum": "https://safe-transaction-mainnet.safe.global/api/v1",
    "optimism": "https://safe-transaction-optimism.safe.global/api/v1",
    "arbitrum": "https://safe-transaction-arbitrum.safe.global/api/v1",
    "base": "https://safe-transaction-base.safe.global/api/v1",
}
SRC_LABEL = {
    "forum-celo-org": "Celo Africa DAO forum thread",
    "forum-arbitrum-foundation-t-defi-africa": "DeFi Africa / Arbitrum HackerBoost report",
    "forum-scroll-io-t-proposal-kenya-scroll": "Kenya Scroll local-node proposal",
    "hackmd-io-AfrofutureDAO": "AfrofutureDAO intro",
    "paragraph-com-afrofuturedao": "AfrofutureDAO announcement",
    "paragraph-com-nda-highlights": "Nouns DAO Africa community call",
    "www-karmahq-xyz-project-celo-africa-dao": "Celo Africa DAO karmahq project page",
    "www-mento-org": "Mento",
    "www-theblock-co-news-defi-2022-08-10-bitdao": "AfricaDAO / BitDAO announcement",
    "gov-optimism-io": "Optimism governance",
}


def label(srcs: list[str]) -> str:
    for k, v in SRC_LABEL.items():
        if any(s.startswith(k) for s in srcs):
            return v
    return srcs[0][:60] if srcs else "unknown"


def main() -> None:
    addrs = json.loads((ROOT / "notes_tmp" / "addresses.json").read_text(encoding="utf-8"))
    out = []
    for addr, srcs in addrs.items():
        rec = {"address": addr, "sources": srcs[:2], "label": label(srcs)}
        found = False
        for chain, base in CHAINS.items():
            try:
                r = requests.get(f"{base}/safes/{addr}/", headers=U, timeout=25)
            except Exception:
                continue
            if r.status_code == 200:
                meta = r.json()
                rec.update({"chain": chain, "owners": len(meta.get("owners", [])),
                            "threshold": meta.get("threshold"), "nonce": meta.get("nonce")})
                found = True
                break
        rec["is_safe"] = found
        if found:
            base = CHAINS[rec["chain"]]
            try:
                b = requests.get(f"{base}/safes/{addr}/balances/", headers=U, timeout=30).json()
                held = []
                for x in b if isinstance(b, list) else []:
                    tok = x.get("token") or {}
                    dec = tok.get("decimals") or 18
                    try:
                        human = int(x["balance"]) / 10 ** dec
                    except Exception:
                        human = 0
                    if human > 0:
                        held.append({"symbol": tok.get("symbol") or "native", "balance": round(human, 6)})
                rec["balances"] = held
            except Exception:
                rec["balances"] = []
        out.append(rec)
        tag = "SAFE " if found else "  -  "
        extra = (f"{rec.get('chain')} owners={rec.get('owners')} thr={rec.get('threshold')} "
                 f"nonce={rec.get('nonce')} held={rec.get('balances')}") if found else ""
        print(f"{tag}{addr} {rec['label'][:40]:40} {extra}")

    (ROOT / "notes_tmp" / "safe_treasuries.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    n = sum(1 for r in out if r["is_safe"])
    print(f"\n{n} of {len(out)} addresses are deployed Safes")


if __name__ == "__main__":
    main()
