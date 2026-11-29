# Research Design — Africa Crypto-Hub / Zonal Sovereignty

**Status:** demo-corpus, pre-presentation (30 Nov 2026)
**Panel:** 19 countries × 2013–2026 = 173 country-years; ordinal regime (prohibitive / restrictive / drafting / sandbox / licensing / open); confidence flag (64 sourced / 109 reported); 5 external hubs; 10 dated edges.
**Gap being addressed:** deployed atlas has only Layer 1 (legal regime). Layers 2 (operations/flows) and 3 (registration domicile) are argued in text but absent from data. This document makes the research falsifiable and inventories the public data that can fill the two missing layers.

Verification key (Part B): **VERIFIED-fetched** = I opened the URL with an HTTP fetch this session; **VERIFIED-index** = URL resolves and content confirmed via search-engine extraction (tables/text shown), not re-fetched by me; **UNVERIFIED** = not opened, listed only as a lead.

---

## Part A — Four falsifiable hypotheses

### H1 (testable TODAY, no new data): the regulatory liberalisation wave
- **(a)** Across the 19-country panel, regime scores shift monotonically from prohibitive/restrictive toward licensing/open over 2013–2026 — a continent-wide regulatory-diffusion wave, not idiosyncratic noise.
- **(b)** Map ordinal regime to integers (prohibitive=0, restrictive=1, drafting=2, sandbox=3, licensing=4, open=5); dependent = regime score, independent = year, on 173 country-years.
- **(c)** Ordered logistic regression / Spearman rank correlation of regime score on year; plus a Fisher-exact test of regime × regional-bloc membership (UEMOA/BCEAO, CEMAC/BEAC, independent regulators).
- **(d) Expected if frame right:** significant positive year coefficient; bloc dummies significant (the redistributed-sovereignty architecture is regional, not purely national).
- **(e) FALSIFIES if:** trend is flat or negative (regimes revert to prohibitive, e.g. sustained 2026 re-bans), or no regional clustering.
- **(f) Additional variable needed:** none (uses the existing panel). This is the "today" hypothesis.

### H2 (Layer 1 × Layer 2 divergence): declaration does not bind activity
- **(a)** Legal permissiveness and real on-chain activity are weakly or inversely related — prohibitive regimes (Nigeria 2021, Egypt, Morocco, Ethiopia) still show high adoption, so the zone's declaration and its flows diverge.
- **(b)** Join Chainalysis country adoption rank and on-chain value received (USD) per year onto the country-year panel; keep regime as the ordinal Layer-1 variable.
- **(c)** Rank/correlation and OLS of on-chain value received (and adoption rank) on regime score, controlling for GDP per capita (PPP); report the sign, not just significance.
- **(d) Expected if frame right:** near-zero or negative association — the strictest regimes sit on the busiest markets.
- **(e) FALSIFIES if:** strong positive association (permissive ⇒ more activity) — i.e. law actually binds behaviour and the "zone" is real, not theatrical.
- **(f) Additional variable needed:** `adoption_rank_year` and `onchain_value_received_usd_year` (Chainalysis Global Adoption Index + Geography of Cryptocurrency, 2020–2026). ~1 day to harvest top-20 tables; full 151-country list only for years Chainalysis publishes it.

### H3 (Layer 1 × Layer 3 divergence): registration domicile ≠ operation market
- **(a)** Firms serving African markets register/licence in permissive foreign or offshore jurisdictions (Seychelles, Mauritius, UAE, Singapore) that are neither where they operate nor where their home law sits.
- **(b)** Build a firm-level table: firm → operation market (Africa country) → registration/licence jurisdiction → home country, from Layer-3 registers (Part B).
- **(c)** Cross-tabulation / directed-network analysis: proportion of African-market firms whose registration jurisdiction differs from their operation market; test whether registration clusters offshore.
- **(d) Expected if frame right:** systematic mismatch — registration clusters in Seychelles/Mauritius/UAE/Singapore while operations sit in Nigeria/Kenya/South Africa.
- **(e) FALSIFIES if:** registration domicile matches operation market and home law (no offshore clustering — firms are licensed where they operate).
- **(f) Additional variable needed:** firm-level `registration_jurisdiction`, `operation_market`, `home_country` (Seychelles FSA VASP list, Mauritius FSC register, FSCA CASP register, Nigeria SEC ARIP, Kenya CMA/CBK, DMCC Dubai, MAS Singapore). Snapshot (single month) collectable in ~1 day; a full firm-matched cross-jurisdiction registry is a ~1-month reconciliation task.

### H4 (the frame's signature): divergence is bimodal — strategy vs symptom
- **(a)** Layer divergence is not a single continuum but two clusters: strategy-driven zones (state builds the zone AND licenses real operations — Rwanda, South Africa) versus symptom-driven shells (state sells registration with no operations — Seychelles, Mauritius), separated by state capacity.
- **(b)** Compute a per-country divergence score = |Layer-1 permissiveness − normalised adoption rank| + offshore-registration share; pair with a state-capacity proxy (GDP per capita, FATF R.15 rating).
- **(c)** Cluster analysis / fuzzy-set QCA on divergence components vs state capacity; test for two modes rather than one.
- **(d) Expected if frame right:** two clusters — thin-capacity states show high declaration-vs-operations divergence (shell), strong states show low divergence but deliberate zone-building (strategy).
- **(e) FALSIFIES if:** a single continuum (divergence is just a linear function of state weakness, with no qualitative break).
- **(f) Additional variable needed:** `fatl_r15_rating` (FATF targeted update jurisdiction table), `gdp_pc_ppp` (World Bank WDI), plus H2/H3 variables.

**Known data-quality flag before any H2 run:** `atlas_data.json` codes Nigeria `adoption_rank_2025 = 2`, which matches the Chainalysis **2024** index (Nigeria #2); the **2025** index ranks Nigeria #6. Any H2 merge must align rank year to the Chainalysis release year, or the "test" tests an artifact.

---

## Part B — Data inventory for the two missing layers

### Layer 2 — real operations / flows

| Source | URL | Variables | Years | Format | Licence / terms | Effort | Collectable in |
|---|---|---|---|---|---|---|---|
| Chainalysis Global Crypto Adoption Index (annual blog) | https://www.chainalysis.com/blog/2025-global-crypto-adoption-index/ · 2026: https://www.chainalysis.com/blog/2026-global-crypto-adoption-index/ · 2024: https://www.chainalysis.com/blog/2024-global-crypto-adoption-index/ | country overall rank + 4 sub-index ranks (centralised value, retail, DeFi, institutional), 0–1 score | 2020–2026 (6 editions; 151 countries in 2025, 117 in 2026) | HTML tables (top-20 published; full list in report PDF) | **VERIFIED-fetched** (2025). Free to read; proprietary — cite, do not redistribute raw | ~2–3 h to harvest full country×year rank matrix across editions | **1 day** (top-20 trivial; full list partial by year) |
| Chainalysis Geography of Cryptocurrency (regional/country value) | blog https://www.chainalysis.com/blog/subsaharan-africa-crypto-adoption-2025/ · 2023 PDF https://www.chainalysis.com/wp-content/uploads/2024/06/the-2023-geography-of-cryptocurrency-report-release.pdf | on-chain value received by country (USD), regional totals, asset mix | Jul 2022–Jun 2025 (3 report years; SSA $205bn in 2025, Nigeria $92.1bn) | PDF / blog | **VERIFIED-index**. Free; proprietary | ~2–3 h to extract country value series (only countries Chainalysis names) | **1 day** (headline numbers) / **1 month** (full geolocated series is NOT public) |
| CV VC / Absa African Blockchain Report | 2025: https://cib.absa.africa/wp-content/uploads/2026/06/AfricaBlockchainReport2025.pdf · 2024: https://cib.absa.africa/wp-content/uploads/2025/10/Africa-Blockchain-Report-2024_Digital.pdf · index https://www.cvvc.com/insights | VC funding by country, by HQ vs operational focus, deals, round type, sector | 2021–2025 (5 editions) | PDF (free; Absa-hosted direct download; cvvc.com gates behind a contact form) | **VERIFIED-fetched** (index) + **VERIFIED-index** (PDFs). Proprietary | ~2–3 h per edition | **1 day** (top-line country funding) |
| World Bank Remittance Prices Worldwide | https://remittanceprices.worldbank.org/data-download (Excel: /sites/default/files/rpw_dataset_2011_2025_q1.xlsx) | corridor-level cost, send/receive country, operator, product | 2011–Q1 2025 (Q3 2025 also posted) | **Excel (.xlsx)** | **VERIFIED-fetched**. Open licence, attribution required ("The World Bank, Remittance Prices Worldwide") | ~1 h (clean machine-readable) | **1 day** |
| DeFi Llama (on-chain volume proxy — CAVEAT) | https://api-docs.defillama.com/ (free API, no key; TVL, DEX volumes, stablecoins, bridges) | TVL, DEX volume, fees by **chain/protocol** — NOT country | current + historical | JSON API | **VERIFIED-index**. Free/open API | — | **NOT directly usable** for Layer 2 country mapping; only a proxy if geolocating chains/protocols to Africa (weak). Flag as a gap, not a fill. |

### Layer 3 — registration domicile / licence registers

| Source | URL | Variables | Years | Format | Licence / terms | Effort | Collectable in |
|---|---|---|---|---|---|---|---|
| South Africa FSCA CASP register | https://www.fsca.co.za/ (published lists; Dec-2024 / Dec-2025 / Mar-2026 PDFs) · aggregate https://vasptracker.com/en/za/register/ | firm name, FSP number, licence category (CAT I/II/IIA), authorised activities | Apr 2024–Mar 2026 (rolling; 298 licensed CASPs at Mar 2026) | PDF lists | **VERIFIED-index**. Public register | ~1–2 h to parse into firm list | **1 day** |
| Seychelles FSA VASP list | https://fsaseychelles.sc/vasp/licensed-vasps · caution press release https://fsaseychelles.sc/media/regupdates/Press_Release_-_Caution_regarding_Virtual_Asset_Services__Providers.pdf | VASP name, legal entity, activity classes, approval date, status | 2024–2026 (VASP Act 2024; ~1 fully licensed + 8 under assessment) | HTML | **VERIFIED-fetched**. Public register | ~0.5–1 h (small list) | **1 day** |
| Mauritius FSC Register of Licensees | https://www.fscmauritius.org/en/being-supervised/register-of-licensees · codified list https://www.fscmauritius.org/licensing-supervision/codified-list · VAITOS Act https://www.fscmauritius.org/media/119928/the-virtual-asset-and-initial-token-offering-services-act.pdf | licensee name, licence class (VAITOS classes M/O/R/I/S), issue date | 2019–2026 | Online searchable register (**no bulk export**) + HTML codified list | **VERIFIED-fetched**. Public register | ~3–4 h (manual query per class; no download) | **1 day** snapshot / **1 month** full enumeration |
| Nigeria SEC ARIP / licence list | https://sec.gov.ng/fintech-and-innovation-hub-finport/registered-fintech-operators/ · ARIP clears https://sec.gov.ng/for-investors/sec-nigeria-clears-additional-vasps-for-accelerated-regulatory-incubation-programme/ | company name, function (digital assets exchange), sponsor, cohort | 2023–2026 (Busha, Quidax first licences 2025; +7 firms Jul 2026, +3 Aug 2026) | HTML tables + press releases | **VERIFIED-fetched**. Public register | ~1 h | **1 day** |
| Kenya CMA / CBK | licensees https://licensees.cma.or.ke/ · VASP operationalisation notice https://www.cma.or.ke/download/68/public_notice/6923/vasps-cma-cbk-public-notice.pdf | licensee name, licence number, address (CMA list); VASP licence classes + capital requirements | 2025–2026 (VASP Act 2025; Regulations gazetted 22 Jul 2026; no licences issued yet) | HTML list + PDFs | **VERIFIED-index**. Public register | ~1 h | **1 day** |
| FATF Targeted Update on VAs/VASPs (7th, 2026) | https://www.fatf-gafi.org/content/dam/fatf-gafi/reports/7th-targeted-update-on-implementation-fatf-standards-vas-vasps-2026.pdf.coredownload.pdf · 2024: https://www.fatf-gafi.org/en/publications/Fatfrecommendations/targeted-update-virtual-assets-vasps-2024.html | per-jurisdiction: risk assessment done, prohibition, licensing regime, travel rule, R.15 rating (C/LC/PC/NC) + assessment date | 2019–2026 (149 jurisdictions at Apr 2026) | PDF (jurisdiction table) | **VERIFIED-fetched** (2026). Public | ~2 h to extract Africa rows (Kenya NC-2022, Nigeria PC-2024, Ethiopia PC-2021, Morocco PC-2024, Seychelles LC-2026, South Africa LC-2024) | **1 day** |
| Seychelles offshore IBC registry (OECD Global Forum peer review) | lead only — OECD Global Forum Seychelles peer review (2026) documents cumulative/active IBC counts (243,079 cumulative / 42,644 active at end-2024) | cumulative vs active IBC registrations, dissolved/struck-off | through 2024 | PDF (OECD) | **UNVERIFIED** — primary OECD PDF not opened; figure confirmed only via secondary source (economicsbybogdanova.com dossier) | ~1 h once primary located | **1 day** for the snapshot; **1 month** for a registration time series |

**Honest note on Layer-2 depth:** the country×year *value-received* series that H2 wants is only partially public — Chainalysis publishes headline country numbers and top-20 ranks, not the full 151-country USD matrix in machine-readable form. So H2 is runnable **today at top-20 resolution** and only at full resolution after either purchasing Chainalysis data or substituting the adoption rank (which is public and complete-ish).

---

## Part C — Novelty positioning (200 words)

The honest assessment is that the novelty is **thin right now and would be real with Layers 2–3 added.**

What is already public and not ours: Chainalysis ranks adoption and reports on-chain value; CV VC/Absa tabulate blockchain funding by country; regulators publish licence registers. None of this is novel. What *would* be novel is not any single layer but the **measured divergence between the three**: quantifying, per country-year, the gap between what the state declares (Layer 1), what actually flows (Layer 2), and where the firms sit (Layer 3) — and showing that the divergence, not any layer alone, is the empirical signature of graduated sovereignty.

Existing academic work on African crypto regulation is almost all single-country legal-descriptive or regional AML-compliance (FATF R.15 ratings); it does not join a legal-regime panel to on-chain activity and to registration domicile in one dataset. The industry reports treat regulation as context, not as a variable to be correlated with flows. Our contribution, if we close the gap, is the three-layer panel itself — a structure no published source assembles.

Until Layers 2–3 are actually coded into `atlas_data.json`, the novelty claim is an aspiration, not a result. The single most honest move tomorrow is to say exactly that.

---

## Part D — "Is this real research?" (five sentences)

1. Yes — it has a falsifiable core: three variables (legal regime, on-chain activity, registration domicile) measured across 19 countries and 13 years, and four hypotheses that specific data patterns would kill.
2. The regime layer already exists and one hypothesis — that Africa's crypto regimes liberalised over 2013–2026 in a regional, bloc-structured way — can be tested against the data we already have, today.
3. The genuinely new claim is the *divergence* between the three layers — law here, activity there, firms registered somewhere else — and that claim is currently argued, not yet measured.
4. The public data to measure the two missing layers exists and is verified: Chainalysis and CV VC/Absa for flows, and the licence registers of South Africa, Seychelles, Mauritius, Nigeria, and Kenya for domicile — harvestable in about a day at headline resolution.
5. So the honest answer is: the design is real research, the first test runs now, and the full novel result is one focused data-collection pass away — not a promise, a schedule.
