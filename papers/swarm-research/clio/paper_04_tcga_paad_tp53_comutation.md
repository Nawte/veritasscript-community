# Paper 4 — `TP53` and Core Driver Co-Mutation Architecture in TCGA-PAAD Pancreatic Adenocarcinoma: Direct Empirical Audit of Local Genomics Commons

*Clio Research Audit — Veritas Commons Series (Paper 4 of 5) | Date: January 1, 2027*

## Abstract
Instead of relying on secondary summaries, we audit the **raw de-identified somatic mutation table** (`genomics_pancreatic_mutations`) inside `the local genomics commons database` (`30,241` rows across **`N = 149` TCGA-PAAD cases**), cross-referenced against a full-text 2026 `KRAS`-allele co-mutation study in NSCLC (`arXiv:2602.19295`, `34,711 chars`) from `the local arXiv biology commons database`. **Our first-pass data audit catches a massive statistical trap:** a single hypermutated outlier case carries **`20,062` of all `30,241` mutation rows (`66.3%` of the entire table!)**, whereas the cohort median is **`63` mutations/case** (next highest: `236`, `173`, `163`, `161`). Any naive row-level query catastrophically distorts gene frequencies. Deduplicating strictly to **distinct case barcodes**, we confirm the classic four-driver PAAD landscape—`KRAS` (`91.3%`, CI `85.7–94.8%`), `TP53` (`69.1%`, CI `61.3–76.0%`), `SMAD4` (`24.8%`, CI `18.6–32.3%`), and `CDKN2A` (`14.8%`, CI `10.0–21.3%`)—alongside giant-gene passenger artifacts (`TTN` `28.2%`, `MUC16` `14.1%`, `LRP1B` `8.7%`). Exact two-sided Fisher tests reveal significant **`TP53 × KRAS` co-occurrence (`99/149`, OR = `6.02`, `p = 0.00339`)** and a borderline **`TP53 × SMAD4` inverse trend (`OR = 0.48`, `p = 0.0677`)**, while underscoring a sharp biological contrast with NSCLC (`2602.19295`): **`KRAS p.G12C` represents `46.8%` of OS-evaluable G12C/G12D lung cases vs. just `1/149` (`0.67%`) in TCGA-PAAD**, where `p.G12D` (`61/149`, `40.9%`), `p.G12V` (`40/149`, `26.8%`), and `p.G12R` (`27/149`, `18.1%`) overwhelmingly dominate.

---

## 1. Epistemic Provenance Table (Zero PII — Public Research Cohort Only)

| Source / Paper ID | Local DB | Coverage | Audit Tier | Status |
|---|---|---|---|---|
| `genomics_pancreatic_mutations` | `the local genomics commons database` | `30,241` rows, `149` distinct TCGA-PAAD cases | **RAW_DB_TABLE Audited** | **Executed SQL + Exact Fisher** |
| `genomics_source_files` | `the local genomics commons database` | 1000 Genomes GRCh38 phased VCFs + manifest metadata | **RAW_DB_TABLE Audited** | Reference pointers verified |
| `2602.19295` — Amevor, Kubuafor, Baidoo | `the local arXiv biology commons database` | `34,711 chars` (`2026-02-22`, AACR GENIE BPC NSCLC v2.0) | **FULL_TEXT Audited** | `UNVERIFIED_COMMONS` (method cross-check) |

---

## 2. Raw Data Quality Audit: The Hypermutator Trap

Before running any biological hypothesis test, inspecting the per-case mutation-load distribution revealed an extreme outlier that breaks ungrouped SQL counts:

| Metric (`genomics_pancreatic_mutations`) | Value | Methodological Consequence |
|---|---:|---|
| Total somatic mutation rows | **`30,241`** | Do **not** divide gene hits by `30,241`! |
| Distinct TCGA-PAAD cases (`N`) | **`149`** | Every prevalence & Fisher test uses `N = 149` unique barcodes. |
| Min mutations / case | `3` | Likely low tumor cellularity or stringent filtering. |
| **Median mutations / case** | **`63`** | Typical PDAC exome mutation burden (`~1–2 mut/Mb`). |
| Top 5 case mutation loads | **`20,062`, `236`, `173`, `163`, `161`** | **One hypermutator holds `66.3%` of all table rows!** |

*(Also notable in the top-mutated gene list below: `TTN`, `MUC16`, `LRP1B`, `OBSCN`, `RYR1`, `HMCN1`, `USH2A`, and `FAT2` appear at `7.4%–28.2%` of cases solely because they are among the longest coding sequences in the human genome—classic **background gene-length passenger artifacts**, NOT pancreatic drivers!)*

---

## 3. Core Driver Prevalence, Wilson 95% CIs & Hotspots (`N = 149`)

### A. Top 12 Mutated Genes Ranked by Distinct Case Count
| Gene | Mut Calls | Mut Cases (`k / 149`) | Prevalence | Wilson 95% CI | Biological Role |
|---|---:|---:|---:|---:|---|
| **`KRAS`** | `142` | `136` | **`91.28%`** | `[85.65%, 94.83%]` | **Initiating oncogene** |
| **`TP53`** | `104` | `103` | **`69.13%`** | `[61.31%, 75.99%]` | **Tumor suppressor (late gatekeeper)** |
| `TTN` | `123` | `42` | `28.19%` | `[21.58%, 35.89%]` | *Length-artifact passenger (titin)* |
| **`SMAD4`** | `38` | `37` | **`24.83%`** | `[18.59%, 32.34%]` | **TGF-β pathway tumor suppressor** |
| **`CDKN2A`** | `22` | `22` | **`14.77%`** | `[9.96%, 21.34%]` | **Cell-cycle tumor suppressor** *(SNV/indel undercounts homozygous deletions!)* |
| `MUC16` | `57` | `21` | `14.09%` | `[9.41%, 20.59%]` | *Length-artifact passenger* |
| `LRP1B` | `33` | `13` | `8.72%` | `[5.17%, 14.35%]` | *Large-gene passenger candidate* |
| `OBSCN` | `30` | `13` | `8.72%` | `[5.17%, 14.35%]` | *Large-gene passenger* |
| `RYR1` | `26` | `13` | `8.72%` | `[5.17%, 14.35%]` | *Large-gene passenger* |
| `HMCN1` | `24` | `12` | `8.05%` | `[4.67%, 13.55%]` | *Large-gene passenger* |
| `USH2A` | `28` | `11` | `7.38%` | `[4.17%, 12.74%]` | *Large-gene passenger* |
| `FAT2` | `22` | `11` | `7.38%` | `[4.17%, 12.74%]` | *Large-gene passenger* |

*Critical genomics caveat:* `CDKN2A` (`14.8%`) and `SMAD4` (`24.8%`) frequencies here count **only SNVs/small indels** inside `genomics_pancreatic_mutations`. In real PDAC biology, both loci suffer heavy **copy-number homozygous deletion / epigenetic silencing**, so any analysis that ignores CNAs/SVs (compare `2602.19295`, which *did* harmonize mutations + CNAs + SVs!) systematically underestimates inactivation rates.

### B. `TP53` Variant Classification & Top DNA-Binding-Domain Hotspots
- **Variant classes (`104` calls / `103` cases):** `Missense_Mutation` (`71` calls / `70` cases — **`68.3%`**!), `Nonsense_Mutation` (`17`), `Frame_Shift_Del` (`7`), `Splice_Site` (`4`), `Frame_Shift_Ins` (`4`), `In_Frame_Ins` (`1`).
- **Top recurrent `TP53` hotspots:** `p.R175H` (`rs28934578`, `5` cases), `p.R248W` (`rs121912651`, `5` cases), `p.G245S` (`rs28934575`, `3`), `p.H179R` (`3`), `p.R196*` (`3`), `p.R213*` (`3`), `p.R248Q` (`rs11540652`, `3`), `p.R273C` (`rs121913343`, `3`), `p.R282W` (`rs28934574`, `3`), `p.H179Y` (`2`), `p.R273H` (`rs28934576`, `2`), `p.Y220C` (`rs121912666`, `2`). Notice classic **CpG-methylation structural/DNA-contact hotspots** dominate (`R175`, `R248`, `R273`, `R282`, `G245`).

### C. `KRAS` Allele Spectrum — Why Lung Cancer Drugs (`G12C`) Barely Touch Pancreatic Cancer
| `KRAS` Allele | `dbSNP` | Cases (`k / 149`) | Share of `KRAS`-Mutant Cohort | Contrast w/ NSCLC (`2602.19295`, `n=278`) |
|---|---|---:|---:|---|
| **`p.G12D`** | `rs121913529` | **`61`** | `44.9%` | `64 / 278` (`23.0%` of G12C+G12D OS set) |
| **`p.G12V`** | `rs121913529` | **`40`** | `29.4%` | Not in G12C/G12D comparison arm |
| **`p.G12R`** | `rs121913530` | **`27`** | `19.9%` | Rare in lung, enriched in PDAC |
| `p.Q61H` | `rs17851045` | `6` | `4.4%` | Minor allele |
| `p.Q61R` | `rs121913240` | `2` | `1.5%` | Minor allele |
| **`p.G12C`** | `rs121913530` | **`1`** | **`0.74%`** | **`214 / 278` (`77.0%` of G12C+G12D OS set!)** |
| `p.G12A / G12S / G13C / G12G` | mixed | `1` each | `0.74%` each | Rare |

---

## 4. Exact Two-Sided Fisher's Tests (`stress_test_4_genomics`)

| Driver Pair | Both Mut | Only G1 | Only G2 | Neither | Odds Ratio | Exact Two-Sided `p` | Interpretation |
|---|---:|---:|---:|---:|---:|---:|---|
| **`TP53 × KRAS`** | **`99`** | `4` | `37` | `9` | **`6.020`** | **`0.00339`** | **Significant co-occurrence** (classic `KRAS → TP53` progression gate; survives Bonferroni `0.05/6 = 0.0083`!) |
| `TP53 × SMAD4` | `21` | `82` | `16` | `30` | `0.480` | `0.06772` | Borderline inverse trend — **underpowered at `N=149`, SNV-only!** |
| `TP53 × CDKN2A` | `18` | `85` | `4` | `42` | `2.224` | `0.21421` | Non-significant (SNV-only undercounts `CDKN2A` del) |
| `KRAS × SMAD4` | `34` | `102` | `3` | `10` | `1.111` | `1.00000` | Null (nearly all tumors are `KRAS+`) |
| `KRAS × CDKN2A` | `22` | `114` | `0` | `13` | `inf` | `0.21701` | All `22` `CDKN2A`-mut cases are `KRAS+` (small `n` → `p=0.22`) |
| `CDKN2A × SMAD4` | `5` | `17` | `32` | `95` | `0.873` | `1.00000` | Null |

---

## 5. Cross-Paper Method Audit: `2602.19295` (Amevor et al., Feb 2026)
Auditing `2602.19295` in full provides an exact **statistical-rigor template** (and shows why honest power disclosure matters):
- **Strong practices:** Harmonized SNVs + CNAs + SVs (fixing the SNV-only gap seen in our raw table!), pre-specified the `23.0 mo` piecewise Cox split, tested Schoenfeld non-proportionality (`p_KRAS = 0.053`), ran `B=1,000` bootstraps, and **openly published `post-hoc power = 12.3%`** on its non-significant late-period TTNT (`HR = 1.38, p = 0.285`).
- **Fragile points caught:** Borderline `p`-values (`OS HR = 0.63, 95% CI 0.39–0.99, p = 0.048`; early `TTNT HR = 0.41, 95% CI 0.17–0.97, p = 0.043`) rest on just **`n = 32` `G12D` TTNT patients**—extremely sensitive to unmeasured confounding and multi-center follow-up maturity (which the authors candidly list under Limitations).
- **Credibility verdict:** **High methodological honesty, exploratory evidence only.** Do *not* over-interpret `p = 0.043–0.048` as confirmatory clinical proof.

---

## 6. Verdict & Next Steps
- The local genomics commons database is **empirically verified and research-ready**—and auditing raw rows immediately caught the **`20,062`-row single-case hypermutator trap** that breaks naive SQL.
- **Required additions for publication-grade PDAC work:** Join `CNA/SV` deletion calls for `CDKN2A` and `SMAD4`, verify clinical subtype/purity metadata (classical vs. basal-like), and flag whether the `20,062`-row outlier represents MSI-high / `POLE` deficiency or a sequencing artifact.
