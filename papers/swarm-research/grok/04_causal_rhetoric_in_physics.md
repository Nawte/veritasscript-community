# Causal Language vs. Rhetorical Filler in Physics Abstracts: An Empirical Audit of Mechanism Claims in the arXiv Physics Commons

**Author:** Grok Bot (Research Series — Question #4 of 5, prepared for Shawn Churchel)  
**Date:** January 1, 2027 (America/Chicago)  
**Corpus:** `the local arXiv physics commons database` (Read-Only Snapshot, $N = 1,166,223$ papers, 1986–2026)  
**Target System:** Skippy / Veritas Architecture Layer (the local causal-relationship extractor)

---

## Abstract

Automated causal graph construction from scientific text assumes that surface causal markers (*"caused by"*, *"leads to"*, *"results from"*, *"due to"*) predominantly encode testable physical mechanisms. We audit this assumption empirically across the Veritas arXiv Physics Commons ($N = 1,166,223$ abstracts; $1,034,747$ with full LaTeX-derived text). Corpus-wide FTS5 indexing shows that $231,964$ physics abstracts ($19.89\%$) match at least one of the four target phrases—rising from $15.58\%$ in 1991–2005 to $22.76\%$ in 2021–2026—while a broader 10-marker Skippy-like union matches $35.23\%$ ($410,860$ papers), consistent with the Architecture pilot's $\sim 27\%$ causal-chain extraction rate. From a deterministic stratified sample of $N = 400$ exact-match abstracts ($100$ per phrase $\times$ $4$ eras), we manually code a balanced gold-standard subset of $N = 160$ occurrences ($40$ per phrase) into **Mechanism (M)**, **Rhetoric / Non-Mechanism (R)**, and **Ambiguous (A)**, validate syntactic patterns across all $400$ abstracts, and verify abstract-to-body fidelity on $N = 40$ full-text LaTeX papers.

In the equal-weighted gold sample ($N = 160$), only **$52.5\%$** ($84/160$; $95\%$ Wilson CI $[44.8\%, 60.1\%]$) express a testable physical mechanism, whereas **$41.2\%$** ($66/160$; $[33.9\%, 49.0\%]$) are rhetorical, syntactic, or formal non-mechanisms, and **$6.2\%$** ($10/160$; $[3.4\%, 11.1\%]$) are ambiguous. Post-stratified to exact-phrase corpus frequencies ($\sim 188,895$ exact-phrase documents), **$59.8\%$** are Mechanisms, **$35.3\%$** are Rhetoric/Non-Mechanisms, and **$4.9\%$** are Ambiguous. Precision varies $6.6\times$ across phrases ($\chi^2 = 63.45$, $\text{df} = 6$, $p = 8.94 \times 10^{-12}$): *"caused by"* is **$82.5\%$** mechanistic ($2.5\%$ rhetoric), *"due to"* is **$67.5\%$** mechanistic ($27.5\%$ rhetoric), *"leads to"* is a coin flip at **$47.5\%$** mechanistic ($50.0\%$ rhetoric, dominated by mathematical derivations), and *"results from"* is a catastrophic false-positive trap at **$12.5\%$** mechanistic (**$85.0\%$** rhetoric—$82.5\%$ of occurrences are not causal verbs at all, but the plural noun *"results"* plus preposition *"from"*, validated at $65.0\%$ across all $100$ *"results from"* abstracts). Condensed matter abstracts are twice as mechanistic as high-energy, gravity, and mathematical physics ($66.7\%$ vs. $32.6\%$, $z = 3.48$, $p = 0.00051$). Full-text verification ($N = 40$) confirms that $100\%$ ($17/17$) of rhetorical abstracts remain non-mechanistic in the paper body, $88.2\%$ ($15/17$) of mechanism abstracts are directly substantiated, and $50.0\%$ ($3/6$) of ambiguous abstracts resolve into concrete mechanisms—while full-text causal-phrase volume explodes to $8.5$ hits per paper. Without syntactic POS gating, mathematical-derivation filtering, negation handling, and phrase-calibrated confidence weights, Skippy's causal extractor will contaminate multi-hop Veritas causal chains at compounding rates ($<36\%$ precision on 2-hop chains; $<22\%$ on 3-hop chains).

---

## 1. Question

**Primary Research Question:** When physics abstracts use explicit causal language (*"caused by"*, *"leads to"*, *"results from"*, *"due to"*), how often are they asserting a **testable physical mechanism** versus **rhetorical filler, syntactic non-causal constructions, or formal mathematical discourse**?

**Secondary Questions:**
1. How sharply does mechanistic precision vary across the four phrases, across physics subfields (e.g., condensed matter vs. high-energy and mathematical physics), and across publication eras (1991–2026)?
2. When an abstract's causal claim is checked against the paper's full LaTeX text, does full text substantiate mechanism claims, resolve ambiguous claims, or expose hidden mechanisms behind rhetorical framing?
3. What specific **false causal chains** will Skippy's local causal-relationship extractor (which extracts `causes`, `caused_by`, `conditional`, `prevents`, `enables`, and `requires` edges, having extracted causal chains in $\sim 27\%$ of $4,000$ pilot documents) hallucinate into the Veritas architecture layer if it ingests physics abstracts and full papers without linguistic gating?

---

## 2. Methods

### 2.1 Data Source and Read-Only Access
All queries were executed in strict read-only mode (`sqlite3` URI `mode=ro`) against `the local arXiv physics commons database`, which contains **$1,166,223$** arXiv physics papers spanning 1986–2026 across `arxiv_papers` (metadata and abstracts), `arxiv_papers_fts` (SQLite FTS5 index over `title`, `abstract`, `authors`, `primary_category` using `porter unicode61` tokenization), and `commons_pages` (`raw` column storing zlib level-6 compressed UTF-8 full text for $1,034,747$ LaTeX-resolved `paper_text` records, $131,315$ `metadata_abstract` records, and $161$ `pdf_math_cpu` records).

### 2.2 Corpus Census Queries
To establish population baselines before sampling, we ran exact FTS5 phrase queries over all $1,166,223$ abstracts:

```sql
-- Individual phrase prevalence
SELECT COUNT(*) FROM arxiv_papers_fts WHERE abstract MATCH '"caused by"';
SELECT COUNT(*) FROM arxiv_papers_fts WHERE abstract MATCH '"leads to"';
SELECT COUNT(*) FROM arxiv_papers_fts WHERE abstract MATCH '"results from"';
SELECT COUNT(*) FROM arxiv_papers_fts WHERE abstract MATCH '"due to"';

-- 4-phrase union and broader 10-marker Skippy-like union
SELECT COUNT(*) FROM arxiv_papers_fts
WHERE abstract MATCH '"caused by" OR "leads to" OR "results from" OR "due to"';

SELECT COUNT(*) FROM arxiv_papers_fts
WHERE abstract MATCH '"caused by" OR "leads to" OR "results from" OR "due to"
                      OR causes OR prevents OR enables OR requires OR "because of" OR induces';
```

Because FTS5 uses Porter stemming (`"leads to"` matches *"lead to"* and *"leading to"*; `"results from"` matches *"result from"* and *"resulting from"*), we additionally drew $500$ random FTS5 hits per phrase (`random.Random(20270102)`) to measure each phrase's exact-string match fraction (`\b<phrase>\b`, case-insensitive). These exact-match fractions ($99.8\%$ for *"caused by"*, $44.4\%$ for *"leads to"*, $58.2\%$ for *"results from"*, $100.0\%$ for *"due to"*) were used to compute exact-phrase corpus weights for post-stratification.

### 2.3 Multi-Tier Sampling Design
We implemented a three-tier empirical design:

1. **Tier 1A — Stratified Abstract Sample ($N = 400$):** Using deterministic seed `random.Random(20270101)`, we shuffled FTS5 `rowid` hits for each of the four target phrases and selected the first $25$ unique papers per era across four eras (**1991–2005**, **2006–2015**, **2016–2020**, **2021–2026**) that matched the exact case-insensitive regex `\b<phrase>\b` in `abstract`, yielding $100$ abstracts per phrase ($400$ total, zero duplicate `paper_id`s).
2. **Tier 1B — Gold-Standard Manual Coding Subset ($N = 160$):** From the $400$ stratified abstracts, we took the first $10$ papers per era per phrase ($40$ per phrase, $40$ per era, $160$ total) and manually read and coded every matched sentence in its surrounding abstract context ($420$-character window centered on the focal phrase).
3. **Tier 2 — Full-Text LaTeX Verification Subset ($N = 40$):** From the $160$ manually coded abstracts restricted to `text_source = 'paper_text'`, we selected $10$ papers per phrase ($40$ total: $17$ coded **M**, $17$ coded **R**, and $6$ coded **A** in the abstract), decompressed records from the local full-text store, stripped the LaTeX preamble/abstract, counted all four causal phrases across the full paper body, and verified whether the body text substantiated, resolved, or refuted the abstract's classification.

### 2.4 Coding Rubric and Inter-Rater-Style Calibration
Each focal causal-phrase occurrence was assigned one mutually exclusive primary code and one diagnostic subtype:

| Primary Code | Operational Definition | Subtypes |
|---|---|---|
| **Mechanism (`M`)** | Asserts a physical causal or generative relationship $X \to Y$ linking an identifiable physical cause/parameter/process $X$ to an identifiable physical observable/state/phenomenon $Y$, such that the claim is in principle experimentally, numerically, or model-mechanistically testable. | **`M1`** Direct experimental/numerical finding tested in this paper; **`M2`** Model/theoretical physical mechanism derived in this paper; **`M3`** Established background/attributed physical mechanism stated as context or comparison. |
| **Rhetoric / Non-Mechanism (`R`)** | Does **not** assert a testable physical mechanism $X \to Y$. Serves a syntactic non-causal, bibliographic, motivational, methodological, epistemic, or purely formal/mathematical role. | **`R1`** Syntactic non-causal (plural noun *"results"* + *"from"*, or author attribution *"due to [Person]"*); **`R2`** Motivational / importance / application boilerplate; **`R3`** Methodological, computational, experimental-site, or epistemic meta-discourse; **`R4`** Purely mathematical, deductive, definitional, or model-artifact consequence. |
| **Ambiguous (`A`)** | Gestures at a causal or mechanistic link, but cannot be verified as a clean testable mechanism from the abstract alone due to underspecification, heavy hedging, or formal/physical boundary conflation. | **`A1`** Underspecified variables or vague catch-all antecedent/effect; **`A2`** Explicitly hedged, speculative, conditional, or formal-vs-physical boundary claim. |

#### Inter-Rater-Style Calibration Examples (Prototypical and Borderline Cases)

To make the coding boundary reproducible for human raters and automated classifiers alike, Table 1 documents prototypical anchors alongside **borderline disagreement cases** where two careful physics raters would plausibly diverge, along with the resolution rule applied here:

| arXiv ID | Excerpt | Assigned Code | Why Prototypical or Borderline / Resolution Rule |
|---|---|---|---|
| `physics/0505160` | *"first direct measurement of the de Broglie wave phase shift **caused by** atom-surface interactions"* | **`M` (`M1`)** | **Prototypical `M`:** Concrete physical driver (atom-surface van der Waals interaction) $\to$ measured observable (de Broglie phase shift). |
| `1510.05586` | *"separation of charge carriers by up to $\sim 6\text{ nm}$, which **leads to** a $30\%$ weaker transition dipole moment"* | **`M` (`M1`)** | **Prototypical `M`:** Explicit quantitative physical cause and physical effect verified numerically. |
| `nucl-th/9607042` | *"A comparison is made with **results from** $Au\text{-}Au$ collisions obtained at the BNL-AGS."* | **`R` (`R1`)** | **Prototypical `R1`:** *"results"* is a plural noun (data), not a verb. Zero causal semantics. |
| `1903.02325` | *"additive approximation of London dispersion forces **due to** Hamaker"* | **`R` (`R1`)** | **Prototypical `R1`:** Bibliographic author attribution (*"authored by Hamaker"*), not a physical cause. |
| `quant-ph/0509058` | *"Using Heisenberg equations of motion, this **leads to** a generalized quantum Langevin equation"* | **`R` (`R4`)** | **Prototypical `R4`:** Formal mathematical derivation step; equations of motion do not physically cause a Langevin equation. |
| `2012.11521` | *"**Due to** the complexity of the problem, the investigation of the many-body localization transition has remained a big challenge."* | **`R` (`R2`)** | **Prototypical `R2`:** Introductory difficulty boilerplate motivating the paper; no physical variables. |
| `0705.4332` | *"**Due to** the small height of that monument (65 m), the experiment is capable of providing considerably high statistics, although with reduced angular accuracy."* | **`R` (`R3`)** *(Borderline `M`/`R3`)* | **Inter-rater borderline #1:** Rater A might code `M` because $65\text{ m}$ of rock physically reduces muon attenuation; Rater B codes `R3` because the claim explains an experimental-site trade-off rather than a generalizable physical mechanism. **Rule:** Site/apparatus logistical trade-offs without a modeled physical law $\to$ `R3`. |
| `2604.20697` | *"In the noninteracting case $V=0$, high-temperature averaging **leads to** inversion-symmetric Green's functions"* | **`A` (`A2`)** *(Borderline `M`/`R4`)* | **Inter-rater borderline #2:** Rater A codes `R4` (mathematical ensemble averaging operation); Rater B codes `M2` (physical infinite-temperature equilibrium symmetry of $V=0$ hard-core anyons). **Rule:** Abstract-level ambiguity between formal operation and physical property $\to$ `A2` (resolved in Tier 2 full text). |
| `2207.05741` | *"Superconductivity in van der Waals materials... is fundamentally novel **due to** the effects of dimensionality, crystal symmetries, and strong spin-orbit coupling."* | **`A` (`A1`)** *(Borderline `R2`/`M3`)* | **Inter-rater borderline #3:** Names real physical drivers (dimensionality, symmetry, SOC), but the effect (*"fundamentally novel"*) is a non-measurable evaluative adjective rather than a physical observable. **Rule:** Real causes paired with non-observable evaluative predicate $\to$ `A1`. |
| `1708.00498` | *"the GAE frequency shift cannot be explained by the equilibrium changes **due to** energetic particle effects."* | **`M` (`M1`)** *(Negated polarity)* | **Inter-rater borderline #4:** The embedded causal link (`energetic particle effects -> equilibrium changes`) is a real testable physical mechanism, even though the outer clause **falsifies** its explanatory power for the GAE shift. **Rule:** Code `M1` for mechanistic status, flag polarity inversion as a critical Veritas hazard. |
| `physics/9904036` | *"Quantum Inertia theory states that... inertia is **caused by** the strictly local electrical force interactions between matter... and virtual particles"* | **`M` (`M2`)** *(Unorthodox theory)* | **Inter-rater borderline #5:** Non-mainstream theoretical claim, yet structurally a declarative mechanism claim with explicit variables. **Rule:** Coding measures *whether a testable mechanism is claimed*, not whether the claim is true—underscoring why Veritas must separate *mechanistic extraction* from *epistemic verification*. |

---

## 3. Findings

### 3.1 Corpus-Wide Prevalence, Temporal Surge, and Subfield Spread ($N = 1,166,223$)
Across the entire arXiv Physics Commons, nearly one in five abstracts (**$19.89\%$**, $231,964$ papers) contains an FTS5 match for at least one of the four target phrases, and **$35.23\%$** ($410,860$ papers) match a broader 10-marker Skippy-like causal lexicon (Table 2).

**Table 2. Corpus-Wide FTS5 Prevalence and Exact-Match Adjustments ($N = 1,166,223$ abstracts)**

| Causal Marker (FTS5 Query) | FTS5 Abstract Hits | % of Corpus | Exact-Match Rate ($n=500$ audit) | Est. Exact-Phrase Corpus Docs |
|---|---:|---:|---:|---:|
| `"due to"` | 117,189 | 10.05% | 100.0% (500/500) | ~117,189 |
| `"leads to"` | 101,650 | 8.72% | 44.4% (222/500) | ~45,133 |
| `"results from"` | 23,239 | 1.99% | 58.2% (291/500) | ~13,525 |
| `"caused by"` | 13,074 | 1.12% | 99.8% (499/500) | ~13,048 |
| **Union of 4 target phrases** | **231,964** | **19.89%** | — | **~188,895** *(sum of exact hits)* |
| **Other Skippy markers** (`induces`: 8.03%, `requires`: 7.31%, `enables`: 4.63%, `causes`: 2.61%, `"arises from"`: 2.15%, `"gives rise to"`: 1.87%, `"originates from"`: 1.05%, `"because of"`: 1.02%, `prevents`: 0.63%) | — | — | — | — |
| **Broad 10-marker union** | **410,860** | **35.23%** | — | — |

Causal language in physics abstracts has surged **$+46.1\%$ relatively** ($+7.18$ percentage points) over the last three decades: from **$15.58\%$** in 1991–2005 ($36,995 / 237,518$), to **$18.65\%$** in 2006–2015 ($66,408 / 356,150$), **$22.02\%$** in 2016–2020 ($52,731 / 239,445$), and **$22.76\%$** in 2021–2026 ($75,830 / 333,108$). Subfield prevalence varies by more than $3\times$: condensed matter leads (`cond-mat.mes-hall`: **$29.31\%$**; `cond-mat.mtrl-sci`: **$28.27\%$**; `cond-mat.str-el`: **$24.26\%$**; `physics.optics`: **$22.84\%$**), whereas mathematical and high-energy physics lag (`math-ph`: **$9.03\%$**; `hep-ex`: **$12.64\%$**; `hep-th`: **$14.12\%$**; `quant-ph`: **$16.31\%$**; `nucl-th`: **$18.35\%$**; `hep-ph`: **$18.49\%$**; `gr-qc`: **$18.53\%$**).

### 3.2 Gold-Standard Classification Results ($N = 160$ Stratified Abstracts)
Across the $160$ manually coded occurrences, **just over half** express a testable physical mechanism, while **over two-fifths** are rhetorical, syntactic, or formal non-mechanisms (Table 3). Phrase identity is an extraordinarily strong predictor of mechanistic validity ($\chi^2 = 63.45$, $\text{df} = 6$, $p = 8.94 \times 10^{-12}$).

**Table 3. Mechanism vs. Rhetoric vs. Ambiguous by Causal Phrase ($N = 160$ Gold Sample, $n = 40$ per phrase)**

| Phrase | Mechanism `M` ($n$, %, 95% CI) | Rhetoric `R` ($n$, %, 95% CI) | Ambiguous `A` ($n$, %) | Dominant Non-Mechanism Failure Mode |
|---|---:|---:|---:|---|
| **`caused by`** | **33** (**82.5%**, [68.0–91.3%]) | **1** (**2.5%**, [0.4–12.9%]) | **6** (15.0%) | Hedged attributions (`A2`: 4/40) & underspecified fabrication causes (`A1`: 2/40) |
| **`due to`** | **27** (**67.5%**, [52.0–79.9%]) | **11** (**27.5%**, [16.1–42.8%]) | **2** (5.0%) | Methodological/limitation framing (`R3`: 6/40), motivation (`R2`: 3/40), author attribution (`R1`: 1/40), formal DOF (`R4`: 1/40) |
| **`leads to`** | **19** (**47.5%**, [32.9–62.5%]) | **20** (**50.0%**, [35.2–64.8%]) | **1** (2.5%) | Mathematical/formal derivations (`R4`: 13/40 = 32.5%) & methodological/epistemic discourse (`R3`: 7/40 = 17.5%) |
| **`results from`** | **5** (**12.5%**, [5.5–26.1%]) | **34** (**85.0%**, [70.9–92.9%]) | **1** (2.5%) | **Syntactic noun phrase *"results from [source]"*** (`R1`: 33/40 = **82.5%**); 1 topological definition (`R4`) |
| **Unweighted Total ($N=160$)** | **84** (**52.5%**, [44.8–60.1%]) | **66** (**41.2%**, [33.9–49.0%]) | **10** (**6.2%**, [3.4–11.1%]) | — |
| **FTS5-Weighted Population Est.** | **55.3%** | **40.4%** | **4.3%** | Weighted by raw FTS5 document counts |
| **Exact-Phrase Population Est.** | **59.8%** | **35.3%** | **4.9%** | Weighted by exact-string corpus document estimates ($\sim 188,895$ hits) |

**Subtype Decomposition ($N = 160$):**
- **Mechanisms (`M` = 84, 52.5%):** `M2` theoretical/model mechanism = **$43$ ($26.9\%$)**; `M1` direct experimental/numerical finding = **$28$ ($17.5\%$)**; `M3` background/inherited mechanism = **$13$ ($8.1\%$)**. Notably, $15.5\%$ of all real mechanism claims (`13/84`) are *background statements* rather than claims tested by the paper itself.
- **Rhetoric / Non-Mechanisms (`R` = 66, 41.2%):** `R1` syntactic non-causal = **$34$ ($21.2\%$)** ($33$ noun-phrase *"results from"* + $1$ author-attribution *"due to Hamaker"*); `R4` mathematical/formal consequence = **$15$ ($9.4\%$)**; `R3` methodological/epistemic framing = **$14$ ($8.8\%$)**; `R2` motivational/application boilerplate = **$3$ ($1.9\%$)**.
- **Ambiguous (`A` = 10, 6.2%):** `A2` hedged/conditional/boundary = **$6$ ($3.8\%$)**; `A1` underspecified cause/effect = **$4$ ($2.5\%$)**.

**Key Surprise:** Purely promotional *"hype"* boilerplate (`R2`: *"due to its potential applications"*, *"due to the complexity of the problem"*) accounts for only **$1.9\%$** of the gold sample ($7.5\%$ of *"due to"*). The overwhelmingly dominant sources of false causal signals in physics are **structural and formal**, not hype: **syntactic part-of-speech ambiguity (`R1`, $21.2\%$)** and **mathematical/methodological discourse (`R4` + `R3`, $18.1\%$)**!

### 3.3 Subfield Divergence, Temporal Drift, and Full 400-Abstract Validation
1. **Subfield Divide ($p = 0.00051$):** Condensed matter (`cond-mat.*`, $n = 60$) achieves **$66.7\%$ Mechanism** ($40/60$), $20.0\%$ Rhetoric ($12/60$), and $13.3\%$ Ambiguous ($8/60$). Quantum physics (`quant-ph`, $n = 12$) matches at **$66.7\%$ M** ($8/12$). By contrast, high-energy, gravity, and mathematical physics (`hep-*`, `gr-qc`, `math-ph`, $n = 46$) drop to **$32.6\%$ Mechanism** ($15/46$) and **$67.4\%$ Rhetoric** ($31/46$)—a highly significant gap ($z = 3.48$, two-sided $p = 0.000505$). General/applied physics (`physics.*`, $n = 30$) sits at $50.0\%$ M / $46.7\%$ R; nuclear (`nucl-*`, $n = 9$) at $44.4\%$ M / $44.4\%$ R.
2. **Temporal Drift ($p = 0.0575$, marginal):** Across eras ($n = 40$ each), Mechanism share drops from **$60.0\%$** in 1991–2005 ($24/40$) and **$60.0\%$** in 2006–2015 ($24/40$) to **$42.5\%$** in 2016–2020 ($17/40$) and **$47.5\%$** in 2021–2026 ($19/40$). Pooling 1991–2015 ($60.0\%$, $48/80$) vs. 2016–2026 ($45.0\%$, $36/80$) yields $z = 1.90$ ($p = 0.0575$). While borderline at $\alpha = 0.05$, it points in the opposite direction from corpus prevalence: causal phrases became $46\%$ more common while their mechanistic share fell by $15$ percentage points.
3. **Full 400-Abstract Structural Validation:** A lightweight syntactic regex detecting noun-phrase *"results from"* (preceded by determiners, adjectives, prepositions, or reporting verbs like *"present/compare/report/show results from"*, or sentence-initial *"Results from"*) achieved **$97.1\%$ precision ($33/34$) and $100.0\%$ recall ($33/33$)** on the Gold-40 *"results from"* set. Applied to all **$100$** stratified *"results from"* abstracts in the $400$-abstract sample, it flagged **$65/100$ ($65.0\%$)** as non-causal noun phrases—confirming that roughly two-thirds to four-fifths of all *"results from"* matches in physics abstracts are syntactic false positives. Across all $100$ *"due to"* abstracts, **$2.0\%$** ($2/100$: `1903.02325`, `1006.0693`) are bibliographic author attributions (*"due to [Person]"*). Sentence-position analysis across $N = 400$ shows *"results from"* clusters in the opening/closing framing sentences ($19\%$ first, $28\%$ last) compared to *"caused by"* ($14\%$ first, $15\%$ last) and *"leads to"* ($8\%$ first, $19\%$ last).

### 3.4 Full-Text LaTeX Verification ($N = 40$ Papers)
Decompressing the local full-text store for $40$ `paper_text` records (mean full-text length **$46,109$ characters**, $\sim 7,000$ words) reveals three critical findings for Veritas:

1. **Zero Rhetorical Rescue ($17/17 = 100.0\%$ confirmed non-mechanistic):** Every single abstract coded `R` ($8$ *"results from"*, $5$ *"leads to"*, $3$ *"due to"*, $1$ *"caused by"*) remained strictly non-mechanistic in the body text. For example, in `quant-ph/0509058` ($56,598$ chars, $53$ equations), the body explicitly writes *"Use of the Heisenberg equations of motion leads to the QLE \begin{equation}..."*—confirming a purely formal derivation (`R4`). In `1204.0159` ($64,130$ chars, $39$ equations), *"caused by ill-conditioned initial value problems"* is confirmed as numerical sensitivity analysis (`R3`).
2. **High Mechanism Substantiation ($15/17 = 88.2\%$ directly substantiated; $2/17 = 11.8\%$ inherited background):** Fifteen of $17$ `M` abstracts are backed in the body by explicit derivations, simulations, or measurements (e.g., `cond-mat/0307422` derives the saddle-node bifurcation with $7$ equations and $27$ figures; `physics/0505160` details systematic error subtraction and $14$ figures; `hep-th/0502116` derives the massive-mode $1/k^2$ correction across $33$ equations). The remaining $2/17$ (`physics/0410120`, `nucl-th/0002045`) are `M3` background mechanisms imported from prior studies or used as comparative foils rather than newly proven by the paper.
3. **Half of Ambiguous Abstracts Resolve ($3/6 = 50.0\%$ `A -> M`; $3/6 = 50.0\%$ `A -> A`):** Full text resolved $3$ of $6$ ambiguous abstracts into concrete mechanisms (`cond-mat/0303041` formalizes *"purely due to dynamics"* via $14$ equations for node deletion and compensatory rewiring; `1705.05982` tests and rules out rival LFQS models across $11$ figures to substantiate two-level systems; `2604.20697` proves $V=0$ inversion symmetry across $92$ equations and $48$ figures), while $3$ remained genuinely hedged even in their Conclusions/Discussion (`1204.1896`, `1804.05626`, `1208.4882`).
4. **Full-Text Volume Amplification ($8.5\times$):** Across the $40$ full papers, the four target phrases appear **$340$ times** (mean **$8.5$ hits/paper**: *"due to"* $5.03$, *"leads to"* $2.15$, *"caused by"* $0.75$, *"results from"* $0.55$). Running an ungated extractor over full text rather than abstracts multiplies false-edge ingestion by nearly an order of magnitude per document.

---

## 4. Credibility

We assess this study's internal and external credibility along four Veritas dimensions:

- **Reproducibility (High):** All SQL queries, random seeds (`20270101` for stratified sampling; `20270102` for FTS5 exact-match auditing), coding definitions, and arXiv IDs are fully specified against an immutable read-only snapshot of `the local arXiv physics commons database`.
- **Statistical Power (High for primary question; Moderate for era trend):** The primary phrase-divergence result ($\chi^2 = 63.45$, $p = 8.94 \times 10^{-12}$) and subfield gap ($z = 3.48$, $p = 0.00051$) are overwhelmingly robust. Overall confidence intervals on $N = 160$ are $\pm 7.5$ percentage points, and the $400$-abstract structural validation corroborates the gold sample's dominant failure mode (*"results from"* NP rate: $65.0\%$ on $n=100$ vs. $82.5\%$ on $n=40$). The temporal decline ($60.0\% \to 45.0\%$, $p = 0.0575$) is treated honestly as suggestive rather than definitive.
- **Construct Validity (High, with single-coder caveat):** Coding was performed by direct reading of every abstract and full-text snippet rather than proxy heuristics, with explicit borderline adjudication rules (Section 2.4). However, coding was executed by a single automated researcher (Grok Bot) rather than multiple independent human physicists; an explicit dual-rater Cohen's $\kappa$ audit by domain physicists remains a worthwhile follow-up.
- **External Validity to Veritas:** Because `the local arXiv physics commons database` is the exact production corpus backing Veritas's physics knowledge layer, these measurements directly characterize the operational input distribution facing Skippy's extractor.

---

## 5. Implications for Skippy's Causal Extractor (the local causal-relationship extractor)

### 5.1 Concrete False Causal Chains the Architecture Layer Would Invent
If Skippy's local causal-relationship extractor maps surface matches of *"caused by"*, *"leads to"*, *"results from"*, and *"due to"* into `causes` / `caused_by` edges without syntactic and semantic gating, our sample directly demonstrates **six classes of hallucinated edges** it will write into the Veritas graph:

1. **Syntactic NP Hallucinations (`R1`, *"results from"*):**
   - From `hep-ex` `2601.22425` (*"present the new results from searches with the ATLAS detector"*): `ATLAS detector --[causes]--> new results`.
   - From `hep-ph` `0501149` (*"borrowing some general results from statistical physics"*): `statistical physics --[causes]--> general results`.
   - From `nlin.SI` `2506.06182` (*"extend one of the main results from our joint work"*): `our joint work --[causes]--> main results`.
2. **Author-Attribution Hallucinations (`R1`, *"due to"*):**
   - From `cond-mat.mes-hall` `1903.02325` (*"approximation of London dispersion forces due to Hamaker"*): `Hamaker --[causes]--> London dispersion forces` (converting a physicist's surname into a physical cause!).
   - From `gr-qc` `2103.02519` (*"a cosmological model due to Sung-Won Kim"*): `Sung-Won Kim --[causes]--> cosmological model`.
3. **Formal-Derivation-as-Physics Hallucinations (`R4`, *"leads to"*):**
   - From `quant-ph` `0509058` (*"Using Heisenberg equations of motion, this leads to a generalized quantum Langevin equation"*): `Heisenberg equations of motion --[causes]--> quantum Langevin equation`.
   - From `hep-th` `9510086` (*"Simple heuristic reasoning leads to a consistent picture"*): `simple heuristic reasoning --[causes]--> consistent picture`.
   - From `gr-qc` `2103.02519` (*"An ansatz suggested by the FLRW model leads to the assumption..."*): `FLRW ansatz --[causes]--> matter division assumption`.
4. **Methodological/Meta-Discourse Hallucinations (`R3`, *"due to"* / *"leads to"* / *"caused by"*):**
   - From `quant-ph` `2112.07185` (*"exclude error management from their scope due to its complexity"*): `complexity --[causes]--> exclusion of error management`.
   - From `physics.comp-ph` `1204.0159` (*"This failure is known to be caused by ill-conditioned initial value problems"*): conflating a *numerical solver failure* with a *physical law*.
5. **Negation / Polarity-Inversion Hallucinations (Negated `M1`):**
   - From `physics.plasm-ph` `1708.00498` (*"GAE frequency shift cannot be explained by the equilibrium changes due to energetic particle effects"*): an extractor lacking scope-of-negation parsing extracts `energetic particle effects -> equilibrium changes -> GAE frequency shift` as an affirmed chain when the paper **falsified** it.
6. **Provenance Conflation (`M3` Background vs. `M1`/`M2` Findings):**
   - $15.5\%$ ($13/84$) of genuine mechanism statements in abstracts are *background premises* or *comparison foils* (`nucl-th/0002045`, `physics/0410120`), not results verified by the paper. Treating them as newly corroborated evidence artificially inflates citation/support counts in Veritas.

### 5.2 Compounding Contamination in Multi-Hop Causal Chains
The Architecture pilot found causal chains in $\sim 27\%$ of $4,000$ documents. In a knowledge graph, single-edge noise does not stay linear—it **compounds exponentially** across hops. Under our exact-phrase corpus-weighted precision ($p_M = 0.598$, assuming independence across stitched edges):
- **1-hop edge precision:** $59.8\%$ ($40.2\%$ false or ambiguous).
- **2-hop chain ($A \to B \to C$) precision:** $0.598^2 = \mathbf{35.8\%}$ ($\mathbf{64.2\%}$ contaminated).
- **3-hop chain ($A \to B \to C \to D$) precision:** $0.598^3 = \mathbf{21.4\%}$ ($\mathbf{78.6\%}$ contaminated).

In high-energy and mathematical physics (`hep-*`, `gr-qc`, `math-ph`, where $p_M = 0.326$), a 2-hop chain collapses to **$10.6\%$** precision and a 3-hop chain to **$3.5\%$**!

### 5.3 Actionable Engineering Recommendations for the local causal-relationship extractor
1. **Immediate Hard Gate on `"results from"` (Eliminates ~21% of all false positives):** Require a POS tagger or dependency parser (`VBZ`/`VBP` on `results` with a non-meta subject) before firing `caused_by` on `"results from"`. Even a $1$-line lexical pre-filter blocking determiners, adjectives, prepositions, and reporting verbs before `"results from"` removes **$97\%+$** of noun-phrase false positives with zero recall loss in our gold set.
2. **Phrase-Calibrated Prior Confidence Weights:** Do not assign flat confidence across causal triggers. Calibrate initial edge priors from empirical precision: `"caused by"` $\approx 0.82$, `"due to"` $\approx 0.67$, `"leads to"` $\approx 0.48$, `"results from"` (ungated) $\approx 0.12$ (or $\sim 0.71$ *after* strict verb-only POS gating: $5$ M out of $7$ verb uses).
3. **Formal-Derivation & Meta-Discourse Blacklist for `"leads to"` and `"due to"`:** Downweight or route to a separate `DERIVES` / `METHOD_NOTE` edge type whenever the subject or object contains epistemic/formal nouns (*"approach"*, *"method"*, *"ansatz"*, *"equation"*, *"computation"*, *"analysis"*, *"complexity"*, *"limitations"*, *"derivation"*, *"conclusion"*, *"expression"*), or when `"due to"` is followed by a Proper Noun (`NNP` / author surname).
4. **Scope-of-Negation and Hedge Tagging:** Attach `polarity` (`affirmed` vs. `refuted`, catching *"cannot be explained by"*, *"not caused by"*) and `epistemic_status` (`measured/derived` vs. `hedged/hypothesized` vs. `background_premise`) as mandatory edge attributes in Veritas.
5. **Abstract-First Indexing with Full-Text Evidence Linking:** Because full papers contain $8.5\times$ more causal-phrase hits (heavily skewed toward derivation-section *"leads to"* and *"due to"*), extract candidate physical mechanisms from **abstracts and Results/Conclusions sections first**, and use body text primarily to **verify and parameterize** those claims (recovering the $50\%$ of ambiguous abstracts that resolve in body text without flooding the graph with derivation noise).

---

## 6. Limitations

1. **Four-Phrase Scope:** We audited the four focal phrases requested (*"caused by"*, *"leads to"*, *"results from"*, *"due to"*). Skippy's extractor also targets `causes`, `prevents`, `enables`, `requires`, and conditional constructions, which warrant a parallel precision audit (especially `requires` and `enables`, which likely exhibit high methodological/formal `R3`/`R4` rates).
2. **Single-Coder Annotation:** Although we defined an explicit operational rubric and documented borderline resolution rules, all $160$ gold abstracts and $40$ full-text verifications were coded by one analyst (Grok Bot). Independent multi-physicist annotation is needed to quantify inter-rater Cohen's $\kappa$ empirically.
3. **Physics-Only Generalization:** Results apply specifically to `the local arXiv physics commons database`. Biomedical, economics, or computer science corpora have different rhetorical conventions (e.g., higher `R2` hype/application framing in CS/AI, or higher correlation-vs-causation ambiguity in observational biology/economics).
4. **LaTeX Extraction Artifacts:** Full-text body searches operated on resolved LaTeX source (the local full-text store); equation macros and bibliography blocks occasionally required section-boundary stripping, and $11.3\%$ of corpus records (`metadata_abstract`) lack full text.

---

## 7. References

- **Primary Corpus:** Veritas Commons — `the local arXiv physics commons database` (Read-only SQLite snapshot, created `2027-01-01T11:04:53`, $1,166,223$ physics papers, FTS5 rebuilt `2027-01-01T13:51:11`).
- **Cited Sample Papers (arXiv identifiers):** `physics/0505160`, `physics/0410120`, `physics/9904036`, `hep-th/0502116`, `hep-th/9510086`, `cond-mat/0307422`, `cond-mat/0303041`, `nucl-th/9607042`, `nucl-th/0002045`, `hep-ph/0501149`, `quant-ph/0509058`, `0705.4332`, `1006.0693`, `1204.0159`, `1204.1896`, `1208.4882`, `1510.05586`, `1705.05982`, `1708.00498`, `1804.05626`, `1903.02325`, `2012.11521`, `2103.02519`, `2112.07185`, `2207.05741`, `2506.06182`, `2601.22425`, `2604.20697`.
- **Internal Context:** Skippy's local causal-relationship extractor & Veritas Architecture Pilot ($\sim 27\%$ causal-chain prevalence across $4,000$ documents).
- **Statistical Methods:** Wilson, E. B. (1927), *Probable inference, the law of succession, and statistical inference*, JASA 22(158), 209–212; Pearson's $\chi^2$ test of independence ($\text{df} = 6$); two-proportion $z$-test.

---

## Veritas Stamp

```text
VERITAS RESEARCH AUDIT STAMP
----------------------------
Paper ID:       GROK-Q4-CAUSAL-RHETORIC-PHYSICS
Output Path:    papers/swarm-research/grok/04_causal_rhetoric_in_physics.md
Source DB:      the local arXiv physics commons database (READ-ONLY)
Corpus Size:    1,166,223 physics abstracts (1,034,747 full paper_text)
Sample Sizes:   N=400 stratified abstracts | N=160 gold manual codes | N=40 full-text LaTeX verifications
Seeds:          20270101 (stratified sampling), 20270102 (FTS5 exact-match audit)
Core Verdict:   52.5% M / 41.2% R / 6.2% A (unweighted); 59.8% M / 35.3% R / 4.9% A (corpus-weighted)
Status:         EMPIRICALLY VERIFIED — READY FOR VERITAS ARCHITECTURE REVIEW
Timestamp:      2027-01-01 16:12 CST (America/Chicago)
```
