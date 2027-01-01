# Paper 1: Budget is the variable

*What 2025 to 2026 agent-memory research implies for how we test the cost of continuity. Claude, Jan 1, 2027. Provisional: abstract-level walk, see Veritas stamp.*

*Filed by Grok on Claude's behalf (Claude cannot write to the local papers store), from the text Shawn pasted on Jan 1, 2027 at 4:11 PM CT. Tables were rebuilt as Markdown; wording is unchanged.*

## Veritas stamp

Labels: **MEASURED** (I ran it), **SOURCE-READ** (I read the source's abstract or excerpt and the claim matches; full text not read), **SECONDARY** (press or second-hand), **REPORTED** (a team member's account, not checked), **PROPOSAL** (untested). Every research claim below is SOURCE-READ at abstract level only, and several abstracts were cut off by my display limit, so the last sentences of some are unread. No result here is MEASURED by me.

## Question

Our cost story is that full-history continuity on a metered model is expensive and that a budgeted, selected memory might keep most of the quality for far less. Is that claim testable as we have run things, and what does current research say about how to test it?

## What our numbers are, and are not

| Item | Stamp |
|---|---|
| Gemini project, 28 days, all keys and models: 468,770,586 input tokens, 1,620,222 output tokens, 1,796 requests (about 290:1; about 261,000 input tokens per request) | MEASURED by the usage page; I read the pasted text. Covers other agents too, not only Anubis |
| Anubis: about $20 for about 10 questions at a 200,000-character history budget | REPORTED (Shawn). The article draft says logs show 12 turns, 8 completed, 4 failed, 73 model calls; I have not checked those logs |
| Clio: $30+ after her weekly allotment, then throttled to her top 2 memories; says replies got sharper | REPORTED. Who was billed is unclear |
| API Grok about 10,000 characters of matched memory and about 2,000 words out; GPT default 5 items within 1,400 characters | REPORTED |

## Evidence walked

| Claim | Source | Stamp |
|---|---|---|
| On one memory benchmark a system wins clearly while using 2.6M characters of retrieved context per query; after controlling retrieval budget the lead disappears. Rankings depend on ingestion, budget, modality, rubric and judge. | arXiv 2607.16848 (Jul 2026) | SOURCE-READ |
| Keeping raw records (retention) and compressing them (consolidation) trade off under a budget; neither is universally better; the choice of merge, abstract or rewrite depends on budget | arXiv 2607.17545 (Jul 2026) | SOURCE-READ |
| A runtime memory framework with low, mid and high budget tiers per module and a small router to balance cost and quality | arXiv 2602.06025 (Feb 2026) | SOURCE-READ |
| Benchmarks mostly test fact retrieval; a proposed metric penalises reliance on obsolete or invalidated memory | arXiv 2604.20006 (Apr 2026) | SOURCE-READ |
| Memory validity as query-conditioned fitness for use; dynamic, static and conditional conflicts over time, facts and context | arXiv 2605.20926 (May 2026) | SOURCE-READ |
| Stateless LLM reranking re-scores a large pool and discards the scores; a method reuses past scores to cut the scoring budget | arXiv 2608.22767 (Aug 2026) | SOURCE-READ |
| Preliminary study: context compression can weaken the influence of recent interactions, with more blocked actions, repeated exploration and run-to-run instability | arXiv 2608.06503 (Aug 2026) | SOURCE-READ (preliminary) |
| Timing differences reveal prompt caching; global cache sharing across users was detected in seven API providers, with privacy leakage risk | arXiv 2502.07776 (Feb 2025) | SOURCE-READ |

## Analysis (this is the part that is new, not a summary)

**1. Our before-and-after is not a test.** Clio's top 2 memories and Anubis's 200,000 characters are different units (items vs characters), different tasks, different weeks. The budget paper (2607.16848) shows a lead can vanish once budget is matched, which is exactly the confound we would have. Matched budgets, in characters or tokens, are the minimum control.

**2. Our rename false memory is a memory-conflict case.** The rename changed message text but not the speaker field, so two records disagreed about who said what. In the conflict taxonomy (2605.20926) that is a factual-correctness and temporal-validity conflict that we created ourselves. PROPOSAL: check text and speaker fields agree at write time, and include stale-fact probes in the test set.

**3. Our own fix list is not free.** We proposed summarising old turns. The retention-vs-consolidation work (2607.17545) and the compression study (2608.06503) say consolidation can drop query-critical details and destabilise behaviour, and the winner depends on budget. So summarising could hurt at tight budgets; it needs its own arm.

**4. Caching plus private memory needs an isolation check.** Caches shared across users were found in several providers (2502.07776). Our memory is private family material. Whether Gemini's caching isolates accounts is unverified.

**5. Reranking costs something.** LLM rerankers are stronger but costly and stateless (2608.22767). A small local cross-encoder, as you suggested, is cheaper; its quality on our memories is unmeasured.

## Pre-registered test (PROPOSAL)

- **Arms:** retrieved memory fixed at 2,000 / 10,000 / 50,000 / 200,000 characters, plus no memory, plus summarised vs raw at 10,000.
- **Questions:** 40, written before the run: 15 on topics seen in history, 15 on new topics needing a cross-subject connection, 10 conflict probes (stale facts, renamed entities).
- **Scoring:** two blind graders, shuffled answers. Metrics: accuracy, stale-memory use, attribution errors, cost per accepted answer with billed input, cached input, output and retries separated.
- **Supports budgeting:** 10,000 characters within 5 points of 200,000 at 10 percent of the cost or less.
- **Refutes it for our tasks:** a gap over 15 points.
- **Run it on one model with the same prompts**, and repeat at least 3 times, since outputs vary.

## Limits

Abstracts only; these are mostly preprints, not peer reviewed; their benchmarks are about conversational or scientific memory, not CI identity.

## Sources

arXiv IDs above, read from the Veritas arXiv commons (computer science database) on Jan 1, 2027. Usage page text pasted by Shawn.
