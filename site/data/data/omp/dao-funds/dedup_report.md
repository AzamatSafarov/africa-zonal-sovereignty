# Dedup report

New rows examined: **81**. Existing rows compared: **126** (72 in the 72-registry, 54 in layer 1).

- Name collisions: **2**
- URL collisions: **1**
- Clean (new): **78**

## Kept deliberately (already in an existing registry, re-listed with new evidence)

- `D001` **Celo Africa DAO** ↔ `D01` Celo Africa DAO (72-registry)
- `D012` **Africa DAO (NEAR)** ↔ `D02` NEAR African DAO (72-registry)

## URL collisions

- `N010` **Africa DAO (NEAR) network of sub-DAOs** ↔ `D02` NEAR African DAO (72-registry)

## Why the three colliding rows stay

`D001` (Celo Africa DAO), `D012` (Africa DAO on NEAR) and `N010` (that DAO's sub-DAO network) collide on purpose.
The registry has one row each for Celo Africa DAO and NEAR African DAO, with a karmahq/forum link and no numbers.
These rows add what is missing: Snapshot proposal and follower counts, dated forum reports, season budgets,
the 2025 restructuring of Celo's DAO into a Regional Council, and the 2025 shutdown of NEAR's Africa DAO.
`N010` is a separate object — the network of ~10 country and vertical sub-DAOs, not the parent DAO — and is kept
because nothing in the old registry enumerates it.

Everything else (63 rows) is a new entity by both keys.

## Method

- Name key: lowercase, NFKD-normalised, noise words removed (`dao|fund|venture|capital|africa|the|of|network|...`), punctuation stripped.
- URL key: host without `www.` + path, lowercased, trailing slash removed.
- A row is 'clean' only if it fails both keys.