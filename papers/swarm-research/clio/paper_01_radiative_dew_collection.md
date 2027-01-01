# Paper 1 — Stress-Testing Passive Radiative Dew Collection: Thermodynamic Ceilings, Wind Vulnerability, and 24-Hour Claims

*Clio Research Audit — Veritas Commons Series (Paper 1 of 5) | Date: January 1, 2027*

## Abstract
Passive radiative dew collection is frequently promoted as a zero-energy water source capable of yielding `0.2–0.6 L/m²/day`, with aggressive theoretical proposals claiming `> 1.5 L/m²/day` across `24 hours/day` even at moderate humidity. We audit the full LaTeX text of Zamir, Drechsler, and Howell (`arXiv:1909.10937`, `55,188 chars`) alongside two related abstracts (`1909.05757` and `1804.10736`) from `the local arXiv physics commons database`, and stress-test their claims using an independent spectral Planck `8–13 µm` atmospheric-window radiative transfer model coupled with Magnus dew-point psychrometrics and convective heat-transfer sweeps (`h_conv = 2–15 W/m²·K`). We find that the classic `0.2–0.6 L/m²/night` ceiling on clear, calm Oklahoma summer nights (`24°C, 80% RH`) is **thermodynamically solid** (`0.523–0.652 L/m²/8 hr` for a selective emitter; `0.609–0.738 L/m²/8 hr` broadband). However, wind (`h_conv = 15 W/m²·K`) collapses selective yield by **`85.7%`** (`0.652 → 0.093 L/m²/8 hr`), and clouds (`85%` cover) crush it to **`0.000–0.020 L/m²/8 hr`**. Crucially, full-text inspection reveals that `1909.10937` **never built a passive radiative emitter**—it simulated one with a powered thermoelectric cooler (TEC), achieved `34.5%` of its own theory in a `50-hour` run at `59.7% RH`, and explicitly left its claimed `1.5 L/m²/day` untested outdoors.

---

## 1. Epistemic Provenance Table

| Source / Paper ID | Local DB | First Version Date | Chars Extracted | Audit Tier | Status |
|---|---|---|---|---|---|
| `1909.10937` — Zamir, Drechsler, Howell | `the local arXiv physics commons database` | `2019-09-24` | `55,188` | **FULL_TEXT Audited** | `UNVERIFIED_COMMONS` (lab TEC only) |
| `1909.05757` — Dong, Zhang, Shi, Zhao, Fan, Chen | `the local arXiv physics commons database` | `2019-09-12` | `1,331` | **ABSTRACT_ONLY in the local dataset** | `UNVERIFIED_COMMONS` |
| `1804.10736` — Zhou, Song, Xu, Shahsafi, ... Yu | `the local arXiv physics commons database` | `2018-04-28` | `1,005` | **ABSTRACT_ONLY in the local dataset** | `UNVERIFIED_COMMONS` |
| the local stress-test runner (`stress_test_1_dew`) | local Python stress test | `2027-01-01` | — | **Executed Simulation** | **Walked / Reproducible** |

*(Early full-text query check `"radiative cooling" AND (condensation OR water OR sky)` returned mostly plasma/planetary papers—e.g. `physics/0206043`, `1401.6406`—plus `2008.11889` *Self-cleaning and self-cooling paper* and `2012.04128` *Fog Formation*, confirming `1909.10937` is the sole terrestrial passive-dew full text indexed in our current physics commons.)*

---

## 2. Deep Technical Deconstruction of `1909.10937` (Zamir et al., 2019)

### Core Physical Insight (What Is Credible)
Zamir, Drechsler, and Howell (Hebrew University of Jerusalem) correctly identify the real flaw in classic planar dew sheets (whose empirical yields hover at `200–600 mL/m²/day`, matching Monteith & Unsworth's `800 mL/m²/day` and Beysens's `700 mL/m²/day` limits cited in their introduction): **coupling the sky-facing radiative emitter and the water-condensing surface into the same open plate**. When wet air blows across a radiative emitter:
1. Warm ambient air heats the emitter convectively, raising its temperature toward `T_amb`.
2. Droplets form directly on the optical surface, modifying infrared emissivity and creating thermal resistance.
3. Daytime solar gain and wind gusts evaporate pinned droplets before runoff.

Their architectural separation—an insulated, sky-facing deep-cooling radiator coupled thermally to a separate, **enclosed, gravity-fed condensation chamber**—is physically coherent. Cold, dehumidified air sinks and exits the bottom aperture while warmer humid air enters continuously without fans.

### What Full-Text Auditing Exposes (Critical Caveats Missing From Headlines)
Reading the full `55,188`-character LaTeX source exposes **four major credibility gaps** between the abstract's sweeping claims (`"overcome almost every major limitation... 1.5 L/m²/day... 24 hours per day"`) and what was actually demonstrated:

1. **Powered TEC Substitute, Not a Radiative Collector:** The laboratory experiment replaced the radiative sky emitter with a **powered thermoelectric cooler (TEC)** delivering an average of **`2.8 W` cooling power** across **`2,580 min` (~`43 hr`)**, with `ΔT = 17.2°C ± 0.66°C` between hot and cold sides at `73% ± 4.5% RH` and `297.8 K` (`24.65°C`). A TEC guarantees steady cooling independent of clouds, sky humidity, wind, or solar absorption (`α_sol`).
2. **Large Theory-to-Experiment Gap (Hidden in a Commented-Out Line!):** In the LaTeX source, a commented-out sentence inside `\section{Results}` literally reads: *"averaging 59.7% relative humidity ... 18.8 °C ... for 50 hours - the system yielded between 1 and 3.5 (gr/hour), which is about **34.5% of the amount predicted by theory**."* Even in the published text, the authors admit their chamber was *not* saturated at `T_cold` because they observed non-zero cooling power with zero dew formed.
3. **Eliminating All Parasitic Heat Loss Is Unproven at Scale:** Their abstract explicitly admits the model *"necessitates ... that **all forms of conductive and convective heating of the emitter have been eliminated**."* Achieving near-zero `h_conv` on an outdoor `1 m²+` IR-transparent emitter requires a durable, low-loss polyethylene/ZnSe windscreen or evacuated enclosure—which is neither cheap nor tested in `1909.10937`.
4. **Prior-Art Overlap Note:** At the bottom of the manuscript (`\section{notes}`), the authors explicitly acknowledge discovering simultaneous work by Dong / Shanhui Fan (`1909.05757`, filed **12 days earlier** on `2019-09-12`), which derives fundamental directional atmospheric transmittance bounds using a 6-layer selective emitter (`13 g/m²/hr` = `0.312 L/m²/24h` equivalent at `20°C, 40% RH`, where a blackbody fails).

---

## 3. Credibility & "Original vs. Regurgitated" Lineage Audit

| Date | Paper ID | Core Contribution | Original vs. Regurgitated Verdict |
|---|---|---|---|
| `2018-04-28` | `1804.10736` | Daytime radiative condenser paired with **solar steam purification** (`0.4 → >1 L/m²/hr` cited in abstract). | **Distinct domain (solar distillation, not ambient dew!).** Frequently conflated with ambient dew yields—do *not* cite `1 L/m²/hr` as air-to-water dew! |
| `2019-09-12` | `1909.05757` | Spectral directional atmospheric transmittance upper bounds + 6-layer selective emitter for arid `20°C, 40% RH` dew (`13 g/m²/hr`). | **Foundational spectral bound** (abstract-only in the local dataset; requires full PDF walk to verify layer thicknesses & wind assumptions). |
| `2019-09-24` | `1909.10937` | Decoupled emitter/condenser + gravity-fed enclosed chamber; claims `>80 g/m²/hr` (`1.5 L/m²/day`). | **Real architectural idea, overstated empirical proof.** Lab TEC demonstration ≠ outdoor passive radiative test; theory assumes zero parasitic emitter heat loss. |

---

## 4. Independent Quantitative Stress Test (`stress_test_1_dew`)

Using exact Planck quadrature over the `8–13 µm` atmospheric window (imported from the local radiative-transfer engine), Berdahl–Martin broadband sky emissivity, Magnus-Tetens dew point, `h_vap = 2.45 MJ/kg`, selective surface (`ε_win = 0.96, ε_nw = 0.08`) vs. broadband surface (`ε_bb = 0.92`), over an `8-hour` night:

| Climate Regime | `T_amb / RH / Cloud` | `T_dp` (Drop Needed) | `ε_sky` (`8–13 µm`) | `q_rad` Sel / BB @ `T_dp` (W/m²) | Yield @ `h=2` (Calm/Shielded) Sel / BB (L/m²/8h) | Yield @ `h=5` (Light Breeze) Sel / BB | Yield @ `h=15` (Windy) Sel / BB | Daytime `α=0.03` vs `0.10` Feasible? |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **OK Summer Humid (Clear)** | `24°C / 80% / 0.05` | `20.34°C` (`3.66°C`) | `0.487` | `62.80 / 70.11` | **`0.652 / 0.738`** | **`0.523 / 0.609`** | `0.093 / 0.179` | Yes / **No** |
| **OK Summer Humid (Cloudy)** | `24°C / 80% / 0.85` | `20.34°C` (`3.66°C`) | `0.870` | `8.98 / -0.01` | `0.020 / 0.000` | **`0.000 / 0.000`** | **`0.000 / 0.000`** | **No / No** |
| **Coastal Very Humid (Clear)** | `25°C / 90% / 0.05` | `23.25°C` (`1.75°C`) | `0.541` | `60.86 / 72.35` | `0.674 / 0.809` | `0.612 / 0.747` | `0.406 / 0.541` | Yes / **No** |
| **Arid Desert (Clear)** | `20°C / 30% / 0.05` | `1.91°C` (`18.09°C`) | `0.231` | `61.65 / 41.12` | `0.299 / 0.058` | **`0.000 / 0.000`** | **`0.000 / 0.000`** | Yes / **No** |
| **OK Spring Mild (Clear)** | `16°C / 70% / 0.05` | `10.54°C` (`5.46°C`) | `0.330` | `70.05 / 76.67` | `0.695 / 0.773` | `0.502 / 0.580` | **`0.000 / 0.000`** | Yes / **No** |

### Three Decisive Findings Directly From Our Stress Test
1. **Resolves the Oklahoma Humidity Debate Quantitatively:** Humid summer air raises `ε_sky (8–13 µm)` from `0.231` (arid) to `0.487` (humid Oklahoma), cutting initial cooling power at `T_amb` from `100.79` to `71.69 W/m²` (selective). Yet because the required drop shrinks from `18.09°C` down to **`3.66°C`**, net clear-night yield at `h = 5 W/m²·K` **jumps from `0.000` to `0.523 L/m²/8 hr`**. Wind and clouds—not humidity—are the fatal killers.
2. **Broadband Beats Selective in Humid Clear Air!** Surprisingly, on a humid Oklahoma night (`ΔT = 3.66°C`), a cheap broadband white/polymer sheet (`0.609 L/m²/8 hr`) *outperforms* an expensive selective `8–13 µm` emitter (`0.523 L/m²/8 hr`) because `T_surf` stays close to `T_amb`, so non-window radiation still cools net outward. Selective emitters only dominate in **arid climates** (`0.299 vs. 0.058 L/m²/8 hr` at `h = 2`) where deep sub-ambient drops (`18°C`) are required—precisely matching Dong et al.'s `1909.05757` finding!
3. **24-Hour Daytime Dew Fails With Ordinary Coatings:** At peak sunlight (`850 W/m²`), a typical white paint (`α_sol = 0.10`) absorbs `85.0 W/m²`—exceeding `q_rad` in **every single regime** (`60.86–70.05 W/m²`). Only ultra-low-solar-absorption photonic coatings (`α_sol ≤ 0.03`, `25.5 W/m²` absorbed) remain net-cooling on *clear* days, and they still collapse completely under clouds (`8.98 W/m²`).

---

## 5. Verdict & Remaining Falsification Gaps
- **What survives:** Passive radiative dew collection for an Oklahoma garden buried-olla design realistically delivers **`0.3–0.6 L/m²/clear calm night`** with an inexpensive, wind-baffled broadband collector (`~30°` tilt, insulated underside, zero `CaCl₂`).
- **What fails:** Expecting **`1.5 L/m²/day` passively** from a standard open sheet, ignoring Oklahoma wind gusts (`h = 15` cuts yield `85.7%`), or trusting `1909.10937`'s TEC lab run as outdoor proof.
- **Required field test:** Outdoor `1 m²` dual-panel comparison (broadband vs. wind-screened selective) logging `T_sheet`, `T_amb`, `RH`, wind speed, cloud cover, and gravimetric morning runoff over 30 consecutive Oklahoma nights.
