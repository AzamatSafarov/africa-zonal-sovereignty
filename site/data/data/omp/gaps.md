# Gaps, closed doors, contradictions

Working log of what was searched and not found, what is structurally unavailable, and where
sources disagree with each other or with the existing research package.

Access date for everything in this file: **2026-11-29/30**. Corpus: 280 URLs opened,
206 verified (text extracted), 24 verified only by OCR or Wayback mirror, ~50 failed.

---

## 1. What I looked for and could not get

### 1.1 Registers that do not exist or are not published

| What | Countries tried | Outcome |
|---|---|---|
| Public register of licensed VASPs | RW, KE, GH, ZM, NG, TZ, UG, MA, SN, CM, MZ, ET, TN | **Not found anywhere.** Only ZA (FSCA list, 36 pp), MU (FSC Online Register, JS-only), SC (FSA list, 1 name), ZW (fees gazetted, no register) publish anything list-like. In the other 13 the absence is itself the finding: a licence regime without a register cannot be audited. |
| Licence counts as a time series | All 19 | Only ZA publishes a differenced series (420 apps/248 approved Dec 2024 → 512/300 Dec 2025). MU gives 2 per year inside an annual report. SC gives 1 licensee. No country publishes a quarterly count. |
| Number of *applications* received | RW, KE, GH, ZM, NG | Zero disclosure. Ghana's Bill memorandum cites adoption rank and user counts but no applicant pipeline. |
| Rejected/withdrawn applications | All except ZA (14 declined, 121 withdrawn) | Silence everywhere else. Approval counts without rejection counts cannot distinguish "no demand" from "demand filtered out". |
| Enforcement statistics | All except ZA (81 investigations) | Seychelles publishes warning notices individually but no count. Others publish nothing. |

### 1.2 Documents that exist but are closed to automated access

| Document | Host | Block | Workaround | Status |
|---|---|---|---|---|
| Kenya VASP Regulations 2026 (LN 134/2026) full text | new.kenyalaw.org | HTTP 202 to every request, all user agents | Wayback has no capture; PDF endpoint also 202 | **Unverified.** Title, gazette number and date taken from search index only. |
| FATF consolidated assessment ratings | fatf-gafi.org | HTTP 403 (Cloudflare) | Wayback `if_` snapshots for some pages | Partly recovered |
| IMF AREAER database | elibrary-areaer.imf.org | HTTP 403 | Wayback front page only, no query results | **Blocked.** The one source that codes crypto *as a capital control* is not machine-readable without a subscription. |
| ITU DataHub | datahub.itu.int | HTTP 403 | none found | **Blocked** |
| SAFLII | saflii.org | HTTP 403 | none found (AfricanLII federates but not full text) | **Blocked.** Court cases about crypto are therefore under-covered. |
| Remittance Prices Worldwide direct file | remittanceprices.worldbank.org | HTTP 403 on file endpoint | Catalog page works; Data360 API untested for this dataset | Partial |
| UNCTAD Investment Laws Navigator | investmentpolicy.unctad.org | HTTP 403 mid-run (worked earlier) | retry later | Intermittent |
| Bank Al-Maghrib annual reports | bkam.ma | HTTP 403 | Wayback `if_` snapshot of the DSB 2025 report | Recovered |
| Bank of Ghana eCedi report 2024 | bog.gov.gh | connection refused on that path | design paper 2022 retrieved instead | Partial |
| NBFIRA Virtual Assets Act 2025 | nbfira.org.bw | PDF is 23 bytes / scan-only | e-laws.botswanalaws.com does not resolve | **Unverified.** Botswana's principal crypto statute could not be read this round. |
| Bank of Zambia gazette directives | boz.zm | PDF is a scan, no text layer | local tesseract OCR | Recovered by OCR |
| COBAC communiqué | beac.int | PDF is a scan | local tesseract OCR | Recovered by OCR |
| Moroccan draft bill 42.25 | sgg.gov.ma | PDF is a scan, and host 403s | Wayback `if_` + OCR | Recovered by OCR |

### 1.3 Data classes that simply do not exist publicly

- **Crypto-specific FDI.** fDi Markets is paid; UNCTADstat has no crypto sector line. There is no
  open series of "crypto/fintech FDI projects into African cities", so the zone-declared vs
  investment-arrived test cannot be run on open data.
- **Mining capacity by country.** Cambridge CCAF stopped at 2020; no state publishes licensed
  miner counts. Ethiopia's energy ministry publishes TWh demand, which is a proxy, not a count.
- **Zone-level employment or output.** NEPZA/SEZA/GAFI publish zone *lists*, not zone *accounts*.
- **Parliamentary debates (Hansard) on crypto.** Only Kenya's and South Africa's are online; the
  rest are PDF-only or absent. Nothing searchable across the 19.
- **Lobbying/consultation submissions.** Only Rwanda's CMA consultation page exists; submissions
  are not published. Who wrote the laws is not observable.

---

## 2. Contradictions between sources

### 2.1 Zambia contradicts itself inside six months — the sharpest case in the corpus

- **10 Mar 2026 / 27 Mar 2026 (Bank of Zambia):** "this registration exercise is a preliminary step
  and does not constitute a license or official approval to operate as a VASP in Zambia."
- **18 Sep 2026 (Bank of Zambia, Government Gazette No. 7991, Gazette Notice 1439):** Directive 4(1)
  — "A person shall not operate as a virtual asset service provider without a licence", with a
  fine or up to two years' imprisonment, a 90-day determination deadline, fit-and-proper tests and a
  public register.
- **Implication for the panel:** Zambia's 2026 regime code flips from `registration` to `licensing`
  within one year. Any country-year scheme that codes 2026 once will mis-code Zambia whichever value
  it picks. This is the strongest argument in the corpus for sub-annual regime dating.

### 2.2 Ethiopia: a strategy that legislates what the central bank prohibits

- **NBE Proclamation 1359/2024** (via NBE notices): crypto may not be used as a means of payment
  unless the NBE authorises it.
- **Digital Ethiopia 2030 (PMO, 2026):** "Develop a regulated DeFi ecosystem… Conduct CBDC
  feasibility pilots… Regulate use of stablecoins… under a sandbox with safeguards."
- No repeal of the prohibition was found. Two state documents, same year, opposite directions.
  Either the strategy is non-binding aspiration, or the prohibition is narrower than reported —
  the corpus cannot decide which, and that ambiguity should be reported, not resolved by fiat.

### 2.3 Nigeria: three incompatible statements about "licensing"

- **SEC ARIP framework (2024) and checklist (2025):** incubation/onboarding, explicitly not a licence.
- **Presidential Executive Order (Jul 2026):** describes the environment as "fragmented", creates a
  council — i.e. the state concedes there is still no single licence.
- **Secondary trackers:** count Nigerian firms as "licensed" on the strength of ARIP admission.
- The existing package's audit already flagged this (Nigeria "licences" = approvals-in-principle).
  This corpus confirms it from the primary documents and adds the 2026 executive order as the
  state's own admission.

### 2.4 South Africa: "laws but no licences" fails on the numbers

- FSCA: **512 applications, 300 approved, 14 declined, 121 withdrawn** (12 Dec 2025).
- FSCA 2024: **420 applications, 248 approved, 9 declined, 106 withdrawn** (10 Dec 2024).
- ESAAMLG (2025): South Africa "had the highest sanction count" in the region for unregistered VASPs.
- So South Africa has both a licence stock *and* enforcement volume. The headline claim's
  "licences at a handful" holds only if South Africa is excluded — which the existing package
  partially does by counting "verified jurisdictions" rather than licensees.

### 2.5 Mauritius: hub claim vs throughput

- FSC annual report 2024/25: **2 VASP licences issued** in the year; 4 AML/CFT + 4 prudential
  inspections including VASPs.
- Same report: "The Commission is ensuring Mauritius positions itself as Africa's Fintech and
  Digital financial services leader."
- Third-party tracker (thebanks.eu) claims **12 VASPs supervised** — a 6× difference from the
  regulator's own issuance figure. Either the tracker counts pre-2022 ITO/custodian licences or it
  is wrong. Unresolved; flag both numbers.

### 2.6 Seychelles: one licensee, eight under assessment

- FSA list: 1 fully licensed VASP, 8 applications under assessment (tracker reading, 2 Nov 2026).
- FSA press release (Oct 2024): entities that were not operating as a VASP on 1 Sep 2024 must apply
  first. So "Seychelles crypto company" ≠ licensee, by the regulator's own statement.
- The gap between offshore brand and onshore licence is the cleanest evidence for the
  "extract jurisdiction, not commodity" thesis.

### 2.7 "Hub" is claimed by almost everyone, including countries with bans

Countries whose own documents call themselves a hub/leader/centre *and* which ban or restrict
crypto: **Ethiopia** (hub + payment ban), **Cameroon** (no hub claim, explicit ban), **Egypt**
(GAFI hub claim, no licence ever granted under Law 194/2020 art. 206). Hub language is therefore
not a proxy for regime openness — it is orthogonal to it. Any variable built on "hub" rhetoric
must be validated against regime, not assumed to correlate.

---

## 3. Sampling and coverage gaps in this corpus

- **Over-covered:** Nigeria (21 docs), Rwanda (13), Ghana (11), Ethiopia (11), Kenya (10), South
  Africa (10). These are the countries with English-language portals and 2024-2026 activity.
- **Under-covered:** Mozambique (3), Tunisia (1), Cameroon (3, all regional-level), Senegal (3),
  Botswana (3 notices, statute unread), Egypt (3), Uganda (3 + regional).
- **Zero primary documents obtained:** Lesotho, Namibia, Malawi, Angola (not in the 19 but in
  ESAAMLG); **Botswana's statute unread**; **Zambia's SEC-side rules not found** (only BoZ).
- **Quotes:** 54 rows, 53 verified verbatim against the fetched text; **Q034 (Mauritius government
  launch headline) is retained but marked unverified** — govmu.org is a JS-only shell and has no
  Wayback capture, so the wording comes from the search index.
- **Language bias:** 9 of 19 countries legislate in French or Portuguese; I read 5 French documents
  and 3 Portuguese pages. Arabic (Egypt, Morocco) coverage is effectively zero beyond translations.
- **No judicial material** except one Kenyan judgment. Case law about exchange closures, asset
  forfeiture and consumer claims is the largest untouched layer.

## 4. Method caveats to carry into the dataset

1. **PDF page counts** come from pypdf; 83 documents have a real count, the rest are HTML.
2. **`pages` for scanned PDFs** is the *total* page count, but OCR covered 1-12 pages only. Claims
   for those rows rest on the first pages, not the whole document.
3. **`mentions_crypto/zones/sovereignty`** are binary flags set by regex over extracted text, then
   manually checked. For Kinyarwanda/French/Portuguese/Arabic documents, regex recall is lower than
   for English — treat 0 as "not found", never as "absent".
4. **Licence counts** for RW, KE, GH, TZ, UG, MA, SN, CM, MZ, ET, TN are *zero verified licences*,
   which is not the same as "zero licences". Absence of a register is not absence of licensees.
5. **Wayback mirrors** are dated snapshots. Each such row carries the snapshot URL, so the date of
   the claim is the snapshot date, not today.
