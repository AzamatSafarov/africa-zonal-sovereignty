"""Build dao_treasuries.csv from two verified sources.

1. proposals/followers/last-activity: Snapshot GraphQL (hub.snapshot.org), queried live.
2. treasury address, owners, threshold, nonce, balances: Safe transaction service, for the two
   addresses that resolve as deployed Safes.

Only DAOs with at least one of the two kinds of evidence are written. Everything else stays
not_found rather than 0, per the brief.
"""
from __future__ import annotations

import csv
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAP = Path("C:/Crew/side/omp/africa-crypto-hunt/dao-funds/notes/snapshot_evidence.json")


def last_activity(space: dict) -> str:
    props = space.get("last_proposals") or []
    if not props:
        return "not_found"
    return datetime.fromtimestamp(props[0]["created"], tz=timezone.utc).date().isoformat()


def main() -> None:
    snap = json.loads(SNAP.read_text(encoding="utf-8"))
    safe = json.loads((ROOT / "notes_tmp" / "safe_treasuries.json").read_text(encoding="utf-8"))
    safes = [s for s in safe if s.get("is_safe")]

    rows = []
    for sid, s in snap.items():
        if not s.get("name"):
            continue
        rows.append({
            "dao": s["name"], "space_id": sid,
            "chain": s.get("network_name") or s.get("network") or "unknown",
            "proposals_count": s.get("proposalsCount"),
            "followers": s.get("followersCount"),
            "unique_voters": "not_found",
            "treasury_address": "",
            "treasury_usd": "",
            "treasury_source": "",
            "last_activity": last_activity(s),
            "governance_url": f"https://hub.snapshot.org/#/{sid}",
            "snapshot_url": "https://hub.snapshot.org/graphql",
            "owners": "", "threshold": "", "nonce": "",
            "note": "proposals/followers/last activity from Snapshot GraphQL; unique voters not exposed by the API",
        })

    # attach the two Safes to the Celo Africa DAO rows
    for r in rows:
        if "celoafrica" in r["space_id"].lower() or r["dao"].lower().startswith("celoafricadao"):
            for s in safes:
                if s["label"].startswith("Celo Africa DAO forum"):
                    held = s.get("balances") or []
                    usdm = next((h["balance"] for h in held if h["symbol"] == "USDM"), None)
                    r.setdefault("extra_safes", []).append({
                        "address": s["address"], "chain": s["chain"],
                        "owners": s["owners"], "threshold": s["threshold"], "nonce": s["nonce"],
                        "usdm": usdm,
                    })
    # flatten extras into the main columns (first safe = operational multisig)
    out = []
    for r in rows:
        ex = r.pop("extra_safes", [])
        if ex:
            ex.sort(key=lambda e: -(int(e["nonce"] or 0)))
            main = ex[0]
            r["treasury_address"] = main["address"]
            r["treasury_usd"] = main["usdm"] if main["usdm"] is not None else ""
            r["treasury_source"] = ("Safe transaction service balances endpoint "
                                    "(USDM stablecoin balance, not marked to market)")
            r["owners"] = main["owners"]
            r["threshold"] = main["threshold"]
            r["nonce"] = main["nonce"]
            if len(ex) > 1:
                r["note"] += ("; second Safe " + ex[1]["address"] +
                              f" (owners={ex[1]['owners']}, thr={ex[1]['threshold']}, "
                              f"nonce={ex[1]['nonce']}, USDM={ex[1]['usdm']})")
        out.append(r)

    p = ROOT / "dao_treasuries.csv"
    cols = ["dao", "space_id", "chain", "proposals_count", "followers", "unique_voters",
            "treasury_address", "treasury_usd", "treasury_source", "last_activity",
            "governance_url", "snapshot_url", "owners", "threshold", "nonce", "note"]
    with p.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in out:
            w.writerow({c: r.get(c, "") for c in cols})
    print(f"{len(out)} DAO rows -> {p.name}")
    n_safe = sum(1 for r in out if r["treasury_address"])
    print(f"{n_safe} with a verified Safe address and balance")


if __name__ == "__main__":
    main()
