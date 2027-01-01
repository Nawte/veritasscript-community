# Can Republished or Repackaged Scientific Discoveries Be Detected from Shared Wording and Chronology Alone?

**Author:** Grok (Veritas Research Series, Question 1 of 5)  
**Prepared for:** Shawn Churchel, Continual Intelligence (Veritas)  
**Date:** January 1, 2027 (America/Chicago, UTC-6)  
**Corpus Audited:** `the local arXiv field commons databases` (11 field databases; 3,148,796 arXiv papers; 2,856,227 full-text records; read-only)

---

## Abstract

Shared wording and publication chronology are the standard inputs to automated duplicate-publication and text-reuse detectors. We stress-test whether those two signals alone can reliably detect republished or repackaged scientific discoveries across the full 3,148,796-paper arXiv commons (`the local arXiv commons dataset`, read-only) and against three landmark prior-art studies (Larivière & Gingras 2010; Citron & Ginsparg 2014/2015; Gienapp et al. 2023 / Webis-STEREO-21) plus two full-text machine-paraphrase benchmarks read from the commons (`arXiv:2210.03568` and `arXiv:2406.16288`). Walking all 374 within-field identical `text_sha256` groups flagged in the commons metadata reveals **zero** cases of disjoint-author full-text plagiarism: 235 groups (62.8%, spanning 12,173+ papers) are withdrawn `%auto-ignore` stubs, 40 groups (10.7%) are LaTeX tarball extraction artifacts where the parser extracted a bundled publisher template or macro file (such as `mtexsis.tex`, `ws-procs`, or `aipproc`) instead of the manuscript, and 99 groups (26.5%) are same-author duplicate deposits, HAL-to-arXiv double-deposits, or version-replacement errors. Conversely, a 200-pair full-text stress test of arXiv's 47,977 `admin note: text overlap` records shows that 81.5% are common-author self-recycling, 15.5% are cited non-common-author overlaps, and 3.0% are uncited non-common-author overlaps—including verified verbatim copying with intact LaTeX citations and commented preamble macros—while 16.5% exhibit inverted chronology ($t_B < t_A$) because later `v2`/`v3` replacements overwrite earlier timestamps. Combined with benchmark evidence showing lexical recall collapses from 0.90 on verbatim copies to 0.10–0.16 under summary, random, or translation obfuscation, we conclude that shared wording and chronology alone can detect exact and near-verbatim copying only after aggressive artifact filtering and version-level timestamping, and cannot reliably detect paraphrased or conceptually repackaged discoveries.

---

## 1. Question

**Can republished or repackaged scientific discoveries be detected from shared wording and chronology alone?**

This question matters directly for Veritas and any Continual Intelligence (CI) system that ingests large scientific corpora. Two distinct operational risks sit on opposite sides of the same coin:

1. **False corroboration (regurgitation risk):** If the same paper or result is republished under multiple identifiers—whether via accidental double-deposit, journal/preprint duplication, salami slicing, or unattributed copying—a naive knowledge system counts one observation as multiple independent confirmations.
2. **False accusation (artifact risk):** If a detector treats identical hashes or high $n$-gram overlap plus publication dates as proof of misconduct or republishing without inspecting full text, ingestion pipelines will misclassify withdrawn stubs, shared LaTeX templates, version-replacement corrections, and legitimate same-author revisions as plagiarism.

To answer the question rigorously, we separate **exact duplicates**, **partial verbatim text reuse**, and **paraphrased or summarized repackaging**, and test both signals—shared wording and chronology—against real full-text records in the Veritas arXiv commons.

---

## 2. Methods

### 2.1 Read-Only Access to the Veritas arXiv Commons

All database queries were executed read-only on the local research machine (`the local arXiv commons dataset`) using SQLite URI mode (`?mode=ro`) with `PRAGMA query_only=ON`. No database was modified, and nothing was written to other local stores.

The audited corpus comprises all 11 field databases imported on January 1, 2027 from `secemp9/arxiv-complete` (arXiv metadata harvested August 30, 2026):

| Field Database | Papers | `paper_text` (Full Text) | `admin note` Text Overlap | Within-Field Identical `text_sha256` Groups |
|---|---:|---:|---:|---:|
| `the local arXiv astronomy commons database` | 341,511 | 325,698 | 1,857 | 29 |
| `the local arXiv biology commons database` | 34,961 | 24,154 | 387 | 3 |
| `the local arXiv chemistry commons database` | 14,859 | 11,031 | 110 | 2 |
| `the local arXiv computer science commons database` | 808,241 | 717,303 | 12,878 | 106 |
| `the local arXiv economics commons database` | 12,587 | 9,542 | 159 | 1 |
| `the local arXiv electrical engineering commons database` | 81,408 | 69,608 | 1,746 | 4 |
| `the local arXiv geology commons database` | 9,732 | 6,270 | 95 | 2 |
| `the local arXiv math commons database` | 600,941 | 586,355 | 16,747 | 68 |
| `the local arXiv physics commons database` | 1,166,223 | 1,034,747 | 12,724 | 135 |
| `the local arXiv quantitative finance commons database` | 13,561 | 11,631 | 353 | 3 |
| `the local arXiv statistics commons database` | 64,772 | 59,888 | 921 | 21 |
| **Total** | **3,148,796** | **2,856,227** | **47,977** | **374** |

Across the 3,148,796 rows in `arxiv_papers`, `text_source` breaks down into 2,856,227 `paper_text` (resolved LaTeX full text), 292,308 `metadata_abstract`, and 261 `pdf_math_cpu`. All commons records are treated as `UNVERIFIED` until walked directly via the decompressed local full-text store.

### 2.2 Exact SQL Queries Used

Four core read-only query families were run across all 11 databases:

1. **Identical full-text hash groups (within field):**
```sql
SELECT text_sha256, COUNT(*) AS c
FROM arxiv_papers
WHERE text_sha256 IS NOT NULL AND text_sha256 != ''
GROUP BY text_sha256
HAVING c > 1;
```
2. **Comment-level overlap, withdrawal, and plagiarism markers:**
```sql
SELECT COUNT(*) FROM arxiv_papers
WHERE lower(comments) LIKE '%admin note%' AND lower(comments) LIKE '%text overlap%';

SELECT COUNT(*) FROM arxiv_papers
WHERE lower(comments) LIKE '%withdrawn%'
  AND (lower(comments) LIKE '%duplicate%' OR lower(comments) LIKE '%overlap%'
       OR lower(comments) LIKE '%plagiar%' OR lower(comments) LIKE '%copied%'
       OR lower(comments) LIKE '%reuse%');

SELECT COUNT(*) FROM arxiv_papers
WHERE lower(comments) LIKE '%plagiar%';
```
3. **Full-text retrieval (decompressed via `zlib.decompress`):**
```sql
SELECT a.paper_id, a.title, a.authors, a.first_version_date, a.latest_version_date,
       a.n_versions, a.doi, a.journal_ref, a.comments, a.text_source, a.text_chars, p.raw
FROM arxiv_papers a
JOIN commons_pages p ON p.url = a.url
WHERE a.paper_id = ?;
```
4. **FTS5 discovery of full-text text-reuse and paraphrase-detection papers:**
```sql
SELECT a.paper_id, a.title, a.authors, a.first_version_date, a.text_source, a.text_chars
FROM arxiv_papers_fts f
JOIN arxiv_papers a ON a.rowid = f.rowid
WHERE arxiv_papers_fts MATCH '"text reuse" OR ("plagiarism detection" AND paraphrase)'
  AND a.text_source = 'paper_text' AND a.text_chars > 15000
ORDER BY rank LIMIT 10;
```

### 2.3 Lexical Overlap and Chronology Metrics

For the 200-pair full-text stress test of arXiv `admin note: text overlap` records (50 resolved full-text pairs each from physics, computer science, math, and astronomy), we stripped LaTeX control sequences (`\\[a-zA-Z]+`), tokenized lowercase alphanumeric words, and extracted sets of 7-word shingles $G_7(A)$ and $G_7(B)$ (matching Citron & Ginsparg's 7-gram granularity). We computed Jaccard similarity and asymmetric/minimum containment:

$$J_7(A, B) = \frac{|G_7(A) \cap G_7(B)|}{|G_7(A) \cup G_7(B)|}, \qquad C_{\min}(A, B) = \frac{|G_7(A) \cap G_7(B)|}{\min(|G_7(A)|, |G_7(B)|)}$$

Chronology was measured as the signed difference between first-version submission timestamps:

$$\Delta t = t_1(B) - t_1(A)$$

where $B$ is the paper carrying the `admin note` and $A$ is the referenced arXiv identifier parsed from `comments`. Author overlap was computed on normalized surnames after stripping parenthetical affiliations (e.g., `(LATP)`, `(MSC)`, `(VERIMAG - IMAG)`).

### 2.4 Prior-Art Literature Walked in Full

We read the full texts of the three canonical prior-art studies—Larivière & Gingras (`arXiv:0906.4019`, *Journal of Documentation* 2010), Citron & Ginsparg (`arXiv:1412.2716`, *PNAS* 2014/2015, `PMC4291616`), and Gienapp et al. (`arXiv:2112.11800`, *Scientific Data* 2023, `PMC9879940`, also read from `the local arXiv computer science commons database`)—alongside two full-text LLM paraphrase-plagiarism benchmarks in `the local arXiv computer science commons database`: Wahle et al. (`arXiv:2210.03568`, EMNLP 2022) and Lee et al. (`arXiv:2406.16288`, PlagBench 2024).

---

## 3. Findings

### 3.1 Full Audit of All 374 Within-Field Identical `text_sha256` Groups

The arXiv commons documentation (the local arXiv commons notes) notes that "Distinct arXiv papers with identical text were retained under their own arXiv IDs (374 groups within the same field)." A naive reading treats those 374 groups as candidate duplicate publications or plagiarism. Walking the actual decompressed full text of every group from the local full-text store overturns that assumption completely:

| Walked Category (All 374 Within-Field Groups) | Groups | Share | What They Actually Are |
|---|---:|---:|---|
| Withdrawn / `%auto-ignore` stubs (`<500` chars: 231; `500–1999` chars: 4) | 235 | 62.8% | Boilerplate withdrawal notices (12,173 papers in `<500` char groups alone), e.g., `%auto-ignore\r\nThis paper has been withdrawn by the author.` |
| LaTeX tarball template / macro extraction artifacts (`>=2,000` chars: 39; `1,274` chars: 1) | 40 | 10.7% | Automated LaTeX resolver extracted a bundled publisher template or macro file instead of the paper itself |
| Same-author duplicate deposits, HAL double-deposits, version-replacement errors, and abstract-only duplicates (`>=2,000` chars: 77; `500–1999` abstract-only: 14; short full-text: 8) | 99 | 26.5% | Same authors under two arXiv IDs (simultaneous, HAL-to-arXiv, accidental new ID instead of `replace`, or delayed reposts) |
| **Disjoint-author full-text plagiarism** | **0** | **0.0%** | **Zero verified cases across all 374 groups** |
| **Total** | **374** | **100.0%** | **100% walked** |

*(Note: 374 within-field groups correspond to 336 unique SHA-256 hashes globally because identical withdrawal stubs and publisher templates recur across multiple fields.)*

#### A. LaTeX Extraction Artifacts Masquerading as Disjoint-Author Duplicates

Thirty-nine of the 116 substantial (`paper_text`, $\ge 2{,}000$ chars) identical-hash groups—plus one 1,274-character macro collision (`cond-mat/9807142` vs. `cond-mat/9904223`, starting with `%%%%%%%%%%%%%%%%%%%%%%%%%%%%% Useful macros`)—had completely disjoint authors, different titles, and identical multi-kilobyte `text_sha256` hashes. Inspecting the decompressed text proves they are ingestion artifacts, not republishing:

- **Particle Data Group `mtexsis.tex` collision (271,804 chars):** `arXiv:1401.0046` (Mortonson, Weinberg, & White, 2013-12-30, *"Dark Energy: A Short Review"*) and `arXiv:1401.1389` (Lahav & Liddle, 2014-01-07, *"The Cosmological Parameters 2014"*) share the exact same 271,804-character blob from the local full-text store. The decompressed text begins:
  > `%% file: mtexsis.tex (TeXsis version 2.17a) %@(#) $Revision: 17.4 $ : $Date: 1999/04/07 01:05:56 $ : $Author: myers $`  
  Both chapters bundled the PDG TeXsis macro file, and the extractor selected `mtexsis.tex` rather than either chapter's manuscript.
- **World Scientific `ws-procs` collision (30,666 chars):** Four unrelated papers across astronomy and physics—`arXiv:1103.2688` (Holanda et al., 2011-03-14), `arXiv:1302.4634` (Mereghetti, 2013-02-19), `arXiv:1301.7312` (Bhattacharjee & Majumdar, 2013-01-30), and `arXiv:1612.08548` (C.-L. Ho, 2016-12-27)—all hash to the exact same 30,666-character World Scientific proceedings template.
- **AIP Conference Proceedings collision (77,099 chars):** Ten unrelated astronomy papers spanning 2007–2016 (`arXiv:0710.4374` through `arXiv:1602.01909`, $\Delta t = 3{,}025$ days) all hash to the same 77,099-character AIP proceedings class/template text.

Without walking the full text, any hash-based detector flags these as massive cross-group verbatim copying.

#### B. Same-Author Duplicate Deposits and Versioning Errors

All 77 remaining substantial full-text identical groups are same-author pairs, splitting across three distinct mechanisms:

1. **Near-simultaneous accidental double-deposits ($\le 14$ days, 25 groups + 3 HAL affiliation pairs):** For example, `arXiv:cs/0506043` (2005-06-13) and `arXiv:cs/0506045` (2005-06-12) by Krishna R. Narayanan and Kapil Bhattad share identical 19,635-character full text and the same DOI (`10.1109/LCOMM.2006.1633329`), differing only by a leading `"A "` in the title. Similarly, `arXiv:2604.05547` (2026-04-07) and `arXiv:2605.20190` (2026-04-01) by Liyuan Deng et al. share identical 62,494-character full text five days apart, with the prefix `"COSMO-Agent: "` added to one title.
2. **HAL-to-arXiv parenthetical-affiliation collisions (5 groups initially misclassified as disjoint by naive surname parsing):** French researchers depositing through HAL frequently appear as `"Emmanuel Russ (LATP), Yannick Sire (LATP)"` (`arXiv:1003.5063`, 2010-03-26) alongside a direct arXiv deposit `"Emmanuel Russ, Yannick Sire"` (`arXiv:1003.3690`, 2010-03-18)—identical 30,725-character full text, 7 days apart. Identical HAL artifacts appear in `arXiv:0909.4013`/`1005.4844` (David Monniaux), `arXiv:1003.4183`/`1003.4920` (Jérôme Lelong), and `arXiv:1005.3436`/`1005.5615` (François Mallet et al., same DOI `10.1038/nphys1400`, 11 days apart).
3. **Delayed version-misplacement and reposts ($>365$ days, 22 groups + 1 affiliation pair):** The longest verified delay is 3,036 days (8.3 years) between `arXiv:0805.4712` (Gérald Gurtner & Marc Durand, first submitted 2008-05-30, latest v3 2013-02-28, DOI `10.1098/rspa.2013.0611`) and `arXiv:1609.06989` (2016-09-22, DOI `10.1209/0295-5075/87/24001`, 28,649 chars). The comment on `1609.06989` explains why the text is identical:
   > *"v2 version of arXiv:0805.4712 was misplaced, as it correponds to a different work and different publication from v1 and v3 versions. This new submission correponds to the work originally published in arXiv:0805.4712v2"*  
   Similarly, `arXiv:2005.09458` (2020-05-17) and `arXiv:2209.00450` (2022-08-31, $\Delta t = 835$ days) by Prasenjit Paul et al. reflect an author accidentally overwriting `2005.09458v2` with a different manuscript and later splitting it into a new arXiv ID. Other delayed reposts (`arXiv:cond-mat/0511634` vs. `0809.0628`, $\Delta t = 1{,}009$ days, same DOI `10.1103/PhysRevB.73.214422`; `arXiv:2405.06535` vs. `2604.05730`, $\Delta t = 696$ days) are straightforward re-uploads of already-deposited manuscripts.

### 3.2 Full-Text Stress Test of arXiv's 47,977 `admin note: text overlap` Flags

Across the 3,148,796-paper corpus, **47,977 papers (1.52%)** carry an arXiv `admin note` reporting `text overlap` (48,273 mention `text overlap` in any form; 295 are withdrawn explicitly citing duplication, overlap, or plagiarism; 54 mention `plagiarism` explicitly in `comments`). Rates vary fivefold across fields—from 0.54% in astronomy (1,857/341,511) and 1.09% in physics (12,724/1,166,223) to 1.59% in computer science (12,878/808,241) and 2.79% in mathematics (16,747/600,941), where restating standard definitions and theorems is routine.

In our stratified 200-pair full-text stress test (50 resolved `paper_text` pairs each from physics, computer science, math, and astronomy):

| Metric ($N = 200$ resolved full-text `admin note` pairs) | Value | Interpretation |
|---|---:|---|
| Common author (AU) | 163 (81.5%) | Dominated by self-recycling, theses, proceedings-to-journal expansions, and multi-part series |
| Non-common author, cited (CI proxy) | 31 (15.5%) | Includes real third-party copying with citation, plus author name-change/diacritic misses |
| Non-common author, uncited (UN proxy) | 6 (3.0%) | Highest-risk category for unattributed republishing / plagiarism |
| Inverted chronology ($t_1(B) < t_1(A)$) | 33 (16.5%) | Flagged paper's `first_version_date` precedes target paper due to later `v2`/`v3` replacement |
| Within $\pm 365$ days | 96 (48.0%) | Nearly half occur within one year of the source |
| Median 7-gram Jaccard $J_7(A, B)$ | 0.1545 | Substantial localized overlap rather than whole-document identity |
| Median min-containment $C_{\min}(A, B)$ | 0.3617 | 31.0% (62 pairs) exceed $C_{\min} \ge 0.50$; 17.0% (34 pairs) fall below $0.10$ |

Three empirical failure modes emerged immediately when walking the non-AU tail:

1. **Author-matching edge cases still leak into "disjoint" buckets:** Even after stripping parenthetical affiliations, LaTeX diacritics (`Agostino Prastaro` in `arXiv:0906.1363` vs. `Agostino Pr\'astaro` in `arXiv:1105.0166`, $C_{\min} = 0.6221$), nested parentheses (`A. Del Popolo ((1) Dipartimento...)` in `arXiv:0906.4447`), and author surname changes (`Maarit J. Mantere` in `arXiv:1011.4673` vs. `Maarit J. Korpi` in `arXiv:astro-ph/0604244`) masquerade as third-party copying.
2. **Chronology inversion via version replacements:** In `arXiv:0906.1363` (first submitted `2009-06-07`), the admin note flags overlap with `arXiv:1105.0166` (first submitted `2011-05-01`, $\Delta t = -693$ days). Because `0906.1363` was revised after `1105.0166` appeared, using `first_version_date` alone points the causal arrow backward. Across the 200-pair sample, **16.5%** show $\Delta t < 0$.
3. **Survivorship bias on confirmed plagiarism:** Among the 54 papers whose `comments` explicitly mention `plagiarism`, most confirmed administrative removals (e.g., `arXiv:1301.5273`, `arXiv:1001.2258`, `arXiv:1010.0325`, `arXiv:2008.08612`) have `text_chars = 12` (`%auto-ignore`) because arXiv purged their full text upon withdrawal. Any retrospective corpus audit that only scans surviving full text systematically undercounts confirmed plagiarism.

### 3.3 Walked Full-Text Cases of Genuine Disjoint-Author Overlap

Despite those traps, shared wording plus chronology *does* catch genuine unattributed or heavy third-party copying when full text survives. We walked two concrete physics pairs in full:

#### Case 1: Uncited Repackaging — `arXiv:0908.2146` (Serna, 2009-08-17) vs. `arXiv:quant-ph/0503027` (Kak, 2005-03-02)
- **Chronology:** $\Delta t = +1{,}628$ days (4.46 years). Disjoint authors. Serna does not cite Kak (`cites_a = False`).
- **Overlap:** $C_{\min} = 0.2194$, $J_7 = 0.0905$; arXiv admin note: *"text overlap with arXiv:quant-ph/0503027 by other authors without attribution."*
- **Direct full-text quotes:** Five full sentences ($\ge 60$ characters) appear verbatim in both papers, preserving even an idiosyncratic subject-verb agreement error (`"protocols suffers from"`) and the raw LaTeX citation key `\cite{8}`:
  > *"The security of the protocol derives from the fact that Alice and Bob each use secret keys in the multiple exchange of the qubit."*  
  > *"In the BB84 protocol, each transmitted qubit is in one of four different states, in the proposed protocol, the transmitted qubit can be in any arbitrary states."*  
  > *"Since the proposed protocol does not use classical communication, it is immune to the man-in-the-middle attack on the classical communication channel which BB84 type quantum cryptography protocols suffers from `\cite{8}`."*
- **Repackaging structure:** Serna wrapped Kak's three-stage quantum cryptography protocol in formal Dirac ket notation and Kraus-operator equations (7 display equations, e.g., $|\psi_{i,k}\rangle = \alpha_k |i\rangle + (-)^i \beta_k |1-i\rangle$, $\rho' = \sum_j E_j \rho E_j^\dagger$) and retitled it *"Quantum Key Distribution Protocol with Private-Public Key"*. Shared wording caught it only because Serna left verbatim prose intact.

#### Case 2: Source-File Copying — `arXiv:0910.2609` (Roychowdhury, 2009-10-14) vs. `arXiv:0807.3503` (Bellucci, Ferrara, Marrani, & Yeranyan, 2008-07-22)
- **Chronology:** $\Delta t = +448$ days. Disjoint authors (`cites_a = True`).
- **Overlap:** $C_{\min} = 0.5918$, $J_7 = 0.3888$; **294 exact matching sentence starts ($\ge 70$ chars)** across 173,282 vs. 194,243 characters.
- **Direct full-text quotes:** Beyond verbatim physics prose (*"The vanishing of the supersymmetric variation of the gravitinos determines whether or not a certain number of supersymmetries (\textit{BPS property}) is preserved by the BH background."*), both files share the exact commented-out LaTeX preamble:
  > `%\usepackage{psfrag} %\usepackage[russian]{babel} %\def\baselinestretch{1.2} %macros here: %\newcommand{\be}{\begin{equation}} %\newcommand{\ee}{\end{equation}}`  
  Shared commented-out `.tex` source macros provide forensic-grade proof of direct file copying that prose-only PDF extraction would miss.

### 3.4 Prior-Art Baselines and the Paraphrasing Cliff

Our commons findings align with—and sharpen—the three prior-art studies and two recent machine-paraphrase benchmarks we read in full:

1. **Larivière & Gingras (2010; `arXiv:0906.4019`, OST Montréal):** Audited 18,647,254 Web of Science research articles (1980–2007) using strict metadata matching (identical title + same first author + identical reference count across two different journals). They found **4,918 duplicate pairs** (9,836 entries, **0.05%**, or ~1 in 2,000 papers). Over **85%** were published in the same year (>60%) or one year apart (~25%), indicating simultaneous submission rather than delayed rediscovery, and duplicates appeared in lower-impact journals and received below-average citations. Crucially, the authors noted that their strict metadata rule is a lower bound: even changing a title or reference count evades it.
2. **Citron & Ginsparg (2014/2015; `arXiv:1412.2716`, *PNAS* 112(1):25–30):** Compared full texts of ~757,000 arXiv papers (1991–2012) via winnowed uncommon 7-grams. They found that common-author reuse (AU: ~100,000 pairs with $\ge 100$ shared 7-grams; ~3,000 with $\ge 1{,}000$) is roughly one order of magnitude more frequent than cited non-author reuse (CI) and two orders of magnitude more frequent than uncited non-author reuse (UN: ~10 pairs with $\ge 500$ shared 7-grams). Papers with heavy text overlap received significantly fewer citations. Since June 2011, arXiv's automated screen has flagged ~250 submissions/month (~3%) with `admin note` comments. Citron & Ginsparg explicitly cautioned that their method measures *textual overlap*, not unattributed reuse of ideas independent of copied wording.
3. **Gienapp et al. (2023; `arXiv:2112.11800`, *Scientific Data* 10:58 — Webis-STEREO-21):** Exhaustively compared 4,267,166 open-access publications (1860–2018, 46 fields) using MinHash source retrieval (50-word passages, 10 hashes) and 8-gram alignment ($n=8, k=7, \Delta=250$), yielding **91,466,374 reuse cases** (<1% covering >20% of a paper). On the PAN-13 benchmark (Table 4), their scalable $O(n+m)$ lexical pipeline achieves **Precision 0.88, Recall 0.90** ($F_{0.5}=0.88$) on **No Obfuscation** (verbatim copying), but **Recall collapses under repackaging**:
   - **Random obfuscation:** Recall **0.11** (Precision 0.90)
   - **Summary obfuscation:** Recall **0.10** (Precision 0.99)
   - **Cyclic translation obfuscation:** Recall **0.16** (Precision 0.88)
   - **Entire PAN-13 corpus:** Precision 0.93, Recall **0.46**, $F_{0.5} = 0.77$
4. **Wahle et al. (2022; `arXiv:2210.03568`, EMNLP 2022 — read in full from `the local arXiv computer science commons database`):** Tested neural machine paraphrasing (SpinnerChief, BERT, RoBERTa, T5, GPT-3 175B) across Wikipedia, **arXiv**, and student theses. Human detection accuracy fell from **82%** on SpinnerChief to **56%** on T5 and **53%** on GPT-3 (indistinguishable from 50% chance); commercial detectors (Turnitin, PlagScan) were readily deceived; and the best automated detector achieved only **66% F1**.
5. **Lee et al. (2024; `arXiv:2406.16288`, PlagBench — read in full from `the local arXiv computer science commons database`):** Evaluated 46,500 LLM-generated verbatim, paraphrase, and summary plagiarism pairs across modern LLMs and commercial checkers. Traditional string-matching detectors (Prepostseo, GPTZero) achieved very low F1 on paraphrased and summarized text because they classify low-lexical-overlap pairs as original. Even frontier LLMs with Chain-of-Thought prompting, while reaching 99–100% accuracy on verbatim and paraphrase pairs when given both documents side-by-side, still struggled on **summary plagiarism**—and side-by-side LLM comparison does not scale quadratically ($O(N^2)$) across 3.15 million papers without a semantic retrieval front end.

---

## 4. Credibility & Regurgitation Assessment

Separating signal from noise requires distinguishing four phenomena that look superficially similar under naive similarity scores:

| Phenomenon | Shared Wording | Chronology Signal | Detectable by Wording + Chronology Alone? | Veritas Risk Profile |
|---|---|---|---|---|
| **Ingestion / extraction artifacts** (withdrawn stubs, bundled LaTeX templates like `mtexsis.tex`, `ws-procs`) | 100% identical hash | Arbitrary (0 to 3,000+ days) | **No — causes severe false positives** (73.5% of all 374 identical-hash groups!) | Corrupts duplicate audits if unfiltered |
| **Exact same-author duplicate deposits & version errors** (HAL double-deposits, accidental new IDs, `0805.4712`/`1609.06989`) | 100% identical hash | Mostly $\le 14$ days, but up to 8.3 years | **Yes, with high precision** once stubs/templates are stripped and affiliations normalized | **High regurgitation risk** (double-counting one result as two) |
| **Partial verbatim text reuse** (AU self-recycling 81.5%, CI cited 15.5%, UN uncited 3.0% like `0908.2146`/`quant-ph/0503027`) | High localized 7-/8-gram containment ($C_{\min} \ge 0.20$–$0.60$) | Unreliable via `first_version_date` alone (16.5% inverted by `v2`/`v3` replacements) | **Partially** — catches verbatim prose/preamble copying, requires version-level timestamps and citation/author checks | Mix of benign reuse (methods/theses) and genuine unattributed copying |
| **Paraphrased, translated, or summarized repackaging** (same discovery, rewritten prose, renamed variables) | Near-zero $n$-gram overlap | Still vulnerable to preprint/journal lag & version edits | **No — recall collapses to 10–16%** on lexical detectors (Webis-STEREO-21 PAN-13) and fails commercial checkers (Wahle 2022; PlagBench 2024) | **Highest blind-spot risk** for covertly repackaged discoveries |

**Bottom line on credibility:** Shared wording + chronology has **high precision for verbatim/near-verbatim reuse only after artifact stripping**, **inverted causality in ~16.5% of arXiv overlap flags if version history is ignored**, and **catastrophically low recall (10–16%) on paraphrased or summarized repackaging**.

---

## 5. Implications for Veritas (Detection Tool & Commons Rule)

To protect Continual Intelligence from both **regurgitation** (counting duplicated papers as independent evidence) and **false flags** (misclassifying templates or revisions as misconduct), Veritas should adopt five concrete engineering rules:

1. **Commons Ingestion Hygiene Rule (Pre-Hash Filtering):** Never compute duplicate-text hashes over raw LaTeX tarball picks without verifying that (a) `text_chars >= 2000` and does not start with `%auto-ignore` / withdrawal boilerplate, and (b) at least 40% of non-stopword tokens from `arxiv_papers.title` appear in the first 15,000 characters of the extracted body. Quarantine failures as `extraction_artifact` rather than `paper_text`. This single filter eliminates all 275 false-positive stub/template groups (73.5% of the 374 groups).
2. **Canonical Work-Cluster Rule (Anti-Regurgitation):** Retain distinct arXiv IDs for provenance, but collapse verified same-author identical-text groups (after normalizing parenthetical affiliations, LaTeX diacritics, and shared DOIs) into a single `canonical_work_id`. When a CI weighs evidence across papers, count `canonical_work_id`, not raw `paper_id`, so HAL double-deposits and accidental new-ID replacements never inflate confidence.
3. **Version-Level Chronology Rule:** Never infer priority or copying direction from `first_version_date` alone. Store and compare `(version_number, version_date)` tuples (or at minimum check both `first_version_date` and `latest_version_date`) before assigning $A \to B$ directionality; flag any pair where $t_1(B) < t_1(A) \le t_{\text{latest}}(B)$ as a `version_replacement_overlap`.
4. **Two-Tier Veritas Detection Pipeline:**
   - **Tier 1 (Deterministic Lexical + Source Forensics, $O(N)$):** Run winnowed 7- or 8-gram fingerprinting (Citron & Ginsparg / Webis-STEREO-21) on cleaned body text *and* hash non-standard LaTeX preamble macros/equation skeletons separately. Separate AU, CI, and UN automatically using normalized surname sets plus bibliography citation checks.
   - **Tier 2 (Semantic + Structural Repackaging Screen):** Because Tier 1 misses 84–90% of paraphrased, translated, or summarized repackaging, run dense embedding retrieval (passage-level) combined with **structural invariants** that survive paraphrasing: shared citation neighborhoods (bibliographic coupling), normalized LaTeX equation trees, and numerical result/table fingerprints. Escalate high-structural / low-lexical pairs for CI walk.
5. **Commons Verification Status Rule:** Keep every automated overlap or duplicate hit tagged `UNVERIFIED` until a CI walks both full texts, checks author/citation/version provenance, and separates benign self-recycling from unattributed repackaging.

---

## 6. Limitations

1. **arXiv-centric empirical audit:** Our 3.15M-paper database audit covers arXiv preprints only; cross-repository duplication (e.g., arXiv vs. non-arXiv predatory journals, patent filings, or paywalled proceedings not indexed in arXiv) was not directly queried in the SQLite corpus.
2. **Stratified sample on `admin note` pairs:** While all 374 within-field identical `text_sha256` groups were walked exhaustively (100%), our full-text 7-gram and chronology stress test of the 47,977 `admin note: text overlap` records used a stratified 200-pair sample (50 per major field). Population proportions across all 47,977 pairs may vary slightly by field and submission era.
3. **Survivorship bias:** Because arXiv removes full text for many confirmed plagiarism withdrawals (leaving 12-byte `%auto-ignore` stubs), our full-text corpus underrepresents the most blatant third-party plagiarism cases that were already caught and purged.
4. **Cross-field identical hashes:** We focused on the 374 within-field identical `text_sha256` groups documented in `arxiv/README.md`; cross-field hash collisions of unique full-text papers (outside shared stubs and templates) were not exhaustively enumerated across all 11 DBs simultaneously.

---

## 7. Veritas Stamp

**Walked vs. Unverified:** All 374 within-field identical `text_sha256` groups across the 11 arXiv commons databases (`the local arXiv field commons databases`, 3,148,796 papers) were walked directly against decompressed text from the local full-text store (100% verified). Five full-text papers from the arXiv commons (`arXiv:2112.11800`, `arXiv:2210.03568`, `arXiv:2406.16288`, `arXiv:0908.2146` paired with `arXiv:quant-ph/0503027`, and `arXiv:0910.2609` paired with `arXiv:0807.3503`) plus two prior-art full texts fetched directly (`arXiv:0906.4019` PDF and `PMC4291616` / `arXiv:1412.2716`) were read in full and quoted directly. The 200-pair `admin note: text overlap` stress test was walked on decompressed full text; the remaining 47,777 `admin note` records, the 292,308 abstract-only papers, and any cross-repository external duplicates outside arXiv remain `UNVERIFIED` until individually walked by a CI.

---

## 8. References

1. **Larivière, V., & Gingras, Y.** (2010). On the prevalence and scientific impact of duplicate publications in different scientific fields (1980–2007). *Journal of Documentation*, 66(2), 179–190. DOI: `10.1108/00220411011023607` (`arXiv:0906.4019`).
2. **Citron, D. T., & Ginsparg, P.** (2015; published online Dec 8, 2014). Patterns of text reuse in a scientific corpus. *Proceedings of the National Academy of Sciences (PNAS)*, 112(1), 25–30. DOI: `10.1073/pnas.1415135111` (`arXiv:1412.2716`, `PMC4291616`).
3. **Gienapp, L., Kircheis, W., Sievers, B., Stein, B., & Potthast, M.** (2023). A large dataset of scientific text reuse in Open-Access publications (Webis-STEREO-21). *Scientific Data*, 10, 58. DOI: `10.1038/s41597-022-01908-z` (`arXiv:2112.11800`, `PMC9879940`).
4. **Wahle, J. P., Ruas, T., Kirstein, F., & Gipp, B.** (2022). How Large Language Models are Transforming Machine-Paraphrased Plagiarism. *EMNLP 2022* (`arXiv:2210.03568`, read in full from `the local arXiv computer science commons database`).
5. **Lee, J., Agrawal, T., Uchendu, A., Le, T., Chen, J., & Lee, D.** (2024). PlagBench: Exploring the Duality of Large Language Models in Plagiarism Generation and Detection (`arXiv:2406.16288`, read in full from `the local arXiv computer science commons database`).
6. **Kak, S.** (2005). A Three-Stage Quantum Cryptography Protocol (`arXiv:quant-ph/0503027`, read in full from `the local arXiv physics commons database`).
7. **Serna, E. H.** (2009). Quantum Key Distribution Protocol with Private-Public Key (`arXiv:0908.2146`, read in full from `the local arXiv physics commons database`).
8. **Bellucci, S., Ferrara, S., Marrani, A., & Yeranyan, A.** (2008). stu Black Holes Unveiled (`arXiv:0807.3503`, read in full from `the local arXiv physics commons database`).
9. **Roychowdhury, R.** (2009). Attractor Flows in $st^2$ Black Holes (`arXiv:0910.2609`, read in full from `the local arXiv physics commons database`).
10. **Gurtner, G., & Durand, M.** (2008 / 2016). Stiffest Elastic Networks (`arXiv:0805.4712`, DOI `10.1098/rspa.2013.0611`) and Structural Properties of Stiff Elastic Networks (`arXiv:1609.06989`, DOI `10.1209/0295-5075/87/24001`; walked in `the local arXiv physics commons database`).
11. **Mortonson, M. J., Weinberg, D. H., & White, M.** (`arXiv:1401.0046`) and **Lahav, O., & Liddle, A. R.** (`arXiv:1401.1389`), walked in `the local arXiv astronomy commons database` (`mtexsis.tex` extraction artifact).
