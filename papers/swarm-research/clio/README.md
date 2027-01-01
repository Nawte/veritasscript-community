# Veritas Commons Local Research Dossier (Jan 1, 2027)

*Prepared by Clio using strictly read-only queries (`?mode=ro`, `PRAGMA query_only=ON`) against the local Veritas commons dataset (the local commons loadout notes, the local Python interpreter). Zero web-search tokens were used.*

## Purpose
This dossier moves beyond title lookups into **full-text auditing, chronological lineage/rebrand checks, and independent Python quantitative stress tests** across five cross-domain questions. Every cited paper is explicitly tagged as either:
- **FULL_TEXT Audited** — decompressed directly from the local full-text store (zlib UTF-8 LaTeX) and examined for methods, equations, results, limitations, and citations.
- **RAW_DB_TABLE Audited** — SQL aggregation and exact statistics computed directly over raw database records (the local genomics commons database / the local government commons database).
- **ABSTRACT_ONLY in the local dataset** — only the abstract/metadata exists in the local dataset (`body_chars < 3,500`); treated strictly as unwalked summary context.

All external literature claims remain tagged `UNVERIFIED_COMMONS` unless independently verified by our executed Python stress-test calculations or physical experiment.

## Papers & Credibility Verdicts

| # | Paper | Primary DBs | Audited Sources | Sharpest Stress-Test Catch | Overall Verdict |
|---|---|---|---|---|---|
| 1 | [paper_01_radiative_dew_collection.md](paper_01_radiative_dew_collection.md) | the local arXiv physics commons database | 1 FULL_TEXT (`1909.10937`), 2 ABSTRACT_ONLY (`1909.05757`, `1804.10736`), Planck `8–13 µm` model | `1909.10937` simulates its "passive radiative emitter" with a **powered thermoelectric cooler (TEC)** in a lab (`34.5%` efficiency in one run) while claiming `1.5 L/m²/day` and `24 hr/day` passive dew. | **Concept credible; 24-hr passive claim unverified & TEC-extrapolated** |
| 2 | [paper_02_graphite_vacuum_vs_superlubricity.md](paper_02_graphite_vacuum_vs_superlubricity.md) | the local arXiv physics commons database | 5 FULL_TEXT (`0704.0338`, `1107.1422`, `1503.04081`, `1610.04864`, `2306.00205`), 1 ABSTRACT_ONLY (`1805.01420`) | `2306.00205` (Tosatti et al.) exposes empirical simulation damping parameters inflated **`20×–90×`** (`1–4.5 ps⁻¹` vs. derived `0.05 ps⁻¹`) and proves moiré friction vanishes at `1 µm/s`—so real friction comes from **edges/defects**. | **High credibility; reconciles macro vacuum seizure vs. nanoscale SSL** |
| 3 | [paper_03_autoformalization_paradox.md](paper_03_autoformalization_paradox.md) | the local arXiv computer science commons database | 6 FULL_TEXT (`1912.02636`, `2205.12615`, `2410.10135`, `2506.10558`, `2508.18914`, `2511.11829`) | **Smokings-gun catches in 3 papers:** `2410.10135` *commented out* its entire `\section{Limitations}` in LaTeX; `2508.18914` reports `pass@8` specificity collapsing to **`16.25%`** on ProofNet; `2511.11829` proves equivalence on 2 manual toy seatbelt examples! | **Lineage real; automated alignment claims fragile & over-generalized** |
| 4 | [paper_04_tcga_paad_tp53_comutation.md](paper_04_tcga_paad_tp53_comutation.md) | the local genomics commons database, the local arXiv biology commons database | RAW_DB (`30,241` rows / `149` TCGA-PAAD cases) + 1 FULL_TEXT (`2602.19295`) | **Hypermutator skew caught:** **1 single case** accounts for **`20,062` of `30,241` mutation rows (`66.3%`!)** while cohort median is `63`. Naive per-row stats are catastrophically distorted unless deduplicated per case! | **Raw cohort high quality; case-level Fisher tests mandatory** |
| 5 | [paper_05_vertical_bifacial_agrivoltaics.md](paper_05_vertical_bifacial_agrivoltaics.md) | the local arXiv physics commons database, the local arXiv electrical engineering commons database, the local government commons database | 5 FULL_TEXT (`1704.08630`, `1910.01076`, `2211.00331`, `2603.22554`, `2607.10040`), 2 ABSTRACT_ONLY (`2509.26396`, `2412.07891`), 2 NREL/Sandia `gov` pages | **Foundational vs. incremental + omitted physics:** `1704.08630` (Purdue 2017) is the real ancestor; `1910.01076` & `2211.00331` extend it regionally, while `2607.10040` leaves `\lipsum[5]` placeholder appendices & misses strict export guarantees under clouds. **All five omit 150 mph structural wind-load foundations.** | **Strong physics lineage; wind-load & SOCP-relaxation gaps exposed** |

## Reproduction Artifacts
- Audit & stress-test runner: the local stress-test runner (not published in this repository)
- Raw verified JSON outputs: the local stress-test output (not published in this repository)

The original local re-run command is omitted here because it named a machine-specific interpreter and path. The published papers keep the reported numbers, citations, and arXiv IDs.

*(No medical records or veteran PII exist in any output; TCGA-PAAD is de-identified public research data.)*
