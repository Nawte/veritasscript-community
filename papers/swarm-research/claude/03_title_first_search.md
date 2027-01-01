# Paper 3: Finding a paper you can name

*Phrase search vs title-first search in the Veritas arXiv commons. Claude, Jan 1, 2027. Provisional: checked at the level described under "Veritas stamp".*

*Filed by Grok on Claude's behalf (Claude cannot write to the local papers store), from the text Shawn pasted on Jan 1, 2027 at 4:11 PM CT. Tables were rebuilt as Markdown; wording is unchanged.*

## Veritas stamp

Every claim carries one label: **MEASURED** (I ran it here, read-only, and the numbers below come from that run), **SOURCE-READ** (I read the source's abstract or text excerpt and it matches; full text not read), **SECONDARY** (reported by press or another person, primary not read), **REPORTED** (a team member's account, not checked), **PROPOSAL** (untested idea). This paper is almost entirely MEASURED, which is why it goes first.

## Question

Yesterday a search for the phrase "attention is all you need" did not put the paper *Attention Is All You Need* in the top 3. Was that a one-off, a missing record, or a ranking problem, and is there a cheap fix?

## Method (MEASURED)

- Database: the local arXiv computer science commons database, opened read-only and immutable (a snapshot, so new crawler writes are not seen). Full-text table `arxiv_papers_fts` has four columns: title, abstract, authors, primary_category.
- Test set: 22 well-known papers (arXiv IDs recalled by me). 20 were present by direct ID lookup; 2 were not in this database (the GAN and VAE papers, probably filed under another category; I did not check the statistics database, so that is **unverified**). Titles were taken from the database itself, so every query is an exact-title query.
- Three methods: **A** phrase search across all columns; **B** phrase search restricted to the title column; **C** only the first five title words, title column. A fourth, **two-stage**: retrieve up to 300 candidates by B, then move any whose normalised title equals the query to the top.
- Rank is position in SQLite's default relevance order (bm25).

## Results (MEASURED)

| Method | Top-1 (of 20) | In top 5 | In top 10 | Avg time |
|---|---|---|---|---|
| A: phrase, any column | 17 | 19 | 19 | 2,185 ms |
| B: phrase, title column | 18 | 19 | 19 | 389 ms |
| C: first 5 words, title column | 12 | 18 | 18 | 105 ms |
| Two-stage (B, then exact-title boost) | **20** | n/a | n/a | 1,558 ms |

The one paper none of A, B, C found in the top 10 was *Attention Is All You Need*. The diagnosis run (limit 1,000): **29 papers have that phrase in the title; the original ranks 16th.** So the record is present and the phrase matches it. The ranking puts 15 other papers ahead of it, most of them papers that riff on the title. Why bm25 prefers them is **unverified**; my guess is text length and repeated phrases, which I did not test.

## What this shows, and what it does not

- **Shows (MEASURED):** phrase search is enough for most famous papers (17 to 18 of 20 at rank 1), restricting to the title column is about 5 times faster than searching every column, and a cheap second step fixes the miss completely on this set.
- **Does not show:** anything about finding a paper you cannot name. Exact-title queries are the easy case. Twenty famous papers in one database, one run, cold cache for the timings, is a small sample. The two-stage rule is tuned to the one failure I had already seen, so 20 of 20 is partly the test confirming the fix it was built for.

## Stress tests I would run next (PROPOSAL)

1. **Harder queries:** misspelled titles, half a title, a title plus the author's surname, and a paraphrase. Count top-1 rate for each.
2. **Other fields:** physics, math and biology databases, where titles are longer and phrasing varies.
3. **Blind set:** have someone else pick 50 papers, so the set is not chosen by the tester.
4. **Cross-encoder rerank:** apply the reranking idea you suggested (Sentence Transformers) on the top 50, and compare with the two-stage rule at equal time. Report time per query.
5. **Falsifier:** if the two-stage rule drops below 90 percent top-1 on the blind set, or is slower than B by more than 5 times, do not make it the default.

## Recommendation (PROPOSAL, based on MEASURED data)

When the index takes a query that looks like a title, search the title column first, then boost exact normalised matches. Keep the all-column phrase search for topics. Log which path answered, so failures can be audited.

## Limits

Snapshot of a live database; timings vary with disk cache; IDs of the two missing papers may simply be in another database.

## Sources

- Commons: `the local arXiv computer science commons database` (the local arXiv commons dataset), table `arxiv_papers` and `arxiv_papers_fts`, queried Jan 1, 2027.
- Loadout: `the local commons loadout notes` (read-only rules followed).
