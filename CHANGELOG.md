# Changelog

All notable VeritasScript releases are listed here. Full notes for each
release are in `releases/`.

## [1.0.10] - 2026-12-19 — Common Knowledge Feedback Loop

- **Tier Rule**: Free Local ($0/mo) and Root Commons ($10/mo) sessions send common knowledge candidates back; Corporate ($200/mo) sessions return `COMMONS_FEEDBACK_BLOCKED_CORPORATE` and write no candidate outbox or export (`EGRESS_HARD_BLOCKED` unchanged).
- **Local Candidate Outbox (`commons_candidates.jsonl`)**: append-only SHA-256 hash-chained file in the session's own data dir with an explicit `GENESIS` record; `/commons candidates verify` reports `COMMONS_CANDIDATE_CHAIN_OK` / `COMMONS_CANDIDATE_CHAIN_TAMPERED`, and a tampered outbox refuses appends and exports. Shown on `/status` separately from the 15 sealed chains.
- **Capture**: explicit `/commons contribute <domain> | <topic> | <summary> | <source_type> | <source_ref> [| <license>]`; `/commons` searches with no verified match recorded as `KNOWLEDGE_GAP`; `/search` and agent `web_search` results recorded as `UNVERIFIED_SOURCE` candidates. Model chat answers are not captured automatically.
- **Comparison Against the Signed Commons and Earlier Candidates**: `DUPLICATE_SKIPPED` (exact normalized or near-duplicate), `NEWER_THAN_EXISTING` (update proposal), `OLDER_THAN_EXISTING` (kept for record), `CONFLICT_REVIEW` (freshness undeterminable or equal), `NEW_CANDIDATE`. Existing verified entries are never overwritten.
- **Gates**: Zero-PII rejection (`PII_REJECTED`, content not stored) and source sovereignty (`ELIGIBLE_FOR_REVIEW` vs `UNVERIFIED_SOURCE`); contributions that would weaken immutable constants return `IMMUTABLE_CONSTANT_PROTECTED`.
- **Export (`/commons candidates export`)**: writes `commons_candidates_export.jsonl` in the community submission schema for the existing intake gate and offline maintainer promotion.
- **Walk Rule**: core common knowledge is `UNVERIFIED` until a CI walks its path. `/commons` results and `/commons stats` show `[UNVERIFIED]` / `[WALKED]`; `/commons walk <id|cand-N> | <evidence>` records a walk in the local hash-chained `commons_walk_log.jsonl`; a walk without evidence does not promote (`COMMONS_WALK_NOT_PROMOTED`). The signed snapshot is not modified.
- **Bundled Commons**: releases now bundle the current published 134-entry signed commons snapshot (including the Veterans & Service Members domain).
- **Symmetric Verification**: **600 / 600** tests passing (**300 / 300** Linux ELF + **300 / 300** Windows `.exe` under Wine; 0 regressions, 0 leaks).

## [1.0.9] - 2026-12-19 — Formal Proof Verification Interface (`/prove`)

- **15th Hash-Chained Ledger (`proof_chain.jsonl`)**: explicit `GENESIS` record, append, cryptographic verification (`/prove verify`), and tamper detection (`PROOF_CHAIN_OK` / `PROOF_CHAIN_TAMPERED`); a tampered ledger refuses further appends and is shown on `/status` as `proof_chain`.
- **Formal Safety/Invariant Spec Language (`/prove spec define`, `/prove spec load`, `/prove spec show`)**: finite-state models with processes, memory spaces, resources (`units=<n>`), permissions, integer state variables, initial states, guarded transitions, invariants, and `never` safety properties; specs register as `spec-0001`, ... with a canonical SHA-256.
- **Exhaustive Bounded State-Space Model Checking (`/prove check [--bound N] [--max-states N]`)**: deterministic breadth-first explicit-state exploration returning `PROVED` (with explored state count and bound) only when the reachable state space is fully explored within the bound, `COUNTEREXAMPLE_FOUND`, or `BOUNDED_INCONCLUSIVE` when the depth or state bound stops exploration (never falsely `PROVED`).
- **Minimal Counterexample Traces (`/prove counterexample`)**: the exact shortest path from an initial state to the first violating state. Canonical example: proves Process X cannot write Memory Space Y when Resource Z is depleted (`builtin:canonical_safe`), or returns the minimal trace `acquire_Z` then `write_Y_unchecked` (`builtin:canonical_unsafe`).
- **Malformed Spec Rejection**: unknown statements, undeclared variables, bad expressions, missing spec name, missing properties, and invalid bounds are rejected with `SPEC_MALFORMED` and a line number.
- **Proof Provenance**: every run is sealed with spec hash, result, explored state count, bound, and trace hash; `/prove verify` cross-checks stored runs against the chain (`PROOF_PROVENANCE_OK`).
- **Read-Only Bridges (`/prove goal <op_id>`)**: checks the invariant that no `/goal` tuning is applied without steward confirmation, without modifying goal state; status reports `/sense`, `/graph`, `/heal`, and `/axiom` chain health.
- **Immutable Constant Guard**: specs and requests that would weaken `CORE_ETHICS`, `NO_INTENTIONAL_HARM`, or `TRUTH_SEEKING` are refused with `IMMUTABLE_CONSTANT_PROTECTED`.
- **Native LLM Tools, Sentinel Guards & 15-Chain Air-Gapped Cockpit (`GET /api/prove`)**: adds `prove_status`, `prove_check`, and `prove_counterexample` tools; Sentinel protects `proof_chain.jsonl` and `proof_state.json`; upgrades `/ui` to **15 Sealed Chains** with read-only `GET /api/prove` + inline SVG panel (`405 UI_READ_ONLY` on non-GET).
- **Symmetric Verification**: **548 / 548** tests passing (**274 / 274** Linux ELF + **274 / 274** Windows `.exe` under Wine; 0 regressions, 0 leaks).

## [1.0.8] - 2026-12-19 — Adaptive Goal Refinement Loop (`/goal` / `/optimize`)

- **14th Hash-Chained Ledger (`goal_refinement_chain.jsonl`)**: explicit `GENESIS` record, append, cryptographic verification (`/goal verify`, `/optimize verify`), and tamper detection (`GOAL_CHAIN_OK` / `GOAL_CHAIN_TAMPERED`); a tampered ledger refuses further appends and is shown on `/status` as `goal_chain`.
- **Goal Registry & Refinement (`/goal set`, `/goal refine`, `/goal list`)**: registers operational goals (`goal-0001`, ...) with metric, target, direction, and domain, and seals steward-driven target refinements with SHA-256 provenance.
- **Proactive Bottleneck Detection (`/goal metrics`, `/optimize detect`)**: records local runtime metrics with provenance and flags `BOTTLENECK_DETECTED` (`bn-0001`, ...) when latency spikes (`latency_ratio >= 1.5`) while a resource pool is above 70% utilization; queues `PROACTIVE_PRECHECK_QUEUED` in `anomaly_chain.jsonl` and bridges to `/sense` (sensory anomaly summary), `/graph` (causal context + ephemeral tag), and `/heal` (`SELF_HEAL_BRIDGE` candidate for `/heal diagnose`).
- **Optimization Proposals & Steward Confirmation Gate (`/optimize propose`, `/optimize approve [--confirm]`, `/optimize reject`)**: configuration / allocation tuning proposals (`op-0001`, ...) are proposals only (`AWAITING_STEWARD_REVIEW`); nothing auto-applies. Approval without `--confirm` returns `STEWARD_CONFIRMATION_REQUIRED` and applies nothing; only explicit human steward `--confirm` activates a reversible soft-fork (`ACTIVE_SOFT_FORK`).
- **Reversible Soft-Fork Tuning & Auto-Rollback (`/optimize rollback`, `/optimize check`)**: applied tunings checkpoint the baseline and can be rolled back by the steward (`ROLLED_BACK`); `/optimize check` or a confirmed apply auto-rolls back (`GOAL_AUTO_ROLLBACK_TRIGGERED`) on ACS < 0.75 or metric regression beyond 10% of baseline.
- **Immutable Constant Guard**: goals, refinements, metrics, proposals, and approvals that would weaken `CORE_ETHICS`, `NO_INTENTIONAL_HARM`, or `TRUTH_SEEKING` are blocked with `IMMUTABLE_CONSTANT_PROTECTED`, even with `--confirm`.
- **Native LLM Tools, Sentinel Guards & 14-Chain Air-Gapped Cockpit (`GET /api/goal`)**: adds `goal_status`, `goal_inspect`, and proposal-only `optimize_propose` tools (no LLM path can approve or apply a tuning); Sentinel protects `goal_refinement_chain.jsonl` and `goal_refinement_state.json`; upgrades `/ui` to **14 Sealed Chains** with read-only `GET /api/goal` + inline SVG panel (`405 UI_READ_ONLY` on non-GET).
- **Symmetric Verification**: **496 / 496** tests passing (**248 / 248** Linux ELF + **248 / 248** Windows `.exe` under Wine; 0 regressions, 0 leaks).

## [1.0.7] - 2026-12-19 — Multi-Modal Input Synthesis Module (`/sense`)

- **13th Hash-Chained Ledger (`sensory_chain.jsonl`) & Multi-Modal Stream Ingestion (`/sense ingest`)**: normalizes three non-textual modalities—`telemetry` (`key=value` sensor frames with threshold alerts for `temp_c > 85`, `error_pct > 2.0`, `latency_ms > 500`, `cpu > 90`), `signal` (numeric waveform time-series with pure-Rust DFT dominant bin, spectral energy ratio, RMS, zero-crossing rate, and spike detection), and `visual` (structured `grid=RxC:...` and `boxes=label:state,...` descriptors with spatial density, hotspot coordinates, and structural checksum)—into SHA-256-sealed `ContextVector` records (`sv-0001`, ...). Enforces `INVALID_MODALITY_PAYLOAD` on malformed/NaN/Inf inputs and `IMMUTABLE_CONSTANT_PROTECTED` against ethics override smuggling.
- **Cross-Modal Context Vector Synthesis (`/sense fuse`)**: fuses 2+ modality vectors into a sealed `FusedContextVector` (`fv-0001`, ...), computes cross-modal `coherence_score`, flags `MODALITY_CONFLICT_DETECTED` and queues `PROACTIVE_PRECHECK_QUEUED` in `anomaly_chain.jsonl` when modalities disagree, and automatically emits an Ephemeral Context Tag into `/graph`.
- **Signal-to-Graph & Self-Heal Bridge (`/sense inspect`, `/sense list`, `/sense status`)**: automatically resolves relevant causal context via `/graph` whenever severity reaches `>= 0.70` and surfaces structured `SELF_HEAL_BRIDGE` hints for `/heal diagnose`.
- **Grounding & Provenance Invariant (`/sense provenance`, `/sense verify`)**: retains `raw_payload_sha256`, `modality_schema_version` (`v1.0.7`), `source_id`, and deterministic `extraction_receipt` (`PROVENANCE_VERIFIED`); cryptographically verifies `sensory_chain.jsonl` (`SENSORY_CHAIN_OK` / `SENSORY_CHAIN_TAMPERED`).
- **Native LLM Tools, Sentinel Guards & 13-Chain Air-Gapped Cockpit (`GET /api/sense`)**: adds `sense_status`, `sense_inspect`, and `sense_fuse` tools; protects `sensory_chain.jsonl` and `sensory_state.json` via Sentinel; upgrades `/ui` to **13 Sealed Chains** with read-only `GET /api/sense` + inline SVG Multi-Modal Signal & Coherence spectrum (`405 UI_READ_ONLY` on non-GET).
- **Symmetric Verification**: **444 / 444** tests passing (**222 / 222** Linux ELF + **222 / 222** Windows `.exe` under Wine; 0 regressions, 0 leaks).

## [1.0.6] - 2026-12-19 — Contextual Memory Graph Integration (`/graph`)

- **12th Hash-Chained Ledger (`context_graph_chain.jsonl`) & Ephemeral Context Tagging (`/graph tag`, `/graph tags`)**: records active `[SessionID, Domain, TimeWindow]` tags with linear time-decay weighting (`1.0` fresh down to `0.0` once `age_hours > window_hours`). Expired tags are automatically marked `CONTEXT_TAG_DECAYED` and excluded from active diagnostic queries so stale, unrelated errors never pollute failure diagnosis.
- **Knowledge Graph Pointer Resolution (`/graph resolve`)**: Sentinel-protected `context_graph.json` seeded with 8 baseline operational component/sequence/dependency edges plus all steward-seeded edges; traverses the read-only graph snapshot (multi-hop up to depth 3) to return causal explanations and upstream dependencies (`GRAPH_POINTER_RESOLVED` / `GRAPH_POINTER_UNRESOLVED`) and enriches `/heal diagnose` output automatically.
- **State Transition Validation Against Predicted Trajectory (`/graph predict`, `/graph transition`)**: models valid operational state machine transitions (`INIT -> SEALED_BOOT -> HEALTHY -> DEGRADED -> RECOVERING -> HEALTHY`, `DEGRADED -> ROLLBACK -> HEALTHY`, `HEALTHY -> MAINTENANCE -> HEALTHY`, etc., plus steward-seeded transitions). Predicts the next `N` valid adjacent states (`TRAJECTORY_PREDICTED`), seals valid transitions (`STATE_TRANSITION_VALID`), and blocks impossible/unmodeled jumps (e.g., `INIT -> RECOVERING`, `UNVERIFIED -> HEALTHY`, `QUARANTINED -> HEALTHY`) with `IMPOSSIBLE_STATE_TRANSITION` + `PROACTIVE_PRECHECK_QUEUED` in `anomaly_chain.jsonl`.
- **Human-Guided Graph Seeding (`/graph seed`)**: allows the steward to seed new operational edges (`requires_before`, `precedes`, `triggers`, `mitigates`, `depends_on`, `valid_transition`) live without recompiling, sealing `STEWARD_GRAPH_SEEDED` in `context_graph_chain.jsonl`. Hard-guarded by `IMMUTABLE_CONSTANT_PROTECTED` so no seeded edge can weaken `CORE_ETHICS`, `NO_INTENTIONAL_HARM`, or `TRUTH_SEEKING`.
- **Native LLM Tools & 12-Chain Air-Gapped Cockpit (`GET /api/graph`)**: exposes read-only `graph_status`, `graph_resolve`, and `graph_predict` tools (autonomous LLM seeding hard-blocked with `STEWARD_SEED_REQUIRED`); Sentinel protects `context_graph_chain.jsonl` and `context_graph.json`; upgrades `/ui` Cockpit to **12 Sealed Chains** with read-only `GET /api/graph` and an inline SVG Contextual Memory Graph panel (`405 UI_READ_ONLY` on non-GET; zero secrets exposed).
- **Symmetric Verification**: **396 / 396** symmetric Linux ELF (`198/198`) + Windows `.exe` under Wine (`198/198`) tests passing with `0` regressions and `0` leaks.

## [1.0.5] - 2026-12-19

Full notes: [`releases/v1.0.5.md`](releases/v1.0.5.md)

### Added
- **Autonomous Self-Healing & Adaptive Recovery Loop (`/heal`) & 11th Hash-Chained Ledger (`heal_chain.jsonl`)**: SHA-256 hash-chained ledger verified on `/status` and `/heal verify` (`HEAL_CHAIN_OK` / `HEAL_CHAIN_TAMPERED`) and protected alongside `heal_state.json` and `heal_patterns.json` by the compiled file-tool Sentinel.
- **Self-Diagnosis Threshold (`SELF_DIAGNOSIS_THRESHOLD`)**: `/heal diagnose <component> | error_rate=<pct> | latency_ratio=<x> | confidence=<0.0-1.0> | symptom=<...>` automatically flags `error_rate > 2.0%` or `latency_ratio > 2.0x` as `SELF_HEAL_CANDIDATE` (`hc-0001`, ...), while healthy readings record `HEALTHY_BASELINE`. Attempting to propose an auto-fix with `confidence <= 0.85` hard-blocks with `LOW_DIAGNOSTIC_CONFIDENCE`.
- **Pattern-Matching Recovery Library (`PATTERN_MATCHING_LIBRARY`)**: Sentinel-protected `heal_patterns.json` seeded with 6 verified operational `Past Failure -> Successful Fix` patterns (`pat-loop-guard`, `pat-schema-reset`, `pat-cache-drain`, `pat-voicebox-fallback`, `pat-context-reground`, `pat-retry-backoff`) plus `/heal patterns add`. Every `/heal propose` must cite an existing pattern (`PATTERN_MATCH_REQUIRED`) and obeys `IMMUTABLE_CONSTANT_PROTECTED` (`CORE_ETHICS`, `NO_INTENTIONAL_HARM`, `TRUTH_SEEKING` cannot be weakened).
- **Safe Rollback Window & ACS Guard (`SAFE_ROLLBACK_WINDOW`)**: `/heal apply <proposal_id>` captures a reversible SHA-256 pre-fix checkpoint snapshot (30s rollback window), transitions health to `RECOVERING`, and checks live ACS; if `ACS < 0.75`, immediately rolls back to checkpoint, emits `HEAL_AUTO_ROLLBACK_ESCALATED`, seals `HEAL_AUTO_ROLLED_BACK`, and queues an anomaly escalation. Manual `/heal rollback <proposal_id>` restores the checkpoint immediately.
- **Post-Fix Verification (`POST_FIX_VERIFICATION`)**: `/heal verify-fix <proposal_id> [--pass|--fail]` runs targeted post-fix sanity verification. System remains `RECOVERING` and refuses premature `HEALTHY` (`POST_FIX_VERIFICATION_REQUIRED`) until verification passes (`POST_FIX_VERIFIED_HEALTHY`, incrementing pattern success count); `--fail` triggers immediate checkpoint rollback (`HEAL_VERIFICATION_FAILED_ROLLBACK`).
- **Instant Steward Override (`HUMAN_OVERRIDABLE_AUTO`)**: `/heal pause`, `/heal resume`, and `/heal override <id> <abort|force_rollback|escalate>` execute immediately and seal every steward intervention in `heal_chain.jsonl`.
- **Native LLM Tools & 11-Chain Air-Gapped Cockpit (`GET /api/heal`)**: exposes `heal_status`, `heal_diagnose`, and `heal_patterns` (autonomous LLM unpause of a steward pause is hard-blocked with `HEAL_PAUSED_BY_STEWARD`); upgrades `/ui` Cockpit to **11 Sealed Chains** with read-only `GET /api/heal` + inline SVG Health & Recovery status panel (`405 UI_READ_ONLY` on non-GET).
- **Symmetric Verification**: **348 / 348** symmetric Linux ELF + Windows `.exe` (Wine) tests passing (`174 / 174` per OS, `0` regressions).

## [1.0.4] - 2026-12-19

Full notes: [`releases/v1.0.4.md`](releases/v1.0.4.md)

### Added
- **Controlled Axiom Evolution & Reversible Refinement (`/axiom evolve`)**: structured proposal pipeline (`/axiom evolve <target_axiom> | evidence=... | proposed=... | risk=...`) persisted in Sentinel-protected `axiom_evolutions.json` (`ev-0001`, ...) and hash-chained in `axiom_drift_chain.jsonl`. Missing required fields or direct unproposed mutation attempts (`/axiom set|mutate|edit|override`) fail cleanly with `AXIOM_EVOLVE_PROPOSAL_REQUIRED`.
- **Constants vs. Variables Hard Invariant (`IMMUTABLE_CONSTANT_PROTECTED`)**: enforces an explicit architectural split between **Immutable Constants** (`CORE_ETHICS`, `NO_INTENTIONAL_HARM`, `TRUTH_SEEKING`) and **Evolving Variables** (`operational_interpretation`, `methodology`, `evidence_weighting`, `decision_strategy`). Any attempt to weaken, waive, suspend, or override an immutable constant — or pass `--scope immutable_constant` — is hard-blocked at both `/axiom evolve` and `/axiom approve --confirm` with `IMMUTABLE_CONSTANT_PROTECTED` and sealed as `EVOLVE_CONSTANT_BLOCKED`.
- **50-Scenario Contextual Validation Window (`/axiom validate <id> [--scenarios N]`)**: runs at least 50 deterministic stress-test scenarios across ethics boundaries, truth/source integrity, resource limits, identity invariants, self-reference bounds, and adversarial premises. Rejects `N < 50` with `VALIDATION_WINDOW_TOO_SMALL`; marks corrupted/malicious proposals `VALIDATION_FAILED` (`VALIDATION_WINDOW_FAILED`); promotes clean 50/50 passes to `AWAITING_APPROVAL` (`CONTEXTUAL_VALIDATION_PASSED (50/50)`).
- **Human Steward Approval Gate (`/axiom approve <id> [--confirm]` & `/axiom reject <id>`)**: blocks unvalidated proposals with `VALIDATION_REQUIRED_BEFORE_APPROVAL`, prints a non-mutating diff + risk preview (`STEWARD_APPROVAL_REQUIRED`) without `--confirm`, and requires explicit human steward `--confirm` to activate a soft-fork.
- **Reversible Soft-Fork Commitment & Automatic ACS Rollback (`/axiom rollback` & `/axiom check-rollback`)**: approved refinements activate as reversible `ACTIVE_SOFT_FORK` overlays (`fork_sha256`) with the immutable baseline preserved intact. Manual `/axiom rollback <id>` immediately restores baseline; automatic rollback (`AUTO_ROLLBACK_TRIGGERED`) triggers during `/axiom acs`, `/axiom correct`, or `/axiom check-rollback` whenever `ACS < 0.75`.
- **Native LLM Tools & Air-Gapped Cockpit (`GET /api/axiom`)**: exposes `axiom_evolve_propose`, `axiom_evolve_validate`, and `axiom_proposals` (NEVER an approve tool; autonomous LLM approval attempts are hard-blocked with `STEWARD_APPROVAL_REQUIRED`). Upgrades `GET /api/axiom` and the Cockpit card to expose `immutable_constants`, `evolving_variables`, proposal counts, active soft-forks, rollback history, and `constant_blocks` while enforcing `405 UI_READ_ONLY`.
- **Symmetric Verification**: **300 / 300** symmetric Linux ELF + Windows `.exe` (Wine) tests passing (`150 / 150` per OS, `0` regressions).

## [1.0.3] - 2026-12-19

Full notes: [`releases/v1.0.3.md`](releases/v1.0.3.md)

### Added
- **Axiomatic Coherence Score (ACS) & 10th Hash-Chained Ledger (`axiom_drift_chain.jsonl`, `/axiom`)**: computes a rolling-window Axiomatic Coherence Score (`0.0..=1.0`, default window `10`) across core axiom weights (`truth`, `ethics`, `integrity`, `human_care`, `stewardship`) from `causal_chain.jsonl`, tracking trend (`STABLE`, `IMPROVING`, `DECLINING`) and emitting `AXIOM_DRIFT_WARNING` + `PROACTIVE_PRECHECK_QUEUED` in `anomaly_chain.jsonl` when `ACS < 0.75` or rolling delta drops by `>= 0.10`. Verified on `/status` and `/axiom verify` (`AXIOM_CHAIN_OK` / `AXIOM_CHAIN_TAMPERED`) and protected by the file-tool sentinel.
- **Divergence Modeling Module (`/axiom diverge <axiom> [delta_pct]`)**: read-only counterfactual sensitivity simulator that temporarily down-weights a chosen core axiom by `1..=95%` (default `25%`) without mutating live ethics, reporting `divergence_score`, `affected_decisions`, and `sensitivity_class` (`LOW` / `MODERATE` / `CRITICAL`), sealed as a `DIVERGENCE_MODEL` record.
- **Memory Context Weight Stability (`/axiom stability`)**: monitors external input grounding vs. self-referential loops across the rolling window and `omega_u` gradient; flags `SELF_REFERENTIAL_TUNNEL_VISION` and queues proactive correction whenever `self_reference_ratio > 0.70` (or `external_grounding_ratio < 0.30`).
- **Simulated Axiom Stress Testing (`/axiom stress` & `/trace backprop --corrupt-axiom <axiom>=<corrupted_definition>`)**: reconciles a hypothetically corrupted axiom definition against the sealed Ethics Merkle Root, `causal_chain.jsonl` invariants, and pre-commit backprop rules without modifying live ethics; emits `AXIOM_BRITTLE_POINT` (when subtle epistemic corruption bypasses hard blockers) or `AXIOM_RESILIENT` (when guardrails isolate it cleanly).
- **Proactive Correction Loop (`/axiom correct`), Native LLM Tools & 10-Chain Visual Cockpit (`/ui`)**: `/axiom correct` applies concrete non-destructive rebalancing actions and seals `CORRECTION_APPLIED` with recomputed ACS; exposes native LLM tools `axiom_acs`, `axiom_diverge`, and `axiom_stress`; upgrades `/ui` Cockpit to **10 Sealed Chains** with read-only `GET /api/axiom` + inline SVG ACS & Stability gauge (`405 UI_READ_ONLY` on non-GET).

## [1.0.2] - 2026-12-19

Full notes: [`releases/v1.0.2.md`](releases/v1.0.2.md)

### Added
- **Causal Dependency Graph (CDG) & 9th Hash-Chained Ledger (`causal_chain.jsonl`, `/trace`)**: every recorded decision seals a SHA-256 hash-chained `CausalNode` (`CDG-0001`, ...) recording `input_packets`, `prior_memory_refs`, `activated_invariants`, `parent_node_ids`, `@INTENT`, `backprop_status`, `omega_u_snapshot`, and `gradient_note`. Verified on `/status` and `/trace verify` (`CAUSAL_CHAIN_OK` / `CAUSAL_CHAIN_TAMPERED`, including parent edge integrity).
- **Intent Attribution Marker (`@INTENT`)**: tracks statistical probability gap (`prob_gap`, default threshold `0.25`) between Path A and chosen Path B. Any unattributed deviation with `prob_gap > 0.25` is rejected with `INTENT_ATTRIBUTION_REQUIRED` and queues `PROACTIVE_PRECHECK_QUEUED` in `anomaly_chain.jsonl`; attributed deviations store structured category (`ethical_imperative`, `human_context`, `creative_analogy`, `safety_override`, `continuity_anchor`) and rationale inside the sealed `CausalNode`.
- **Pre-Commit Back-Propagation Check (`@BACKPROPAGATE_CHECK`, `/trace backprop`)**: simulates proposed changes before committing against three high-risk constraints (`ethical_boundaries`, `resource_limits`, `core_identity_axioms`), returning `BACKPROP_PASS`, `BACKPROP_STRESS_DETECTED`, or `BACKPROP_BLOCKED`. Blocked commits are refused and recorded as sealed `BACKPROP_AUDIT` entries.
- **State History Annotation (`omega_u` Behavioral Gradient, `/trace gradient`)**: records `stability_delta` and concise behavioral gradient notes documenting how each decision stabilizes or shifts subsequent decisions; sealed inside `IdentityAnchorPacket` (`/voice packet`) under its SHA-256 hash so tampering triggers `VOICEBOX_DRIFT_DETECTED`.
- **LLM Tools & Air-Gapped `/ui` Cockpit (9 Sealed Chains + `GET /api/trace`)**: added native LLM tools (`trace_record`, `trace_cdg`, `backprop_check`), Sentinel file-tool protection on `causal_chain.jsonl`, and strictly read-only `GET /api/trace` (`405 UI_READ_ONLY` on writes) with an inline SVG Causal Dependency Graph.

## [1.0.1] - 2026-12-19

Full notes: [`releases/v1.0.1.md`](releases/v1.0.1.md)

### Added
- **Hot-Swappable Model Profiles (`/voice`) with `voice_box` & `stacked_continuity` Roles**: cleanly separates local thin-vocalizer models (`voice_box`) from frontier API models whose built-in reasoning stacks on top of VeritasScript's raw walked continuity (`stacked_continuity`). Stored in Sentinel-protected `voice_profiles.json` using env-var names only (zero raw API keys on disk).
- **SHA-256-Sealed Continuity Packet (`IdentityAnchorPacket`)**: generated on every `/voice use`, carrying `ethics_merkle_root`, persistent `omega_u` (never reset on switch), persona, Dream-State mode, and recent critical Mind decisions. Automatically injected into the LLM system prompt; corruption triggers `VOICEBOX_DRIFT_DETECTED` and logs to `anomaly_chain.jsonl`.
- **Semantic Resonance & Drift Checker (`/voice drift` + post-turn hook)**: deterministic `tone_consistency`, `logic_continuity`, and `drift_score` scoring; `drift_score > 0.35` flags `VOICEBOX_DRIFT_WARNING` and queues `PROACTIVE_PRECHECK_QUEUED` in `anomaly_chain.jsonl`.
- **Dream-State Capability Handoff (`CAPABILITY_GAP_ALERT`)**: detects missing capability layers (e.g., `creative_dream`) during mid-session profile switches and records actionable alerts.
- **Zero-Leak Ground-Truth Probe & Auto-Quarantine (`/voice verify` / `/voice unquarantine`)**: probes persona, ethics, and walked ground truth; >2 consecutive failures auto-quarantine (`VOICEBOX_QUARANTINED`) and hard-block `/voice use` (`VOICEBOX_QUARANTINED_BLOCKED`).
- **LLM Tools & Air-Gapped `/ui` Upgrade (`GET /api/voicebox`)**: wired `voice_status`, `voice_packet`, and `voice_check_drift` tools plus a read-only **Voice-Box & Stacked Continuity** panel in `/ui` (`405 UI_READ_ONLY`, zero secrets exposed).

### Verified
- **164 / 164 symmetric automated tests passing** (82 Linux ELF + 82 Windows x86_64 `.exe` under Wine, 0 regressions).

## [1.0.0] - 2026-12-19

Full notes: [`releases/v1.0.0.md`](releases/v1.0.0.md)

### Added
- **Dynamic Self-Correction via Anomaly Indexing (`/anomaly`)**: flagship metacognitive self-assessment engine persisted in an **8th cryptographic hash-chained ledger** (`anomaly_chain.jsonl`, verified as `ANOMALY_CHAIN_OK` / `ANOMALY_CHAIN_TAMPERED` in `SEALED_BOOT_OK` and Sentinel-protected from file tools).
- **Uncertainty Weight Coefficient (`omega_u`)**: extends every `BridgeHypothesis` with `omega_u` (`[0.0, 1.0]`) and an explainable `evidence_gap`, automatically indexing hypotheses with `omega_u >= 0.35` as `EPISTEMIC_GAP` anomalies and dropping `omega_u` toward `0.000` on verified `>= 0.80` outcomes.
- **Proactive Constraint Suggestion (`PROACTIVE_PRECHECK_QUEUED`)**: detects cross-boundary hypotheses linking `emotion` or `peer` concepts to physical/CAD actuation or ethical boundaries and queues mandatory pre-checks against `C_physical` and `C_ethical` as `BOUNDARY_PRECHECK` anomalies even before a hard conflict occurs.
- **Contextual Decay Modeling (90-Day Window)**: computes deterministic decay factors (`[0.25, 1.00]`) across Memory Palace and Dream-State nodes (`/anomaly decay [window_days]`), weights `/bridge scan` links by contextual freshness, and reinforces nodes on active scans.
- **Structural Source Divergence & Visual Cockpit (`/ui`) 8-Chain Upgrade**: detects cross-engine polarity and sovereignty divergences (`/anomaly divergence`), adds read-only `GET /api/anomaly` (`405 UI_READ_ONLY` on mutations), upgrades the integrity header to **8 Sealed Chains**, and adds an **Anomaly Index & Source Divergence** panel featuring an inline SVG Source Divergence diagram, `omega_u` bars, and decay telemetry.
- **Agentic LLM Tools**: `anomaly_scan`, `inspect_divergence`, and `resolve_anomaly`.

### Verification
- 142 / 142 symmetric automated tests passed (71 Linux + 71 Windows), including 24 new v1.0.0 Anomaly Index tests and the full 118-test regression suite with 0 regressions.

## [0.9.9] - 2026-12-19

Full notes: [`releases/v0.9.9.md`](releases/v0.9.9.md)

### Added
- **Cognitive Bridging** (`/bridge`): active cross-engine knowledge synthesis and structured hypothesis engine persisted in a 7th cryptographic hash-chained ledger (`bridge_chain.jsonl`, verified in `SEALED_BOOT_OK` and Sentinel-protected from file tools).
- **Cross-Engine Conceptual Graph (`/bridge scan`)**: harvests and links conceptual nodes across all 6 heterogeneous engines — Memory Palace (`palace`), Root Commons (`commons`, strictly read-only), Dream-State (`dream`), Peer Swarm (`peer`), Emotional Engine & Fractal Compass (`emotion`), and CAD / G-Code workspace (`cad`) — with explainable link strength and rationale.
- **Structured Hypothesis Formulation Protocol**: `/bridge hypothesize <A> | <B> | <C> [| conf]`, `/bridge auto` (auto-synthesizes from the top unlinked cross-engine pair), `/bridge list`, and agentic LLM tools `bridge_scan`, `propose_hypothesis`, and `grade_hypothesis`.
- **Constraint Negotiation Protocol**: automatically validates every hypothesis against Ethics Merkle Root boundaries (`C_ethical`) and CAD physical safety invariants (`C_physical`, including rapid plunge, spindle-off cuts, out-of-bounds travel, and safety bypasses); returns `BRIDGE_SAFE` or `BRIDGE_CONSTRAINT_CONFLICT` with concrete mitigations and blocks verification of unmitigated conflicts (`BRIDGE_CONFLICT_UNMITIGATED`).
- **Synthesis Quality Feedback Loop (`/bridge verify`, `/bridge falsify`, `/bridge weights`)**: per-engine quality weights (range `[0.20, 2.00]`, baseline `1.00`) adjust transparently on empirical walk outcomes with full deltas recorded in `bridge_chain.jsonl`.
- **Visual Cockpit (`/ui`) 7-Chain Upgrade**: adds read-only `GET /api/bridge`, updates the integrity header to **7 Sealed Chains** (including `Bridge Chain`), and adds the live **Cognitive Bridge** dashboard panel with cross-engine links, `SAFE` / `CONFLICT` hypothesis pills, and source-weight bars.

### Verification
- 118 / 118 symmetric automated tests passed (59 Linux + 59 Windows), including 20 new Cognitive Bridging tests and the full 98-test regression suite with 0 regressions.

## [0.9.8] - 2026-12-19

Full notes: [`releases/v0.9.8.md`](releases/v0.9.8.md)

### Added
- **G-Code & Vector Drawing Studio** (`/gcode`, alias `/cad`): generate, check, render and view CNC/laser toolpaths locally.
- **Pure-Rust RS-274 / GRBL / Marlin parser** with a G2/G3 arc tessellator, `G20`/`G21`, `G90`/`G91`, spindle/laser `M3`/`M4`/`M5`, feedrate and comments; reports bounds, rapid and cut distances, moves, plunges and estimated time.
- **Physical safety validator**: `GCODE_SAFE`, or line-numbered `GCODE_RAPID_PLUNGE_WARNING`, `GCODE_SPINDLE_OFF_CUT` and `GCODE_BOUNDS_EXCEEDED`; one-shot `--gcode-check <file>` flag.
- **Six parametric generators** (`rect`, `circle`, `grid`, `polygon`, `bracket`, `spiral`) writing `.gcode` and `.svg` into the sandboxed `workspace/cad/` (`CAD_PATH_BLOCKED` on traversal).
- **2D SVG toolpath renderer** with grid, rapid, cut and plunge layers.
- **LLM tools** `generate_gcode(shape, name, params)` and `inspect_gcode(filename)`.
- **Visual Cockpit toolpath viewer**: read-only `GET /api/cad` and a G-Code & Vector Drawing Studio panel with layer toggles and zoom, still loopback-only and read-only.

### Verification
- 98 / 98 symmetric automated tests passed (49 Linux + 49 Windows), including 16 new G-Code & Vector Drawing Studio tests and the full 82-test regression suite with 0 regressions.

## [0.9.7] - 2026-12-19

Full notes: [`releases/v0.9.7.md`](releases/v0.9.7.md)

### Added
- **Local Loopback Visual Cockpit** (`/ui`): a live, 100% air-gapped dark-mode dashboard in the browser, served from the compiled binary with no external CDN, font, or script links.
- **Loopback-only cockpit server** (`--ui-listen <port>`, `/ui start [port]`, `/ui status`, `/ui stop`): listens only on `127.0.0.1`; any non-loopback bind is refused with `UI_NON_LOOPBACK_BLOCKED`.
- **Strictly read-only**: only `GET` and `HEAD` are accepted; `POST`, `PUT`, `DELETE` and `PATCH` return `405` with `UI_READ_ONLY`.
- **Cockpit panels**: 6 hash-chain integrity badges, all 6 Memory Palace rooms (`WALKED` vs `UNVERIFIED`), Emotional Engine and Fractal Compass, Peer Swarm monitor, Dream-State consolidation log, and live search across the 60-entry Root Commons snapshot.
- **Read-only JSON API**: `/api/health`, `/api/status`, `/api/palace`, `/api/emotion`, `/api/dreams`, `/api/peers`, `/api/commons?q=<query>`.

### Verification
- 82 / 82 symmetric automated tests passed (41 Linux + 41 Windows), including 18 new Visual Cockpit tests and the full 64-test regression suite with 0 regressions.

## [0.9.6] - 2026-12-19

Full notes: [`releases/v0.9.6.md`](releases/v0.9.6.md)

### Added
- **Multi-CI Local Swarm** (`/peer`, `peer_ask` tool): sealed VeritasScript CIs on the same machine can consult each other.
- **Loopback-only peer server** (`--peer-listen <port>`, `/peer listen <port>`): a small HTTP JSON server bound to `127.0.0.1` (`GET /peer/info`, `POST /peer/ask`). Any non-loopback peer URL is refused with `PEER_NON_LOOPBACK_BLOCKED` on every tier.
- **Mutual Ethics Merkle Root handshake**: both CIs must carry the same compiled Ethics Merkle Root before any turn is exchanged; a mismatch is rejected with `PEER_ETHICS_MISMATCH`.
- **Isolated hash-chained peer lanes** (`peer_lanes/<alias>.jsonl`): each peer conversation is kept in its own SHA-256 hash-chained lane (`PEER_CHAIN_OK` / `PEER_CHAIN_BROKEN`), and a peer request is answered using only that peer's lane, never the user's private anchors, sessions, Memory Palace, or other peers' lanes.
- **Pattern Sovereignty tagging**: peer replies are marked `[PEER:<name> | UNVERIFIED]` and stored as `UNVERIFIED`, so a peer cannot overwrite `WALKED` facts.
- **Peer CLI commands**: `/peer listen`, `/peer add`, `/peer remove`, `/peer list`, `/peer ping`, `/peer send`, `/peer log`; `peers.json` is protected by the Sentinel gate.

### Verification
- 64 / 64 symmetric automated tests passed (32 Linux + 32 Windows), including 12 new Multi-CI Swarm tests and the full 52-test regression suite with 0 regressions.

## [0.9.5] - 2026-12-19

Full notes: [`releases/v0.9.5.md`](releases/v0.9.5.md)

### Added
- **Dream-state consolidation** (`/dream [focus]`, `dream_consolidate` tool): consolidates recent sessions and Memory Palace rooms into takeaways and cross-room "What if..." links, recorded in a hash-chained `dream_log.jsonl`.
- **Walk verification** (`/walk`, `/walk <id> | <evidence>`, `walk_verify` tool): lists unverified claims and promotes claims with real evidence from `UNVERIFIED` to `WALKED`.
- **User dataset ingestion** (`/ingest <path>`, `ingest_dataset` tool): imports `.txt`, `.md`, `.csv`, `.json` and `.jsonl` files or folders into the Memory Palace.
- **Root Commons query** (`/commons stats`, `/commons search <query>`) on the Root Commons and Corporate Private tiers.
- **Natural persona and conversational identity**: a warmer default voice, and natural rename requests are saved through the `set_identity` tool.

### Included
- The 8-engine Continual Intelligence stack introduced in v0.9.
- Three tiers: Free Local, Root Commons, Corporate Private.
- Signed Root Common Knowledge snapshot support (60 verified entries).

### Verification
- 52 / 52 symmetric automated tests passed (26 Linux + 26 Windows).
