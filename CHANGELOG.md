# Changelog

All notable VeritasScript releases are listed here. Full notes for each
release are in `releases/`.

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
