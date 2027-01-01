# Paper 5 — Vertical Bifacial Agrivoltaics (2017–2026): Foundational Physics, Regional Replication, Albedo Sensitivity, and the Omitted Wind-Load Penalty

*Clio Research Audit — Veritas Commons Series (Paper 5 of 5) | Date: January 1, 2027*

## Abstract
Vertical East–West (E–W) bifacial solar fences are central to our 40-acre Oklahoma agrivoltaic ranch pilot—yet modern preprints frequently repeat their "double-peak output" and "dual land-use" virtues as if newly discovered. We trace and audit the **full-text chronological lineage** across `the local arXiv physics commons database` and `the local arXiv electrical engineering commons database` (`2017 → 2026`: **5 full-text papers** totaling `397,168 chars`, **2 abstract-only** papers, and **2 primary DOE/NREL/Sandia records** in `the local government commons database`), and stress-test them against our Oklahoma `8,760-hr` solar dispatch and **`150 mph` wind-load structural model** (the local agrivoltaic dispatch model). Our audit proves that **Khan, Hanna, Sun, and Alam (`1704.08630`, Purdue 2017)** is the true physics ancestor of the entire field—every subsequent regional paper (`1910.01076`, `2211.00331`) builds directly atop its shading, bypass-diode, and albedo view-factor formulation. Two newer 2026 control papers (`2603.22554`, `2607.10040`) add genuine optimization novelty (convex SOCP tracking and flexible interconnection curtailment)—yet `2607.10040` contains **raw `\lipsum[5]` template placeholder appendices** and admits **`0.93%–1.88%` grid export-limit violations** on cloudy days when its convex relaxation fails exactness. **Most importantly, all five irradiance/control papers completely omit structural wind-load foundation costs**, which in Tornado Alley (`150 mph` gusts) **fail an unbraced fence outright** (`+$0.045/W` pile adder) until guy-wired collars (`163.14 mph` rating, `-$0.1555/W` vs. heavy baseline) close the loop.

---

## 1. Epistemic Provenance Table

| Paper / Record ID | Authors / Org | Local DB | Date | Chars | Audit Tier |
|---|---|---|---|---:|---|
| `1704.08630` | Khan, Hanna, Sun, Alam (Purdue/KAUST, `Appl. Energy 2017`) | `the local arXiv physics commons database` | `2017-04-26` | `192,729` | **FULL_TEXT Audited** |
| `1910.01076` | Riaz, Younas, Imran, Alam, Butt (LUMS/Purdue) | `the local arXiv physics commons database` | `2019-10-02` | `53,776` | **FULL_TEXT Audited** |
| `2211.00331` | Niazi & Victoria (Aarhus Univ., Denmark) | `the local arXiv electrical engineering commons database` | `2022-11-01` | `59,931` | **FULL_TEXT Audited** |
| `2412.07891` | Magableh, Wang, Lin | `the local arXiv electrical engineering commons database` | `2024-12-10` | `1,460` | **ABSTRACT_ONLY in the local dataset** |
| `2509.26396` | Kumar, Singh, Chander (India E-W vs S-N) | `the local arXiv electrical engineering commons database` | `2025-09-30` | `1,922` | **ABSTRACT_ONLY in the local dataset** |
| `2603.22554` | Stuhlmacher, Srisuthankul, Mathieu, Seiler (MTU/UMich) | `the local arXiv electrical engineering commons database` | `2026-03-23` | `62,055` | **FULL_TEXT Audited** |
| `2607.10040` | Wu & Stuhlmacher (Michigan Tech, *PowerUp 2026*) | `the local arXiv electrical engineering commons database` | `2026-07-10` | `28,677` | **FULL_TEXT Audited** |
| `OpenEI #6006` | DOE / NREL *2024 Annual Technology Baseline (ATB)* | `the local government commons database` | `2027-01-01` | full meta | **RAW_DB_TABLE Audited** |
| `OpenEI #8378` | Sandia *PV-IV-EL* (`613` paired IV/EL sets, `438` modules) | `the local government commons database` | `2027-01-01` | full meta | **RAW_DB_TABLE Audited** |

---

## 2. Chronological Lineage: Foundational vs. Regional Extension vs. New Control

### A. The True Ancestor — `1704.08630` (Purdue/KAUST, 2017)
Khan, Hanna, Sun, and Alam formulated the complete global physics of ground-mounted vertical bifacial solar farms: direct + diffuse + albedo irradiance, mutual inter-row shadow masking (`h_s`), and non-uniform string shading with `N_bypass = 3` bypass diodes (Deline 2013 model, bottom-string current limit). Key quantitative claim: at practical **`h = 1.2 m, p = 2 m` row spacing**, vertical bifacial farms yield **`10–20%` more energy** than traditional monofacial farms globally, plus `5–20%` potential soiling reduction, with morning/afternoon double peaks matching late-day utility demand. **Everything downstream builds on this exact view-factor skeleton.**

### B. Agrivoltaic Extensions — `1910.01076` (2019) & `2211.00331` (2022)
- **Riaz, Alam, Butt (`1910.01076`, 2019 — direct continuation by same Purdue senior author Alam!):** Adds crop-level Photosynthetically Active Radiation (`PAR_r`), defines a crop-independent **Land Productivity Factor** (`LPF = PAR_r/100 + Y_e(AV)/Y_e(PV)`), and incorporates empirical **Lahore soiling data** (`0.9%/day` at `20°` tilt vs. negligible vertical loss → `4–7%` net E/W advantage on 1–2 wk cleaning). Proves vertical E/W matches tilted N/S energy+PAR once array density halves.
- **Niazi & Victoria (`2211.00331`, 2022 — Europe / Denmark):** Scales the comparison across EU NUTS-2 regions (`100 m` Corine land cover). Evaluates `s = 6 m, h = 2 m` at Foulum (`56.49°N`), finding **`~30 W/m²`** ideal APV density, **`51 TW` / `71,500 TWh/yr` theoretical EU potential** (`28×` demand — *massive macro ceiling ignoring grid transmission, economics, and structural costs!*). Sharpest practical finding: **vertical bifacial beats single-axis tracking on *price-weighted revenue*** in Denmark DK1 because midday wholesale prices dip while vertical peaks hit morning/evening!

### C. 2026 Operational Control Frontier — `2603.22554` & `2607.10040`
- **Stuhlmacher et al. (`2603.22554`, Mar 2026):** Moves beyond static design to **real-time dual-axis MPC tracking** coupled to the **EPIC crop model** (heat units `HU^d`, temperature stress `REG^d`, `LAI^d`, beer-law PAR interception). Relaxes the nonconvex trigonometry into a **convex SOCP**, achieving up to **`LER = 1.897`**. Candidly notes real microclimate effects (evaporative cooling, pest shifts, soil moisture, bifacial spectral albedo) are *not yet modeled*.
- **Wu & Stuhlmacher (`2607.10040`, Jul 2026 — PowerUp 2026 technical note):** Reuses the exact same `stuhlmacher2024optimizing` SOCP relaxation for single-axis tracking under **flexible interconnection export limits (`P^t ≤ P_bar`)**. Reducing export cap `100% → 40%` boosts crop yield by **`+31%`** via mechanical panel tilt ("productive curtailment") instead of wasting sunlight in the inverter.
  - **Credibility catches audited from full LaTeX:**
    1. **Raw placeholder appendices left in submission:** `\appendix \subsection{First Appendix Title} \lipsum[5]`! (Minor polish miss, confirms rapid preprint/conference draft.)
    2. **Non-exact convex relaxation under clouds:** Because `x² + y² = 1` relaxes to an inequality, cloudy low-cap days (`≤ 50%` export limit) trigger **`0.93%–1.88%` real-power export violations** (`0–0.13%` above `50%` cap)—requiring inverter curtailment backstop in real deployments!
    3. **Honest AI disclosure:** *"AI was used to assist in debugging the code."*

---

## 3. Credibility & "Original vs. Regurgitated" Lineage Audit

| Date | Paper ID | Originality Verdict | Key Omission / Blind Spot |
|---|---|---|---|
| `2017-04-26` | `1704.08630` | **Foundational ancestor** (global vertical bifacial farm physics). | Zero wind-load foundations, zero inverter/storage dispatch, zero crop model. |
| `2019-10-02` | `1910.01076` | **Direct extension** (same senior author Alam) adding `PAR_r`, `LPF`, Lahore soiling. | `LPF` ignores crop-specific nonlinear light saturation; zero structural cost. |
| `2022-11-01` | `2211.00331` | **Strong regional + price-weighted extension** (EU DK1 market arbitrage). | `51 TW` EU potential ignores grid hosting capacity, wind loads, & CapEx. |
| `2025-09-30` | `2509.26396` | **Abstract-only on disk** — likely regional India replication of `1704.08630` (requires full PDF before claiming novelty!). | Unwalked abstract. |
| `2026-03-23` | `2603.22554` | **Genuine control novelty** (convex SOCP MPC + EPIC crop model). | Dual-axis tracker CapEx & high-wind stow loads omitted. |
| `2026-07-10` | `2607.10040` | **Genuine grid-policy novelty** ("productive curtailment" under export caps). | `\lipsum[5]` draft artifact; `0.93–1.88%` relaxation export violations; static `ρ` albedo. |

---

## 4. Independent Quantitative Stress Test (`stress_test_5_agrivoltaics`)

### A. Ground Albedo Sensitivity (Central Oklahoma `40-Acre` Vertical Solar-Fence, `GHI = 1,713.5 kWh/m²·yr`, `bifaciality = 0.85`, `F_gnd = 0.46`)
| Ground Albedo `ρ` | Physical Ranch Surface | Relative Yield vs. Pasture (`0.25`) | Specific Yield (`kWh/kWp·yr`) |
|---:|---|---:|---:|
| `0.15` | Dark bare wet clay / fresh tillage | **`-3.56%`** | `1,414.6` |
| `0.25` | Oklahoma pasture grass (baseline) | `0.00%` | `1,466.8` |
| `0.40` | Light limestone gravel / dry straw | **`+5.34%`** | `1,545.2` |
| `0.55` | Cool white collar strip / snow cover | **`+10.69%`** | **`1,623.6`** |

*(Cross-pilot synergy note: coating our Pilot #1 concrete collar white Limestone/TiO₂ didn't just drop bacterial peak temperature `60.4°C → 42.07°C`—higher local ground albedo directly feeds extra rear-side bifacial photons!)*

### B. The Omitted Tornado-Alley Structural Wind-Load Penalty (the local agrivoltaic dispatch model, `150 mph` Gust)
| Fence Foundation Design | Safe @ `150 mph`? | Critical Gust Rating | Foundation Cost Adder vs. Heavy Baseline (`$/W`) |
|---|---:|---:|---:|
| **Unbraced Vertical Fence** | **`FALSE` (FAILS!)** | `150.0 mph` (insufficient margin) | `+$0.0450/W` |
| **Guy-Wired Lean Collar (`0.35×0.35 m`, `12 mm` wire)** | **`TRUE` (PASS)** | **`163.14 mph`** | **`-$0.1555/W`** *(~`$0.20/W` swing vs. unbraced!)* |

### C. Grounding Against Federal Datasets (`the local government commons database`)
- **OpenEI `#6006` (`NREL 2024 ATB`):** Provides standardized CapEx, O&M, capacity factor, and LCOE baselines (note: **published before 2026 module/tariff shifts**—always date assumptions!).
- **OpenEI `#8378` (`Sandia PV-IV-EL`):** `613` paired IV flash-test + EL image sets across `438` fielded commercial modules (`28` models, `17` brands, `0–5 yr` Albuquerque outdoor exposure)—directly usable for empirical degradation validation rather than assuming flat `0.5%/yr` datasheet decay!

---

## 5. Verdict & Remaining Falsification Gaps
- **Real progress exists, but read the ancestry first:** `1704.08630` (2017) did the heavy physics; `2211.00331` added crucial market-price timing; `2603.22554` / `2607.10040` genuinely advance grid-and-crop control.
- **Universal blind spot across all 5 papers:** **Structural wind loading, foundation concrete carbon, and dynamic wet/dry albedo aging.** On a flat wind-swept ranch like Oklahoma, a vertical solar fence acts as a giant sail—making coupled aero-structural + concrete-collar engineering mandatory before quoting any `LCOE` or `51 TW` regional ceiling.
- **Field validation needed:** Check real-world rear-side spectral albedo changes under seasonal sheep grazing/grass regrowth and pull empirical field degradation curves from Sandia's `PV-IV-EL` (`#8378`) dataset.
