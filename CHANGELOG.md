# Changelog

All notable VeritasScript releases are listed here. Full notes for each
release are in `releases/`.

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
