# FINDINGS — the layer above the panel

Corpus: **290 URLs opened, 213 with extracted text** (166 fetched directly, 12 via Wayback mirror,
4 via local OCR of scanned PDFs, the rest from the live dataset recheck). All 136 document rows,
48 dataset rows, 54 initiatives and 54 quotes carry a URL that was opened in this run; the 8 rows
that were not fully readable say so in their `status` column instead of being dropped.

Overlap check against the existing package: **6 of 136 document URLs** already appear in
`africa-crypto/data/sources.csv` (NITDA policy, NITDA strategy, Nigeria's Digital Free Zones release,
Rwanda CMA consultation, Zimbabwe SI 99/2026, Seychelles licensed-VASP list). The other 130 are new,
including every licence register, every annual report and all 4 OCR'd instruments.

The point of this pass was not to re-code the 19-country panel. It was to find out **what the state
says about itself**, and whether that layer can carry variables. It can — but mostly by
contradicting the frame in useful ways.

---

## 10 most valuable finds

1. **South Africa publishes a licence series that breaks the headline.**
   FSCA, 12 Dec 2025: **512 applications, 300 approved, 14 declined, 121 withdrawn**. Same release,
   one year earlier: **420 / 248 / 9 / 106**. So South Africa alone has ~300 licensed CASPs and
   **81 open investigations** into unlicensed ones. The "wave of declarations without a wave of
   licences" is true for 18 of 19 countries and false for the biggest market. Any version of the
   thesis has to be stated as *"licensing concentrated in one jurisdiction"*, not *"no licensing"*.
   → `documents.csv` DOC056–058; `claims.csv` Q020–Q021.

2. **Zambia's 2026 reversal is the cleanest natural experiment in the corpus.**
   March 2026: *"this registration exercise is a preliminary step and does not constitute a license
   or official approval to operate as a VASP in Zambia."* September 2026 (Government Gazette 7991,
   Notice 1439): Directive 4(1) *"A person shall not operate as a virtual asset service provider
   without a licence"*, 90-day determination, fit-and-proper tests, public register, criminal
   penalty. Six months, one regulator, opposite regimes, both read from primary text (OCR).
   → `documents.csv` DOC075–077; `claims.csv` Q040–Q041; `gaps.md` §2.1.

3. **Ethiopia legislates in its strategy what its central bank prohibits.**
   Digital Ethiopia 2030 (PMO, 155 pp) plans *"a regulated DeFi ecosystem"*, CBDC pilots and
   *"regulate use of stablecoins… under a sandbox with safeguards"* — while NBE Proclamation
   1359/2024 keeps crypto payments prohibited. No repeal found. This is not noise: it is a state
   running two incompatible theories of money at once, which is exactly what "graduated
   sovereignty" predicts and what a single regime score cannot record.
   → `documents.csv` DOC064–071; `claims.csv` Q028–Q030.

4. **Rwanda is the only country in the corpus that publishes its own licensing gap.**
   Law 023/2026 was gazetted 28 May 2026. In **November 2026** the CMA was still inviting comments
   on the *draft implementing regulations*. Therefore zero VASP licences were legally possible in
   2026 — and the state says so itself, in a dated press release. Most countries leave that
   inference to the researcher.
   → `documents.csv` DOC022–024.

5. **Zimbabwe publishes the price of a licence before issuing any.**
   SI 61 of 2026 sets VFIFC fees in USD: **5,000 to apply, 40,000 for a licence, 50,000 annual
   supervision** for crypto exchanges. A state that has priced a licence and has no register of
   licensees is the purest observable form of "declaration without issuance".
   → `documents.csv` DOC085; `claims.csv` Q043.

6. **Mauritius, the continent's oldest VASP regime, issued 2 licences in 2024/25.**
   FSC Annual Report 2024/25: *"2 Virtual Asset Service Provider (VASP) licences were issued"*, plus
   4 AML/CFT and 4 prudential inspections covering VASPs. In the same report: *"The Commission is
   ensuring Mauritius positions itself as Africa's Fintech and Digital financial services leader."*
   Hub claim and throughput in one document.
   → `documents.csv` DOC087; `claims.csv` Q031–Q033.

7. **A regional body has already measured the wave, and its numbers match the thesis.**
   ESAAMLG follow-up (Sep 2025): **41% (7 of 17) have begun licensing or registering VASPs; 59%
   (10 of 17) have no legal framework at all**; 8 have designated supervisors; few implement the
   travel rule. This is an independent coder — usable as external validation instead of relying on
   my own 19-country coding.
   → `documents.csv` DOC133–134; `claims.csv` Q049–Q050.

8. **Nigeria's own executive order concedes the fragmentation the audit found.**
   Presidential Executive Order on Virtual Assets Coordination (17 Jul 2026) exists because the
   environment *"has become fragmented as virtual assets increasingly blur the traditional
   boundaries between currencies, money, commodities and securities"*, and creates a council chaired
   by the CBN with NRS and SEC as vice-chairs. Combined with the ARIP framework (incubation, not
   licensing), this closes the case that Nigerian "licences" were never licences.
   → `documents.csv` DOC006, DOC009; `claims.csv` Q006, Q051.

9. **The Digital Free Zones programme is where Nigeria's licensing capacity actually sits.**
   Itana is licensed by NEPZA as a digital SEZ on 72,000 sq m inside Alaro City inside the Lekki
   Free Zone; the presidential steering committee covers "regulation, taxation, banking, immigration
   and arbitration". Zone licensing is a standing administrative function with published fees and a
   register (Kenya SEZ Act s.30 mandates one). Crypto licensing has none of these. **The state can
   license; it has chosen to license territory, not tokens.**
   → `documents.csv` DOC013–017; `initiatives_more.csv` M001–M004.

10. **The datasets that would settle the question are closed.**
    IMF AREAER (403 — the only source coding crypto as a *capital control*), ITU DataHub (403),
    SAFLII (403), FATF ratings (403), fDi Markets (paid), Remittance Prices direct files (403).
    Meanwhile Laws.Africa's Content API, Kenya Law's Akoma Ntoso URIs (`/akn/ke/act/2025/20/eng@DATE`)
    and the World Bank Indicators API are open and give *dated* legal and economic series.
    The feasible design is therefore: open legal/economic APIs + hand-coded primary documents, not
    the aggregate trackers everyone cites.
    → `datasets.csv` DS17–DS19, DS31–DS32, DS13.

---

## 10 strangest / most unexpected

1. **A zone legislating money.** Próspera's Technical Secretary promulgated a resolution authorising
   payment of taxes and fees in "qualifying cryptocurrency" (BTC, ETH, Dai, USDC, USDT) under the
   zone's own charter — no national gazette involved. Delegated monetary authority with a filing
   number. (`documents.csv` DOC130–131; `claims.csv` Q047.)

2. **A network state whose constitution is a newsletter.** Afropolitan's "Minimum Viable State" sets
   longevity and legitimacy conditions for statehood, and its manifesto argues the next Facebook
   will be *"a full-blown digital republic coordinated by its native currency"*. Sovereignty claimed
   by doctrine and token, with no territory and no delegation. (`claims.csv` Q048.)

3. **Zambia's regulator used the Bitcoin-maximalist argument.** The Bank of Zambia's own circular
   cites "the resilience of a decentralized system against a single point of failure" as a *benefit*
   — in the same document that imposes mandatory registration. Central banks rarely adopt the
   industry's framing in their own instruments.

4. **Ethiopia's energy ministry counts the mining the finance ministry banned.**
   Ethiopian Energy Outlook 2025: data-centre demand from crypto mining is expected to exceed
   **8 TWh in 2025 ≈ 30% of total electricity demand**, and rising tariffs will reduce mining
   investment. A state can be simultaneously prohibitionist and a top-10 hashrate host.

5. **The tariff, not the licence, was the instrument.** Capital Ethiopia (Nov 2025): Ethiopian
   Electric Power ended the flat-rate tariff for miners; Ethiopia had contributed **7–10% of global
   Bitcoin hashrate**. Policy changed with no statute. No legal dataset records this.

6. **A finance ministry arguing crypto has "no fundamental value" in a PowerPoint.** Cameroon's
   MINFI presentation: crypto *"escape[s] the control of States and banks"* and has *"neither
   anchor, nor reference, nor fundamental value"*. The anti-crypto case stated as monetary theory,
   not compliance.

7. **A regional supervisor overruling a member state's monetary experiment.** COBAC's 6 May 2022
   communiqué bans CEMAC banks from holding, exchanging or valuing anything in crypto — weeks after
   the Central African Republic made bitcoin legal tender. The CAR then had key Sango elements
   struck down by its own Constitutional Court (Aug 2022). Two levels of sovereignty, two reversals.

8. **Ghana's regulator keynoted a commercial bank's crypto summit.** First Deputy Governor, at the
   Standard Chartered Digital Assets Summit in Accra, June 2026, saying *"Digital assets are
   changing how value is stored, transferred, and exchanged."* Venue as evidence of state–industry
   alignment; the same bank had been barred from crypto five years earlier.

9. **"Hub" is used by states that ban crypto.** Ethiopia (hub + payment ban), Egypt (GAFI hub claim,
   no licence ever granted under Law 194/2020 art. 206), Mauritius (hub claim, 2 licences).
   Hub rhetoric is orthogonal to regime openness — a finding that kills any "hub index" shortcut.

10. **A regulator published a warning about firms claiming its own jurisdiction.**
    Seychelles FSA (Oct 2024): entities not operating as a VASP on 1 Sep 2024 must apply first, and
    a press release cautions about VASPs "claiming to be affiliated with Seychelles". The offshore
    brand is being policed by the offshore regulator — jurisdiction-as-product, contested.

---

## What contradicts "the law exists, the licences do not"

| Evidence | Effect on the claim |
|---|---|
| **South Africa: 300 approved of 512 applications** (FSCA, Dec 2025), 248 of 420 a year earlier | Not a handful. One jurisdiction issues at industrial scale, under a *securities* law (FAIS), not a crypto act. |
| **South Africa: 81 unlicensed-CASP investigations** | A working regime has enforcement volume; the panel currently has no enforcement variable. |
| **ESAAMLG: 7 of 17 jurisdictions licensing or registering** | The regional base rate is ~41%, not ~5%. The 19-country panel over-samples the laggards. |
| **Zambia: licence created Sept 2026** | A country coded "drafting" for years moved to full licensing in one gazette. Annual coding will miss it. |
| **Kenya: Act (Nov 2025) → Regulations (Jul 2026)** | Nine months from law to operational rules. "Drafting" is not a stable state; the lag is short where the executive wants it. |
| **Rwanda: law (May 2026) → draft regulations still out (Nov 2026)** | The opposite lag, in the same year. Lag length is a variable, not a constant. |

What survives intact:

- **No country outside ZA/MU/SC publishes a register of licensees.** Thirteen of nineteen publish
  nothing list-like. That is the real finding: not that licences are absent, but that **issuance is
  unobservable** in most of the continent. The claim should be restated as *"licensing is
  unverifiable outside three jurisdictions"*, which is both true and harder to attack.
- **Declaration volume vastly exceeds register volume.** Nigeria has a 32-page blockchain policy, a
  steering committee, a whitepaper and an executive order — and an incubation programme instead of
  licences. Zimbabwe has priced licences in USD with no list of licensees.

---

## Three variables computable on what was found

### V1. `register_disclosure` — does the state let you count its licensees? (0/1/2, annual)
Code 2 if a public register of crypto licensees exists and is machine-readable or list-shaped
(ZA FSCA list, MU FSC Online Register, SC FSA list); 1 if a register is *mandated in law* but not
published (KE SEZ-style provisions, ZM Directive 18, ZW SI 99); 0 if neither.
**Why it matters:** it separates "no licences" from "no visibility", which the current panel
conflates. It is codable from the 136 document rows here, needs no scraping, and is falsifiable
against the register URLs in `documents.csv`.

### V2. `declaration_to_operation_lag` — months from first binding instrument to first operational rule
Measured for every country with a dated pair: Kenya Act 2025-11-04 → Regulations 2026-07-22
(**8.6 months**); Rwanda Law 2026-05-28 → draft regs still open 2026-11 (**≥5.5 months, censored**);
South Africa 2019 consultation → first CASP licence 2023-06 (**~48 months**); Zambia notice
2026-03-27 → licence directive 2026-09-18 (**175 days, reversed direction**); Mauritius Act
2022-02-07 → licences issued (2 in FY2024/25).
**Why it matters:** this is a survival-time variable, censored by 2026, that turns "drafting" from a
state into a duration — and it is measurable from gazette dates alone, which is the most reliable
thing a state publishes.

### V3. `zone_over_crypto_licence_ratio` — licensed zones ÷ licensed crypto firms, per country-year
Numerators: NEPZA zone list, SEZA register (statutory), GAFI zone counts, KIFC/Itana/KIC as single
units. Denominators: FSCA 300 (ZA), 2 (MU), 1 (SC), 0 (elsewhere).
**Why it matters:** it operationalises the paper's core claim — that the state licenses *territory*
far more readily than *tokens* — as a number rather than a metaphor. Nigeria's ratio is effectively
infinite (zones yes, crypto licences no); South Africa's is the only case where both sides exist.

---

## One-paragraph extension (if there were another day)

I would spend it converting this map into three dated series and closing the two biggest blind spots.
First, pull **Laws.Africa Content API** and the **Kenya Law Akoma Ntoso** endpoints programmatically
to get *versioned* statutes — `eng@DATE` gives point-in-time law, which is the only honest way to
date regime changes instead of inferring them from press releases; that would let me rebuild the
173-row panel with a source per transition rather than a note. Second, get behind the 403s that
matter: **IMF AREAER** (crypto as a capital control — the variable the literature never uses) via an
institutional login, and **SAFLII** for the case-law layer, which is where de facto crypto activity
actually meets the state (exchange closures, forfeiture, consumer claims) and which this corpus
covers with exactly one Kenyan judgment. Third, run the **register_disclosure** and
**declaration_to_operation_lag** codings across all 19 countries and test whether lag predicts
licence uptake — with 19 clusters and heavy censoring the answer will be descriptive, not causal, and
I would say so. In parallel I would fix the sampling defect: this corpus is 21 Nigerian documents and
1 Tunisian, which is a map of *portals*, not of *states*. A day spent on the four French/Portuguese
legal portals (Droit-Afrique, LegisPalop, Mozlex, Joradp) would probably add 20 primary documents
from the countries the thesis is weakest on.
