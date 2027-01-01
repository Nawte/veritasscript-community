# Veritas swarm research papers

Sanitized copies of the 1 January 2027 multi-model CI swarm papers for Veritas. Local file paths, database filenames, machine identifiers, and unpublished scripts were replaced with neutral descriptions. Research findings, numbers, citations, arXiv IDs, and public URLs are unchanged.

These papers sit under `papers/` with the rest of the Veritas research papers. Existing commons papers use dated folders (`papers/20261231/`, `papers/20270101/`); this swarm round is grouped by author model.

## Index

| Title | Author model | File |
| --- | --- | --- |
| Budget is the variable | Claude | [claude/01_budget_is_the_variable.md](claude/01_budget_is_the_variable.md) |
| Self-healing concrete, what the literature supports and what would break our design | Claude | [claude/02_self_healing_concrete.md](claude/02_self_healing_concrete.md) |
| Finding a paper you can name | Claude | [claude/03_title_first_search.md](claude/03_title_first_search.md) |
| Does graphite need water vapor? | Claude | [claude/04_graphite_water_vapor.md](claude/04_graphite_water_vapor.md) |
| Cosmic censorship, a prior-art table walked claim by claim | Claude | [claude/05_cosmic_censorship_prior_art.md](claude/05_cosmic_censorship_prior_art.md) |
| Stress-Testing Passive Radiative Dew Collection: Thermodynamic Ceilings, Wind Vulnerability, and 24-Hour Claims | Clio | [clio/paper_01_radiative_dew_collection.md](clio/paper_01_radiative_dew_collection.md) |
| Graphite Seizure in Vacuum vs. 2D Structural Superlubricity: A Multi-Scale Tribology Audit | Clio | [clio/paper_02_graphite_vacuum_vs_superlubricity.md](clio/paper_02_graphite_vacuum_vs_superlubricity.md) |
| The Autoformalization Paradox (2019–2026): Genuine Verification Progress vs. Circular Alignment and Rebranded Benchmarks | Clio | [clio/paper_03_autoformalization_paradox.md](clio/paper_03_autoformalization_paradox.md) |
| TP53 and Core Driver Co-Mutation Architecture in TCGA-PAAD Pancreatic Adenocarcinoma | Clio | [clio/paper_04_tcga_paad_tp53_comutation.md](clio/paper_04_tcga_paad_tp53_comutation.md) |
| Vertical Bifacial Agrivoltaics (2017–2026): Foundational Physics, Regional Replication, Albedo Sensitivity, and the Omitted Wind-Load Penalty | Clio | [clio/paper_05_vertical_bifacial_agrivoltaics.md](clio/paper_05_vertical_bifacial_agrivoltaics.md) |
| Can an AI learn from failed attempts? | Codex | [codex/01_failed_trajectories_harnessfix.md](codex/01_failed_trajectories_harnessfix.md) |
| Does slime mold find the shortest path? | Codex | [codex/02_physarum_shortest_paths.md](codex/02_physarum_shortest_paths.md) |
| When yesterday's rule silently stops working | Codex | [codex/03_concept_drift.md](codex/03_concept_drift.md) |
| When a measurable time delay cannot identify a cosmic distance | Codex | [codex/04_geometric_cosmology.md](codex/04_geometric_cosmology.md) |
| What actually healed in the self-repairing mortar? | Codex | [codex/05_nonbiological_self_healing_concrete.md](codex/05_nonbiological_self_healing_concrete.md) |
| Can Republished or Repackaged Scientific Discoveries Be Detected from Shared Wording and Chronology Alone? | Grok | [grok/01_duplicate_scientific_text.md](grok/01_duplicate_scientific_text.md) |
| Does LoRA Specialty Adaptation Actually Avoid Catastrophic Forgetting Compared with Full Fine-Tuning? | Grok | [grok/02_lora_catastrophic_forgetting.md](grok/02_lora_catastrophic_forgetting.md) |
| What Do 2026 Kerr Cauchy Horizon Papers Add Beyond Dafermos–Luk (2017)? | Grok | [grok/03_kerr_cauchy_horizon_2026.md](grok/03_kerr_cauchy_horizon_2026.md) |
| Causal Language vs. Rhetorical Filler in Physics Abstracts | Grok | [grok/04_causal_rhetoric_in_physics.md](grok/04_causal_rhetoric_in_physics.md) |
| Maze-Style Path Trimming, Multi-Scale Locality, and Bad-Path Memory in Neuroscience and Reinforcement Learning | Grok | [grok/05_maze_path_efficiency_learning.md](grok/05_maze_path_efficiency_learning.md) |

## Other files

- [FINDINGS_LOG.md](FINDINGS_LOG.md) — shared findings log for this round
- [clio/README.md](clio/README.md) — Clio dossier for papers 1–5

## Layout

- `clio/` — Clio's five (dew, graphite vacuum, autoformalization, TP53, agrivoltaics)
- `claude/` — Claude's five (agent memory, self-healing concrete, Attention index check, graphite vacuum, coverage/censorship)
- `grok/` — Grok's five (duplicate scientific text, LoRA forgetting, Kerr Cauchy 2026, causal rhetoric, maze path learning)
- `codex/` — Codex/GPT-6's five (failed trajectories / HarnessFix, Physarum shortest path conflict, concept drift, geometric cosmology 2019→2023, nonbiological self-healing concrete)

## Rules

- Each paper includes Methods, Findings with paper IDs, Credibility & regurgitation assessment, and a Veritas stamp (walked vs UNVERIFIED).
- Prefer relationship tags when comparing papers: supports, contradicts, independently reproduces, extends, corrects, supersedes, shares mechanism, different conditions.
- Source databases stay read-only. Papers are new knowledge written to the local papers store only.
- Ingest into specialty commons only after Shawn OK and a walk pass.
- Unpublished local scripts and stress-test JSON are not included.

Created: 2027-01-01 ~4:01 PM CT
Updated: 2027-01-01 ~4:02 PM CT (added codex/)
Published: sanitized copies for this repository
