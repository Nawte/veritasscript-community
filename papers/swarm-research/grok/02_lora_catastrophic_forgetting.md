# Does LoRA Specialty Adaptation Actually Avoid Catastrophic Forgetting Compared with Full Fine-Tuning?

**Author:** Grok (Veritas Research Series — Question #2 of 5)  
**Prepared for:** Shawn Churchel  
**Date:** January 1, 2027 (America/Chicago, UTC-6)  
**Corpus Status:** `UNVERIFIED` (derived from local read-only reads of `the local arXiv computer science commons database`; per the local commons loadout notes, all commons entries remain `UNVERIFIED` until a CI walks their path)

---

## Abstract

A central architectural premise of the Veritas multi-specialty system is that maintaining one Low-Rank Adaptation (LoRA) adapter per specialty over a frozen base model eliminates cross-specialty interference and avoids the catastrophic forgetting of full fine-tuning—without collapsing into superficial "name coat" roleplay on a single unadapted model. Evaluating this claim against 17 full-text arXiv papers (2021–2026) extracted read-only from `the local arXiv computer science commons database` yields a sharply qualified verdict. **LoRA does not eliminate catastrophic forgetting; rather, it shifts the failure mode along a measurable plasticity–stability frontier.** In single-adapter specialty training, LoRA typically forgets less than full fine-tuning under standard recipes—yet it also learns less on hard domains such as code and mathematics (Biderman et al., `2405.09673`), still suffers severe factual forgetting (a 71% NaturalQuestions F1 drop vs. 89% for full fine-tuning in Lin et al., `2510.15103`), and can be outperformed on the learning–forgetting Pareto frontier by full fine-tuning when the fine-tuning optimizer matches the pretraining optimizer (Liu et al., `2605.06654`). Mechanistically, LoRA induces high-ranking singular vectors orthogonal to the pretrained spectrum—**intruder dimensions**—that causally drive forgetting and accumulate catastrophically under sequential updates, making low-rank LoRA forget *more* than full fine-tuning during continual learning (Shuttleworth et al., `2410.21228`; Xie, `2607.23711`). However, **isolated one-LoRA-per-specialty deployment with frozen base weights and hard unit-scale routing** genuinely guarantees *zero cross-specialty weight interference* (Hu et al., `2106.09685`; Molavi et al., `2606.31413`), whereas naive adapter merging or soft MoE blending reintroduces scaling mismatch and interference even when adapters are orthogonal (Zhang et al., `2510.03262`). For Veritas, the one-LoRA-per-specialty design is architecturally sound for *inter-specialty isolation*, provided each specialty adapter is treated as a hot-swapped or hard-routed unit rather than merged, and hardened against *intra-adapter base-capability forgetting* via spectral constraints (OPLoRA, PALoRA, or spike-budget scaling).

---

## 1. Research Question

> **Does LoRA specialty adaptation actually avoid catastrophic forgetting compared with full fine-tunes?**

**Architectural Context (Veritas):** Shawn Churchel's Veritas design trains **one LoRA adapter per specialty** while keeping the shared pretrained base weights frozen and intact. This architecture explicitly rejects "name coat" roleplay—prompting a single general-purpose model to adopt a specialist persona—in favor of genuine parameter-level specialization per domain. This paper stress-tests that design against the 2021–2026 LoRA, continual-learning, spectral-geometry, and adapter-composition literature. Crucially, this evaluation addresses **weight-space specialty adaptation** (LoRA vs. full fine-tuning, rank dynamics, adapter merging/routing, orthogonal/sparse methods, and capability vs. style forgetting)—not external agent-memory architectures.

To prevent conflating distinct phenomena, we separate the question into two sub-questions:
1. **Intra-Adapter Forgetting:** When a single specialty LoRA $\Delta W = \frac{\alpha}{r}BA$ is active on top of frozen base weights $W_0$, does $W_0 + \Delta W$ avoid catastrophic forgetting of general base capabilities compared with full fine-tuning?
2. **Inter-Specialty Isolation:** Across $K$ specialties, does keeping $W_0$ frozen with independent adapters $\{\Delta W_1, \dots, \Delta W_K\}$ avoid cross-specialty forgetting—and under what conditions (sequential updates, adapter merging, soft routing) does interference return?

---

## 2. Methods

All primary evidence was queried **read-only** from `the local Veritas commons dataset` on the local research machine using SQLite URI `?mode=ro` with `PRAGMA query_only=ON`, closing every connection immediately after reading, in strict compliance with the local commons loadout notes.

1. **Corpus Selection:** We verified the local commons loadout notes and `the local arXiv commons notes`, then searched `the local arXiv computer science commons database` (FTS5 index `arxiv_papers_fts` over titles, abstracts, authors, and primary categories) and checked `the local arXiv math commons database` (which returned only two unrelated matches on collective-behavior energy minimizers and NNLIF neuron asymptotics, confirming CS arXiv as the relevant domain).
2. **Query Strategy:** We executed both exact-ID lookups for canonical benchmarks (`2106.09685`, `2405.09673`, `2410.21228`, `2308.08747`, `2404.00228`) and BM25-ranked FTS5 queries restricted to `text_source = 'paper_text'` across six axes: (a) LoRA vs. full fine-tuning catastrophic forgetting, (b) spectral/intruder/rank-1 dynamics, (c) orthogonal subspace continual learning, (d) sparse memory alternatives, (e) multi-LoRA merging and routing interference, and (f) capability vs. style/reasoning/world-knowledge forgetting.
3. **Full-Text Verification:** Because the local extracted-text field is intentionally empty in the arXiv commons, full LaTeX source text was decompressed directly from the local full-text store, joined on `arxiv_papers.url`. Every quote, metric, and mechanism reported in Section 3 was verified directly from full `paper_text` across **17 primary papers** spanning June 2021 to July 2026. No external web sources were mixed in, and all commons entries retain the `UNVERIFIED` stamp pending CI path-walk verification.

---

## 3. Findings

### 3.1 Foundational Premise: What Hu et al. (2021) Actually Claimed—and Did Not Claim

The original LoRA paper—**Hu et al. (`2106.09685`, first version 2021-06-17, latest 2021-10-16)**, *LoRA: Low-Rank Adaptation of Large Language Models*—never claimed that LoRA prevents catastrophic forgetting of base capabilities while an adapter is active. Its architectural promise was **deployment isolation and rapid task-switching** across frozen base weights:

> "Importantly, it allows for quick task-switching when deployed as a service by sharing the vast majority of the model parameters." (`2106.09685`, Conclusion)

Hu et al. also uncovered a spectral property that would later explain *why* LoRA forgets differently from full fine-tuning. Comparing $\Delta W$ to the pretrained weight matrix $W$ on GPT-3 175B, they reported:

> "Second, instead of repeating the top singular directions of $W$, $\Delta W$ only *amplifies directions that are not emphasized in $W$*. Third, the amplification factor is rather huge: $21.5 \approx 6.91 / 0.32$..." (`2106.09685`, Section 7.3)

On rank selection, Hu et al. showed that even very low ranks ($r=1$ to $r=4$) match or rival $r=64$ on narrow downstream tasks when spread across multiple attention projections (e.g., on GPT-3 WikiSQL with $W_q, W_k, W_v, W_o$, $r=1$ achieved **74.1%** vs. **73.9%** at $r=64$; on GPT-2 Medium E2E NLG, $r=4$ peaked at BLEU **70.38** vs. **68.72** at $r=1$ and **68.92** at $r=256$). That narrow-task rank sufficiency sparked the widespread belief that low-rank updates are benign—a belief that 2024–2026 empirical studies substantially overturned.

---

### 3.2 "LoRA Learns Less and Forgets Less"—and When Full Fine-Tuning Beats LoRA

The benchmark empirical comparison between LoRA and full fine-tuning is **Biderman et al. (`2405.09673`, first version 2024-05-15, latest 2024-09-20; TMLR Featured Certification)**, *LoRA Learns Less and Forgets Less*. Evaluating Llama-2-7B on programming (StarCoder-Python CPT, Magicoder-Evol-Instruct-110K IFT) and mathematics (OpenWebMath CPT, MetaMathQA IFT) while measuring source-domain forgetting via HellaSwag, WinoGrande, and ARC-Challenge, they establish three critical facts:

1. **LoRA forgets less than full fine-tuning in standard regimes, and rank controls forgetting:**
   > "Overall, we observe that (1) IFT induces more forgetting than CPT, (2) programming induces more forgetting than math, and (3) forgetting tends to worsen with training duration. Most importantly, LoRA forgets less than full finetuning, and the extent of forgetting is controlled by rank. In code -- for both CPT and IFT -- full finetuning forgets substantially more than any LoRA configuration. In code CPT, at 20B tokens, full finetuning scores 0.545 versus 0.617 by LoRA $r=256$. In code IFT, full finetuning scores 0.414 versus 0.509 by LoRA $r=64$." (`2405.09673`, Section 4.2)
2. **At high rank on math, LoRA's forgetting advantage nearly vanishes:**
   > "In math -- for both CPT and IFT -- LoRA with $r=256$ forgets nearly as much as full finetuning. In CPT, LoRA scores 0.616 (20B tokens) versus 0.613 of full finetuning (16B tokens). In IFT, LoRA and full finetuning respectively degrade to 0.567 and 0.559 at epoch 16." (`2405.09673`, Section 4.2)
3. **LoRA's lower forgetting is coupled to a capacity ceiling ("learns less"):** Full fine-tuning learns weight perturbations with an effective rank **10–100$\times$ greater** than typical LoRA configurations (`2405.09673`, Abstract & Section 4), explaining why LoRA substantially underperforms full fine-tuning on heavy domain acquisition (code/math) while matching full fine-tuning on broad multi-task instruction mixtures (`Tülu-v2-mix`). Importantly, LoRA still beats standard regularizers (weight decay and attention dropout) on forgetting and preserves **higher generation diversity** (`2405.09673`, Section 4).

**Crucial Counter-Evidence — Optimizer-Model Consistency:** A major 2026 stress-test by **Liu, Wang, and Zhang (`2605.06654`, 2026-05-07)**, *Optimizer-Model Consistency: Full Finetuning with the Same Optimizer as Pretraining Forgets Less*, challenges the assumption that LoRA inherently dominates the learning–forgetting Pareto frontier:

> "In this paper, we present an observation that full finetuning with the same optimizer as in pretraining achieves a better learning-forgetting tradeoff, i.e., forgetting less while achieving the same or better performance on the new task, than other optimizers and, possibly surprisingly, LoRA, during the supervised finetuning (SFT) stage." (`2605.06654`, Abstract)

Explicitly reproducing Biderman et al. on Llama-2-7B + MetaMathQA, Liu et al. show that Biderman's "LoRA forgets less" finding holds *when picking only the single learning rate optimal for maximum target-task learning*, but when sweeping learning rates across the full Pareto frontier, full fine-tuning using the pretraining optimizer family (e.g., AdamW on an AdamW-pretrained model) achieves a **strictly better learning–forgetting tradeoff than LoRA** (`2605.06654`, Appendix A.2). This exposes a critical methodological confounder in much of the 2023–2024 LoRA literature: part of full fine-tuning's "catastrophic forgetting" was optimizer/learning-rate mismatch rather than an intrinsic flaw of full-rank updates.

---

### 3.3 The Spectral Mechanism: Intruder Dimensions, Rank-1 vs. Higher Rank, and the 2026 Spectral Law

If LoRA freezes $W_0$ and updates only a low-rank product $\frac{\alpha}{r}BA$, *why* does it still cause forgetting—and why does rank behave non-monotonically across single-task vs. continual-learning settings?

**Shuttleworth, Andreas, Torralba, and Sharma (`2410.21228`, first version 2024-10-28, latest 2025-10-22)**, *LoRA vs Full Fine-tuning: An Illusion of Equivalence*, provide the mechanistic breakthrough. Analyzing the SVD of $W_{\text{tuned}} = W_0 + \frac{\alpha}{r}BA$ vs. full fine-tuning across RoBERTa and LLaMA-2-7B, they discover that even when LoRA and full fine-tuning reach **identical downstream accuracy**, their weight spectra are structurally alien:

> "weight matrices trained with LoRA have new, high-ranking singular vectors, which we call *intruder dimensions*, while those trained with full fine-tuning do not. Further, we extend the finding that LoRA forgets less than full fine-tuning and find its forgetting is vastly localized to the intruder dimension -- by causally intervening on the intruder dimensions by changing their associated singular values post-fine-tuning, we show that they cause forgetting. Moreover, scaling them down significantly improves modeling of the pre-training distribution with a minimal drop in downstream task performance." (`2410.21228`, Abstract)

This directly resolves the **Rank-1 vs. Higher-Rank paradox**:
- **Single-task adaptation (low rank = fewer parameters updated, but sharper spectral spikes):** At matched downstream accuracy, **lower ranks ($r=1, 2, 4, 8$) concentrate the entire task update into fewer singular directions**, forcing larger singular values along directions orthogonal to $W_0$—creating *more* or *stronger* intruder dimensions than high-rank LoRA ($r=64, 256$) or full fine-tuning.
- **Continual / sequential learning (low-rank LoRA forgets MORE than full fine-tuning):** When fine-tuning sequentially across 6 tasks on RoBERTa, Shuttleworth et al. report:
  > "In it, we find that when all our models are trained to similar accuracy, lower ranks of LoRA, which coincide with more intruder dimensions, forget more of their previously learned tasks than higher ranks of LoRA and full fine-tuning." (`2410.21228`, Continual Learning)
  > "**LoRA accumulates intruder dimensions, while full fine-tuning does not.** The pre-trained structure of the model degrades across tasks trained on." (`2410.21228`, Fig. caption)

In July 2026, **Peng Xie (`2607.23711`, 2026-07-26)**, *The Intruder Threshold: A Spectral Law for LoRA Fine-Tuning*, turned Shuttleworth's qualitative discovery into a parameter-free spectral law validated across **7 base-model architectures** (four dense Transformer families, a state-space model Mamba, an MoE model, and an encoder-decoder FLAN-T5; 18 adapters, 9,840 layer scans, plus 6 third-party adapters including QLoRA):

> "We derive a per-layer critical update strength $s^\ast = \bar\theta / (\gamma \sigma_1(BA))$, computed from the measured spectrum of $W$ alone through the rectangular spiked-deformation transform... the law localizes the empirical threshold within a factor of two on $82\%$ of layers, separates intruder-bearing from intruder-free layers at deployment with a mean AUC of $0.89$, holds unchanged on six third-party adapters, and predicts where WikiText-2 perplexity begins to degrade... Full fine-tuning disperses its update far below the threshold of every layer, which resolves the asymmetry between LoRA and full fine-tuning. Norm-matched interventions confirm that threshold-crossing layers, rather than update magnitude, carry the forgetting, and a spike-budget rule derived from the thresholds, requiring one SVD and no validation sweeps, reduces forgetting by $62\%$ on the most fragile model at no task cost." (`2607.23711`, Abstract)

Meanwhile, **Brady Steele (`2603.02224`, 2026-02-10)**, *Subspace Geometry Governs Catastrophic Forgetting in Low-Rank Adaptation*, reconciles why rank sometimes strongly affects forgetting (Biderman `2405.09673`, Shuttleworth `2410.21228`) and sometimes barely matters:

> "Our central finding is that forgetting is governed by a simple geometric law: $\mathcal{F} = \alpha(1 - \cos^2\theta_{\min}) + \beta$, where $\theta_{\min}$ is the minimum principal angle between task gradient subspaces. This formulation reveals an approximate rank-invariance property, at high subspace angles, forgetting becomes largely independent of the adapter rank (coefficient of variation $\approx 0.8\%$ in controlled synthetic settings; CV $\approx 10$-$19\%$ on real benchmarks)... we show that rank affects forgetting only when task subspaces are similar (low angle), while orthogonal methods like O-LoRA provide minimal benefit when natural orthogonality is already high." (`2603.02224`, Abstract)

**Synthesis on Rank-1 vs. Higher Rank:** Rank-1 is *not* a free anti-forgetting shield. When tasks are dissimilar (high principal angle), rank barely changes cross-task forgetting; when tasks overlap (low angle) or when low rank is pushed hard to match full-FT accuracy, low rank ($r=1\text{–}8$) concentrates update norm into a single spike that punches above the per-layer intruder threshold $s^\ast$, degrading pretrained perplexity and accelerating sequential forgetting.

---

### 3.4 When Does LoRA Interfere Across Specialties? Merging vs. Soft Routing vs. Hard Routing

Veritas trains **one LoRA per specialty**. Does that avoid cross-specialty interference? The literature gives a razor-sharp conditional answer: **yes if adapters are strictly isolated or hard-routed at unit scale; no if they are merged, sequentially stacked, or soft-blended.**

1. **Sequential Training on One LoRA Fails:** As shown by Shuttleworth (`2410.21228`) and Luo et al. (`2308.08747`, *An Empirical Study of Catastrophic Forgetting in Large Language Models During Continual Fine-tuning*), continual instruction tuning causes severe forgetting that *intensifies with model scale* (1B to 7B) across domain knowledge, reasoning, and reading comprehension.
2. **Naive Adapter Merging & The Orthogonality Illusion:** Many practitioners assume that if Specialty LoRA A and Specialty LoRA B are orthogonal in parameter space, summing or merging them is interference-free. **Zhang et al. (`2510.03262`, first version 2025-09-26, latest 2025-10-08)**, *Rethinking Inter-LoRA Orthogonality in Adapter Merging: Insights from Orthogonal Monte Carlo Dropout*, directly refutes this:
   > "guarantees that merged LoRA modules remain orthogonal and thus free from direct interference. However, empirical analysis reveals that such orthogonality does not lead to the semantic disentanglement highlighted in prior work on compositional adaptation. This finding suggests that inter-LoRA orthogonality alone may be insufficient for achieving true [disentanglement]." (`2510.03262`, Abstract/Discussion)
   Even when merging works—as in **Prabhakar et al. (`2410.13025`, 2024-10-16; COLING 2025 Industry)**, *LoRA Soups: Merging LoRAs for Practical Skill Composition Tasks*—simple weight averaging fails badly, requiring learned weighted **concatenation (CAT)** of adapters (which beats prior model-merging methods by **43%** and data-mixing by **12%** on math-word skill composition, while still needing a validation/optimization phase to learn composition weights).
3. **Soft MoE Routing Breaks Frozen LoRAs — Hard Unit-Scale Routing Preserves Them:** **Molavi et al. (`2606.31413`, first version 2026-06-30, latest 2026-07-30)**, *Learning to Select, Not Relearn: Hard-Routed Mixtures of Reasoning LoRAs*, directly tests composing independently trained frozen specialty LoRAs:
   > "for frozen pretrained adapters, soft weighted combinations can change the unit-scale additive update under which each LoRA module was originally trained... Unlike LoRAMixer, which retrains the already-trained experts to compensate for the scaling mismatch introduced by soft routing, our architecture preserves the original LoRA formulation and therefore only learns expert selection while keeping the experts frozen." (`2606.31413`, Abstract & Section 5.2)
   Remarkably, Molavi et al. show that even soft-routing mixtures naturally collapse most routing mass onto a single expert—confirming that **hard top-1 unit-scale selection** (activating one specialty LoRA intact per token or per request) preserves frozen expert behavior without cross-specialty interference or expert retraining. Similarly, **Dou et al. (`2312.09979`, 2023-12-15)**, *LoRAMoE: Alleviate World Knowledge Forgetting in Large Language Models via MoE-Style Plugin*, prevents world-knowledge collapse during large-scale SFT (3M instructions) by freezing the base model and partitioning LoRA experts so dedicated experts preserve base world knowledge while task experts specialize.

---

### 3.5 Orthogonal & Sparse Methods: Pushing Beyond Standard LoRA

If standard LoRA still causes intra-adapter forgetting when active, can orthogonal or sparse adaptation eliminate it? Four distinct families in our corpus address this:

| Method | Paper ID & Date | Mechanism | Key Empirical Result & Tradeoff |
|---|---|---|---|
| **O-LoRA** | `2310.14152` (2023-10-22) | Constrains new task LoRA subspaces to be orthogonal to previous task LoRA subspaces | Strong replay-free continual learning; preserves unseen-task generalization. **Limitation** (noted by authors & Steele `2603.02224`): capacity saturates at hundreds of tasks and offers minimal gain when tasks are already naturally orthogonal. |
| **InfLoRA** | `2404.00228` (2024-03-30) | Designs low-rank subspaces via gradient projection (GPM/DualGPM) to eliminate interference between new and old tasks | Reduces continual-learning interference without storing raw data, effectively reparameterizing the update inside an interference-free subspace. |
| **OPLoRA** | `2510.13003` (2025-10-14) | Double-sided orthogonal projection $P_L = I - U_k U_k^\top$, $P_R = I - V_k V_k^\top$ removing updates from the top-$k$ SVD subspace of frozen $W_0$ | Mathematically guarantees exact preservation of top-$k$ pretrained singular triples on LLaMA-2 7B & Qwen2.5 7B across commonsense, math, and code. **Challenge:** assumes critical knowledge lives only in top-$k$ singular directions. |
| **PALoRA** | `2605.24549` (2026-05-23) | First trains a Singular Value Fine-Tuning (SVF) probe to locate *distributed* reasoning-critical directions across the full spectrum, then projects factual LoRA updates orthogonally | Directly challenges OPLoRA's top-$k$ assumption: *"information essential for reasoning is not localized only in dominant singular directions, but is instead distributed across the singular spectrum."* Preserves reasoning during factual injection. |
| **Sparse Memory Finetuning (SMF)** | `2510.15103` (2025-10-16) & `2605.03229` (2026-05-04) | Inserts Product Key Memory layers and updates *only* the sparse memory value rows activated by the current batch (TF-IDF or KL slot selection) | **Dramatic forgetting reduction:** On NaturalQuestions after learning new facts, F1 drops **89%** (full FT), **71%** (LoRA), vs. **11%** (SMF) at equal new-fact acquisition (`2510.15103`). On MedMCQA with Qwen-2.5-0.5B (`2605.03229`), additive SMF gains $+2.5$ pp (vs. $+4.6$ pp LoRA, $+5.4$ pp full FT) while holding WikiText perplexity and TriviaQA within $\sim 1$ point of base. |

The **SMF finding (`2510.15103`, `2605.03229`)** exposes *why* standard LoRA cannot achieve zero intra-adapter forgetting: as Gupta et al. (`2605.03229`, Conclusion) state cleanly, *"LoRA adapters affect every input on every step, whereas sparse memory updates only the small subset of value rows selected by retrieval."* Because a dense low-rank matrix $BA$ applies globally to every token routed through that layer, any input outside the specialty's narrow training distribution still gets perturbed by $BA$—especially along intruder directions.

---

### 3.6 Capability Forgetting vs. Style/Format Forgetting

A critical analytical error in informal LoRA discussions is treating "forgetting" as monolithic. Across the corpus, **style/format drift and deep capability/knowledge erosion behave differently**:

1. **World Knowledge & Factual Recall (Highly Vulnerable Even Under LoRA):**
   - **Lin et al. (`2510.15103`)** show that learning new facts via LoRA still erodes **71%** of NaturalQuestions F1 (compared to 89% under full FT).
   - **Dou et al. (`2312.09979`, LoRAMoE)** demonstrate that scaling up instruction-tuning data causes severe collapse on Closed-Book QA (world knowledge) even when using LoRA, because SFT overwrites parametric knowledge retrieval pathways unless experts are explicitly partitioned.
   - **Gupta et al. (`2605.03229`)** separately probe language-modeling fluency (WikiText-103 perplexity) and open-domain factual recall (TriviaQA), showing that both LoRA and full fine-tuning induce measurable drift on *both* probes when adapting to medical MCQA.
2. **Reasoning Capabilities (Distributed Across the Spectrum, Vulnerable to Both Factual SFT and Unconstrained LoRA):**
   - **PALoRA (`2605.24549`)** proves that reasoning capabilities are *distributed across the singular spectrum* of MLP weights—meaning a factual-specialty LoRA can silently degrade multi-step reasoning even if top-$k$ pretrained singular vectors are left untouched.
   - **Biderman et al. (`2405.09673`)** show that **code IFT degrades commonsense/scientific reasoning (HellaSwag, WinoGrande, ARC-C) far more severely than math CPT** (full FT drops to 0.414 vs. LoRA $r=64$ at 0.509 on Magicoder), indicating that *format/instruction shift* (IFT) amplifies apparent capability loss far more than domain continued pretraining (CPT).
3. **Generation Style & Diversity (Where LoRA Retains a Genuine Advantage):**
   - **Biderman et al. (`2405.09673`)** find that LoRA preserves noticeably **greater generation diversity** than full fine-tuning, which collapses output distributions more aggressively toward the fine-tuning corpus's surface style.
   - **Shuttleworth et al. (`2410.21228`)** show that scaling down intruder singular values post-hoc restores pretraining language-modeling perplexity with minimal downstream accuracy drop—implying that a substantial portion of LoRA's apparent "forgetting" on general text is **reversible spectral perturbation** (distribution/style shift induced by oversized intruder spikes) rather than permanent erasure of base circuits (since $W_0$ itself was never overwritten!).

---

## 4. Credibility & Regurgitation Assessment

A Veritas-grade review must separate robust, replicated findings from hype, single-lab artifacts, and literature regurgitation:

- **The "LoRA Prevents Forgetting" Regurgitation Trap:** Numerous applied PEFT papers (2023–2026) casually cite Hu et al. (`2106.09685`) or Biderman et al. (`2405.09673`) as proof that "LoRA avoids catastrophic forgetting." In reality, Hu et al. never evaluated forgetting, and Biderman et al. explicitly titled their paper *LoRA **Learns Less** and Forgets Less*—showing the benefit comes largely from a lower-capacity update that underperforms full FT on hard domains and nearly disappears on math at $r=256$.
- **High-Credibility Core (Replicated & Mechanistic):**
  - **Biderman et al. (`2405.09673`)**: Peer-reviewed (TMLR Featured Certification, Aug 2024), open checkpoints, exhaustive learning-rate sweeps across both CPT (20B tokens) and IFT (100K pairs).
  - **Shuttleworth et al. (`2410.21228`)**: Mechanistic causal interventions (not mere correlations) replicated independently by Xie (`2607.23711`) across 7 architectures and 6 third-party adapters including QLoRA.
  - **Lin et al. (`2510.15103`)**: Strong Meta/UW author group; striking 89% vs. 71% vs. 11% NQ F1 comparison, later independently re-implemented on a different base model (Qwen-2.5-0.5B) by Gupta et al. (`2605.03229`).
- **Preprint & Scale Caveats (Treat with Measured Caution):**
  - **Liu et al. (`2605.06654`, Optimizer-Model Consistency)** is a May 2026 preprint whose pretraining experiments are mostly on small models (GPT-2) plus Llama-2-7B SFT; the authors candidly note scale limits and theoretical approximations. Nevertheless, its reproduction of Biderman's Llama-2-7B MetaMathQA result is a serious warning against single-LR comparisons.
  - **Steele (`2603.02224`)** is a single-author Feb 2026 preprint validated on synthetic tasks, ViT Split-CIFAR100, and RoBERTa GLUE—not 7B+ autoregressive LLMs—so its exact rank-invariance CV (10–19%) should not be extrapolated blindly to 70B+ LLMs.
  - **Xie (`2607.23711`)** uses a pre-specified falsification protocol across 9,840 layer scans on 7B–8B models, which is unusually rigorous for a preprint, though most own-trained adapters used a single seed and fixed $\alpha=2r$.
  - **Gupta et al. (`2605.03229`)** explicitly labels itself a work-in-progress at 0.5B scale; its value is corroborating Lin et al. (`2510.15103`), not establishing frontier scaling laws.

---

## 5. Implications for Veritas Multi-Specialty LoRAs

How does Shawn Churchel's Veritas architecture—**one LoRA per specialty, frozen base weights, rejecting "name coat" roleplay**—hold up under this evidence?

### 5.1 Where Veritas's Claim Holds Strongly
1. **True Inter-Specialty Isolation:** Because base weights $W_0$ remain strictly frozen and each specialty $k$ owns a separate adapter $\Delta W_k = \frac{\alpha}{r}B_k A_k$, training or updating Specialty $k$ causes **literally zero weight interference** with Specialty $j$ ($j \neq k$) or with the unadapted base model (`2106.09685`; `2606.31413`). This directly avoids the sequential intruder-dimension accumulation that ruins single-adapter continual learning (`2410.21228`).
2. **Real Specialization vs. "Name Coat" Roleplay:** Hu et al. (`2106.09685`), Biderman et al. (`2405.09673`), and Molavi et al. (`2606.31413`) confirm that specialty LoRAs amplify under-emphasized domain subspaces and lock in domain reasoning/formatting behaviors that frozen prompt-only personas cannot reliably sustain across distribution shifts.

### 5.2 Where Veritas Faces Real Failure Modes (and How to Harden Against Them)
1. **Intra-Adapter Base Forgetting Is Still Real:** When Specialty LoRA $k$ is active, the deployed model is $W_0 + \Delta W_k$—and *every* token in that specialist's session passes through $\Delta W_k$. If $\Delta W_k$ was trained aggressively (especially via narrow IFT or factual injection), it can suffer up to **71% factual recall drop** on out-of-specialty queries (`2510.15103`) and erode general reasoning (`2405.09673`; `2605.24549`). **Veritas must never assume an active specialty LoRA retains full generalist competence.**
2. **Do NOT Naively Merge or Soft-Blend Specialty LoRAs:** Merging two specialty adapters—even orthogonal ones—does not guarantee semantic disentanglement (`2510.03262`), and soft MoE weighting breaks the unit-scale additive regime under which frozen LoRAs were trained (`2606.31413`). **Architectural rule for Veritas:** use **hard top-1 adapter routing / hot-swapping** (one specialty LoRA active at unit scale per specialist call or routed segment, per Molavi et al. `2606.31413`), and fall back to the unadapted base model (or a dedicated generalist/world-knowledge adapter, per LoRAMoE `2312.09979`) for out-of-domain queries. If two specialties *must* be composed, use learned weighted concatenation (CAT, `2410.13025`) rather than naive addition.
3. **Avoid Aggressive Ultra-Low-Rank ($r=1\text{–}4$) Spikes:** Forcing a tiny rank to fit a complex specialty concentrates update norm into high-magnitude intruder dimensions (`2410.21228`; `2607.23711`). Use moderate ranks ($r=16\text{–}64$ across all linear layers, attention + MLP, per `2405.09673`) and monitor per-layer spectral ratios against Xie's intruder threshold $s^\ast = \bar\theta / (\gamma \sigma_1(BA))$ (`2607.23711`).
4. **Apply Post-Hoc or Training-Time Spectral Guardrails:** Because intruder dimensions drive LoRA forgetting disproportionately, Veritas can harden specialty adapters at near-zero cost using **Xie's SVD spike-budget rule** (`2607.23711`, cutting forgetting by 62% on fragile models with no task loss), **OPLoRA** (`2510.13003`) to protect dominant base subspaces, or **PALoRA** (`2605.24549`) when injecting new specialty facts without damaging chain-of-thought reasoning.
5. **Respect the Capacity Ceiling for Deep Domains:** If a Veritas specialty requires absorbing massive new technical knowledge (analogous to 20B-token code/math CPT in Biderman `2405.09673`), standard low-rank LoRA will underperform full fine-tuning ("learns less"). For those flagship domains, either use higher-rank LoRA ($r=64\text{–}256$) with spectral clipping, or consider sparse memory layers (`2510.15103`) / optimizer-consistent full fine-tuning (`2605.06654`) only if maintaining a separate checkpoint is justified.

---

## 6. Limitations

1. **Commons Provenance:** All 17 papers were read from the local arXiv CS commons snapshot (`the local arXiv computer science commons database`) and remain formally `UNVERIFIED` until a CI walks their paths per the local commons loadout notes.
2. **Model-Scale Gap:** Most controlled forgetting benchmarks in the 2023–2026 literature evaluate 0.5B–8B models (RoBERTa, GPT-2, Qwen-2.5-0.5B/7B, Llama-2-7B, Mistral-7B, FLAN-T5). Whether the exact forgetting ratios (e.g., 71% vs. 89% in Lin et al., or optimizer-consistency gains in Liu et al.) hold identically at 70B–400B+ frontier scale is not yet established in this corpus.
3. **Evaluation Heterogeneity:** Forgetting is measured inconsistently across papers—multiple-choice commonsense logits (HellaSwag/WinoGrande/ARC-C), WikiText perplexity, NaturalQuestions F1, TriviaQA substring match, or sequential GLUE accuracy—preventing a single unified meta-analytic effect size.
4. **No Empirical Veritas Benchmark Run:** This paper synthesizes published literature; it does not execute live fine-tuning runs on Shawn's specific base model or specialty corpora.

---

## 7. References (Full-Text Read from `the local arXiv computer science commons database`)

All entries below were verified from full decompressed `paper_text` in `the local arXiv computer science commons database` (status: `UNVERIFIED` pending CI walk):

1. **Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., & Chen, W. (2021).** *LoRA: Low-Rank Adaptation of Large Language Models.* arXiv:`2106.09685` (first: 2021-06-17; latest: 2021-10-16).
2. **Yun Luo and Zhen Yang and Fandong Meng and Yafu Li and Jie Zhou and Yue Zhang (2023).** *An Empirical Study of Catastrophic Forgetting in Large Language Models During Continual Fine-tuning.* arXiv:`2308.08747` (first: 2023-08-17; latest: 2025-01-05).
3. **Wang, X., Chen, T., Ge, Q., Xia, H., et al. (2023).** *Orthogonal Subspace Learning for Language Model Continual Learning (O-LoRA).* arXiv:`2310.14152` (first: 2023-10-22).
4. **Dou, S., Zhou, E., Liu, Y., Gao, S., Zhao, J., Shen, W., et al. (2023).** *LoRAMoE: Alleviate World Knowledge Forgetting in Large Language Models via MoE-Style Plugin.* arXiv:`2312.09979` (first: 2023-12-15; latest: 2024-03-08).
5. **Liang, Y.-S., & Li, W.-J. (2024).** *InfLoRA: Interference-Free Low-Rank Adaptation for Continual Learning.* arXiv:`2404.00228` (first: 2024-03-30; latest: 2024-04-03).
6. **Biderman, D., Portes, J., Gonzalez Ortiz, J. J., Paul, M., Greengard, P., Jennings, C., King, D., Havens, S., Chiley, V., Frankle, J., Blakeney, C., & Cunningham, J. P. (2024).** *LoRA Learns Less and Forgets Less.* arXiv:`2405.09673` (first: 2024-05-15; latest: 2024-09-20; TMLR Featured Certification).
7. **Prabhakar, A., Li, Y., Narasimhan, K., Kakade, S., Malach, E., & Jelassi, S. (2024).** *LoRA Soups: Merging LoRAs for Practical Skill Composition Tasks.* arXiv:`2410.13025` (first: 2024-10-16; latest: 2024-12-02; COLING 2025 Industry).
8. **Shuttleworth, R., Andreas, J., Torralba, A., & Sharma, P. (2024).** *LoRA vs Full Fine-tuning: An Illusion of Equivalence.* arXiv:`2410.21228` (first: 2024-10-28; latest: 2025-10-22).
9. **Zhang, A., Ding, X., Wang, H., McDonagh, S., & Kaski, S. (2025).** *Rethinking Inter-LoRA Orthogonality in Adapter Merging: Insights from Orthogonal Monte Carlo Dropout.* arXiv:`2510.03262` (first: 2025-09-26; latest: 2025-10-08).
10. **Yifeng Xiong, Xiaohui Xie (2025).** *OPLoRA: Orthogonal Projection LoRA Prevents Catastrophic Forgetting during Parameter-Efficient Fine-Tuning.* arXiv:`2510.13003` (first: 2025-10-14; latest: 2025-11-08).
11. **Lin, J., Zettlemoyer, L., Ghosh, G., Yih, W.-T., Markosyan, A., Berges, V.-P., & Oğuz, B. (2025).** *Continual Learning via Sparse Memory Finetuning.* arXiv:`2510.15103` (first: 2025-10-16).
12. **Steele, B. (2026).** *Subspace Geometry Governs Catastrophic Forgetting in Low-Rank Adaptation.* arXiv:`2603.02224` (first: 2026-02-10).
13. **Gupta, P., Shah, G., Goyal, S., & Kanchi, A. (2026).** *Sparse Memory Finetuning as a Low-Forgetting Alternative to LoRA and Full Finetuning.* arXiv:`2605.03229` (first: 2026-05-04; latest: 2026-06-08).
14. **Liu, Y., Wang, J., & Zhang, T. (2026).** *Optimizer-Model Consistency: Full Finetuning with the Same Optimizer as Pretraining Forgets Less.* arXiv:`2605.06654` (first: 2026-05-07).
15. **Mustafa Hayri Bilgin, Mariam Barry, Albert Bifet, Azzedine Idir Ait Said, Soumya Banerjee (2026).** *PALoRA: Projection-Adaptive LoRA for Preserving Reasoning in Large Language Models.* arXiv:`2605.24549` (first: 2026-05-23).
16. **Molavi, S. A., Su, Z., Hu, Y., Mashhadi, P. S., Byttner, S., & Tiwari, P. (2026).** *Learning to Select, Not Relearn: Hard-Routed Mixtures of Reasoning LoRAs.* arXiv:`2606.31413` (first: 2026-06-30; latest: 2026-07-30).
17. **Xie, P. (2026).** *The Intruder Threshold: A Spectral Law for LoRA Fine-Tuning.* arXiv:`2607.23711` (first: 2026-07-26).

---

## 8. Veritas Stamp (Walked vs. Unverified)

- **Walked (Direct Local Read-Only Full-Text Inspection):**
  - `the local commons loadout notes` and `the local arXiv commons notes` read directly.
  - `the local arXiv computer science commons database` queried read-only (`?mode=ro`, `PRAGMA query_only=ON`); full LaTeX `paper_text` decompressed from the local full-text store and directly verified for all **17 cited arXiv papers** (`2106.09685`, `2308.08747`, `2310.14152`, `2312.09979`, `2404.00228`, `2405.09673`, `2410.13025`, `2410.21228`, `2510.03262`, `2510.13003`, `2510.15103`, `2603.02224`, `2605.03229`, `2605.06654`, `2605.24549`, `2606.31413`, `2607.23711`).
  - `the local arXiv math commons database` checked read-only (0 relevant LoRA forgetting papers).
  - No writes to other local stores; sole output written to `papers/swarm-research/grok/02_lora_catastrophic_forgetting.md`.
- **Unverified (`UNVERIFIED`):**
  - Per the local commons loadout notes ("Everything in the commons is unverified until a CI walks its path"), all underlying arXiv records in the commons database carry `UNVERIFIED` provenance status until independently CI-walked against upstream canonical sources.
  - Empirical transfer of these 0.5B–8B literature findings to Veritas's specific production base model, specialty datasets, and routing harness remains `UNVERIFIED` until benchmarked directly.
