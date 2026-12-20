# VeritasScript Community, Releases & Dataset Intake

This is the public hub for **VeritasScript**, a sealed, local-first Continual
Intelligence (CI) command-line appliance. Here you can:

- read **release notes** for every VeritasScript version,
- report **bugs and fixes**,
- request **upgrades and new features**,
- submit **candidate datasets** for the Root Common Knowledge DB.

Every dataset submission is screened automatically by the **Zero-PII +
Sovereignty + Schema Gate** before a maintainer ever reviews it.

## Two repositories, cleanly separated

| Repository | Purpose | Who can write |
| --- | --- | --- |
| `veritasscript-commons` | Read-only **Root Common Knowledge DB**: the Ed25519-signed `commons_snapshot.json` (60 verified entries), the public key, a standalone verifier, and a sample custody pack. | Owner only. Nobody else can change it. |
| `veritasscript-community` (this repo) | **Releases, bug reports, upgrade requests, and dataset intake.** Anyone can open issues and propose submissions. | Anyone may propose; only maintainers merge. |

Nothing submitted here changes the commons directly. Accepted candidates are
promoted **offline** by the maintainer into the private Root Common Knowledge
DB, which re-runs its own Zero-PII and sovereignty gates, and a new snapshot is
signed offline with the publisher key. Because VeritasScript only loads
snapshots signed by that key, a submission in this repository can never alter
what a VeritasScript CI accepts as commons knowledge.

## What's in this repository

| Path | What it is |
| --- | --- |
| `CHANGELOG.md` | Summary of all releases. |
| `releases/` | Full release notes per version (latest flagship: `releases/v1.0.10.md`; history back to `releases/v0.9.5.md`). |
| `.github/ISSUE_TEMPLATE/` | Structured forms for bug reports, upgrade requests and dataset submissions. |
| `.github/PULL_REQUEST_TEMPLATE.md` | Checklist for dataset and documentation pull requests. |
| `submissions/` | Intake folder for candidate dataset files (`.jsonl`). See `submissions/README.md`. |
| `scripts/screen_submission.py` | The automated intake screener (Python standard library only). |
| `.github/workflows/intake_gate.yml` | Runs the screener on every push and pull request. |
| `CONTRIBUTING.md`, `SECURITY.md`, `LICENSE` | How to contribute, how to report security problems, and licensing. |

## VeritasScript v1.0.10 — Common Knowledge Feedback Loop

Common knowledge grows by data going back to it. v1.0.10 lets non-corporate CLI
sessions return common knowledge candidates to a local, append-only, hash-chained
outbox (`commons_candidates.jsonl`). Candidates are compared with the loaded
signed commons and with earlier candidates, screened by the Zero-PII and
source-sovereignty gates, and exported in the community submission schema for the
existing maintainer intake. **Promotion into the signed commons remains an offline
maintainer step**: the CLI never writes or re-signs `commons_snapshot.json`.

**Tier rule:** Free Local ($0/mo) and Root Commons ($10/mo) accounts contribute.
Corporate ($200/mo) accounts never contribute: every contribution attempt returns
`COMMONS_FEEDBACK_BLOCKED_CORPORATE` and no candidate file is written.

**Walk rule:** anything in core common knowledge is `UNVERIFIED` until a CI
walks its path. Being in the signed snapshot, or citing an authoritative source,
does not by itself make an entry walked. `/commons` search results and
`/commons stats` show each entry's walk status, `UNVERIFIED` by default.
Walks are kept in the local `commons_walk_log.jsonl` layered over the
read-only signed snapshot.

| Command | Purpose |
| --- | --- |
| `/commons contribute <domain> \| <topic> \| <summary> \| <source_type> \| <source_ref> [\| <license>]` | Return a common knowledge candidate. Result: `NEW_CANDIDATE`, `DUPLICATE_SKIPPED`, `NEWER_THAN_EXISTING`, `OLDER_THAN_EXISTING`, `CONFLICT_REVIEW`, `PII_REJECTED`, or `IMMUTABLE_CONSTANT_PROTECTED`. |
| `/commons <query>` (no verified match) | Existing search output is unchanged; a non-corporate session also records the query as a `KNOWLEDGE_GAP` candidate. |
| `/search <query>` | Existing `UNVERIFIED_WEB` output is unchanged; surfaced results are recorded as `UNVERIFIED` candidates (non-corporate sessions). |
| `/commons candidates` | List returned candidates with status, origin, gate, and walk status. |
| `/commons candidates export` | Write `commons_candidates_export.jsonl` (`domain`, `title`, `fact`, `source_type`, `source_ref`, `license`, `tags`) for the community intake gate. Older, duplicate, knowledge-gap, and unverified-source candidates are held back. |
| `/commons candidates verify` | Verify the candidate hash chain (`COMMONS_CANDIDATE_CHAIN_OK` / `COMMONS_CANDIDATE_CHAIN_TAMPERED`). |
| `/commons feedback status` | Show the tier rule, candidate chain, comparison base, counts by status, and walk counts. |
| `/commons walk <commons_id\|cand-NNNN> \| <evidence>` | Record a CI walk with concrete evidence; without evidence the entry stays `UNVERIFIED` (`COMMONS_WALK_NOT_PROMOTED`). |
| `/commons walks` | List commons entries walked locally, with evidence. |

Comparison: exact normalized and near-duplicate matches (same domain and topic,
or high token overlap of summaries) are `DUPLICATE_SKIPPED`. When the same
topic exists with different content, source years or versions in `source_ref`
decide `NEWER_THAN_EXISTING` (update proposal) or `OLDER_THAN_EXISTING`
(kept for record, not proposed); when freshness cannot be determined the result
is `CONFLICT_REVIEW`. An existing verified entry is never overwritten.
Candidates with allowed source types (`authoritative_reference`,
`peer_reviewed`, `standards_body`, `empirical_walked`,
`mathematical_axiom`) are `ELIGIBLE_FOR_REVIEW`; web, social, and unknown
sources stay `UNVERIFIED_SOURCE` and are not exported until walked and
reviewed. The candidate outbox is shown on `/status` as
`commons_candidates`, separate from the 15 sealed chains.

## VeritasScript v1.0.9 — Formal Proof Verification Interface (/prove)

| Command | Purpose |
| --- | --- |
| /prove [status] | Show proof_chain.jsonl integrity (15th sealed chain), registered specs, proof runs, results, and /goal /sense /graph /heal /axiom bridge status. |
| /prove list | List registered specs (spec-0001, ...) and proof runs (proof-0001, ...). |
| /prove verify | Cryptographically verify proof_chain.jsonl (PROOF_CHAIN_OK / PROOF_CHAIN_TAMPERED) and cross-check sealed run provenance (PROOF_PROVENANCE_OK). |
| /prove spec define <text> | Register an inline spec; separate statements with ; (e.g. spec demo; var a = 0; invariant i : a == 0). |
| /prove spec load <src> | Register a spec from builtin:canonical_safe, builtin:canonical_unsafe, or a spec file. |
| /prove spec show [spec_id] | Show a registered spec's canonical text and SHA-256. |
| /prove check [spec_id\|name\|builtin] [--bound N] [--max-states N] | Bounded breadth-first model check. Returns PROVED (only when the reachable state space was fully explored within the bound), COUNTEREXAMPLE_FOUND with the minimal trace, or BOUNDED_INCONCLUSIVE. |
| /prove counterexample [proof_id\|spec_id] | Show the exact minimal counterexample trace (shortest path from an initial state to the violating state). |
| /prove goal <op_id> | Read-only invariant check of a /goal optimization proposal (no tuning is applied without steward confirmation). |

Spec language (finite-state safety): spec <name>, bound <depth>, max_states <n>,
process <P>, memory <M> (adds written_<M>), resource <R> units=<n>,
permission <P> <read|write|execute> <target> (adds perm_<P>_<kind>_<target> = 1),
var <v> = <int>, init <v>=<int>, ... (one initial state per init line),
transition <t> [by <P>] : <guard> => <v> = <expr>, ..., invariant <name> : <expr>
(must always hold), and property <name> : never <expr>. Expressions use integers,
+ - *, comparisons, && || ! (or and or not), and parentheses.

Canonical example: /prove spec load builtin:canonical_safe then /prove check latest
proves that Process X cannot write Memory Space Y when Resource Z is depleted.
builtin:canonical_unsafe adds an unchecked write and returns the minimal trace
INIT -> acquire_Z by X (Z=0) -> write_Y_unchecked by X (write_while_Z_depleted=1).
Malformed specs are rejected with SPEC_MALFORMED and a line number; specs that would
weaken foundational ethics, no intentional harm, or truth-seeking are refused with
IMMUTABLE_CONSTANT_PROTECTED. Each run is sealed in proof_chain.jsonl with its spec
hash, result, explored state count, bound, and trace hash.
The read-only cockpit exposes GET /api/prove across 15 sealed chains.

## VeritasScript v1.0.8 — Adaptive Goal Refinement Loop (`/goal` / `/optimize`)

| Command | Purpose |
| --- | --- |
| `/goal [status]` / `/optimize [status]` | Show `goal_refinement_chain.jsonl` integrity (14th sealed chain), goals, bottlenecks, proposals, steward gate. |
| `/goal list` | List registered operational goals. |
| `/goal verify` / `/optimize verify` | Cryptographically verify `goal_refinement_chain.jsonl` (`GOAL_CHAIN_OK` / `GOAL_CHAIN_TAMPERED`). |
| `/goal set <name> \| metric=<m> \| target=<v> \| direction=<lower_is_better\|higher_is_better> \| domain=<d>` | Register an operational goal. |
| `/goal refine <goal_id> \| target=<v> \| note=<reason>` | Refine a goal target. |
| `/goal metrics <component> \| latency_ms=<n> \| baseline_latency_ms=<n> \| pool_util_pct=<n>` | Record local runtime metrics; flags `BOTTLENECK_DETECTED` when latency spikes (>= 1.5x baseline) while pool utilization > 70%. |
| `/optimize detect [component]` | List detected bottlenecks with provenance. |
| `/optimize propose <bn_id> \| kind=<config\|allocation> \| param=<name> \| current=<v> \| proposed=<v>` | Create a tuning proposal only (`AWAITING_STEWARD_REVIEW`); never auto-applies. |
| `/optimize approve <op_id> [--confirm]` | Human steward confirmation gate; without `--confirm` returns `STEWARD_CONFIRMATION_REQUIRED`. |
| `/optimize reject <op_id> [reason]` | Steward rejects a pending proposal. |
| `/optimize rollback <op_id> [reason]` | Restore the checkpointed baseline of an applied soft-fork tuning. |
| `/optimize check <op_id> \| observed=<metric>` | Post-tuning check; auto-rollback on regression or ACS < 0.75. |
| `/optimize list` / `/optimize inspect <op_id\|bn_id>` | List or inspect proposals and bottlenecks. |

Any goal or optimization that would weaken foundational ethics, no intentional harm, or
truth-seeking is refused with `IMMUTABLE_CONSTANT_PROTECTED`, even with `--confirm`.
The read-only cockpit exposes `GET /api/goal` across 14 sealed chains.

## Verify a VeritasScript release

Every VeritasScript release binary carries a signed manifest and a compiled-in
Ethics Merkle Root. To check an installation, run the binary with
`--verify-only`:

```bash
# Linux
./veritas_cli --verify-only

# Windows (PowerShell or Command Prompt)
veritas_cli.exe --verify-only
```

A clean install prints `SEALED_BOOT_OK` followed by its version, binary
SHA-256 and Ethics Merkle Root, for example for v0.9.5 (Linux):

```
SEALED_BOOT_OK
  version:            0.9.5
  target:             linux-elf
  binary_sha256:      62880a9e1f1a4736baef779af5a6e2453c26e200e8aa9c28a84484e46b29a2da
  ethics_merkle_root: be25ffaf3c0d9c3aba52efa4259c2fd15d73d444d96de76bee29de0d70539562
```

Compare the printed `binary_sha256` with the hash published in the matching
release notes. If the binary or its manifest was modified, the sealed boot
refuses to start and reports `HALT_TAMPER`. You can also compare hashes
directly:

```bash
sha256sum veritas_cli            # Linux
```

```powershell
Get-FileHash .\veritas_cli.exe -Algorithm SHA256   # Windows
```

The published hashes for each version are listed in `releases/`.

## Report a bug or request an upgrade

1. Open **Issues** and choose **Bug report** or **Upgrade request**.
2. For bugs, include your OS, VeritasScript version, and the output of
   `--verify-only`. Remove any personal information, license files or keys
   from pasted output.
3. For upgrades, describe the problem, the behavior you would like, and which
   tier it affects (Free Local, Root Commons, or Corporate Private).

Maintainers triage issues, and fixes or features that ship are listed in the
next release notes and in `CHANGELOG.md`.

## Submit a dataset

1. Put your candidate entries in a `.jsonl` file using the schema in
   `submissions/README.md`:
   `domain`, `title`, `fact`, `source_type`, `source_ref`, `license`.
2. Run the screener locally:

   ```bash
   python3 scripts/screen_submission.py
   ```

   It must end with `INTAKE_GATE_PASSED`.
3. Open a pull request that adds your file under `submissions/`, or open a
   **Dataset submission** issue with a link to the dataset.
4. The GitHub Actions intake gate runs the same screener on your pull request.
5. A maintainer reviews submissions that passed. Accepted entries are promoted
   **offline** into the Root Common Knowledge DB, re-checked by its own gates,
   and published as a newly signed snapshot in `veritasscript-commons`.

Submissions must contain **no personal information** and must cite a verified
source type: `authoritative_reference`, `peer_reviewed`, `standards_body`,
`empirical_walked`, or `mathematical_axiom`. Social media and unverified web
sources are rejected.

## License

- Scripts, workflows and templates: Apache License 2.0.
- Documentation, release notes and submissions: CC BY 4.0.

See `LICENSE`. By submitting a dataset you confirm you have the right to
contribute it under CC BY 4.0 or a compatible open license.
