# Dataset submissions

This folder is the intake area for **candidate** knowledge entries. Anyone can
propose entries here. Nothing in this folder is part of the Root Common
Knowledge DB until a maintainer reviews it and promotes it **offline**.

## File format

- One file per dataset, named descriptively, ending in `.jsonl`, for example
  `submissions/physics_constants.jsonl`.
- UTF-8 text, **one JSON object per line**. Blank lines are ignored.
- See `example_submission.jsonl` for three entries that pass screening.

## Entry schema

| Field | Required | Type | Description |
| --- | --- | --- | --- |
| `domain` | yes | string | Knowledge domain, for example `Physics`, `Biology`, `Mathematics`. |
| `title` | yes | string | Short title of the fact. |
| `fact` | yes | string | The candidate fact, stated plainly and precisely. |
| `source_type` | yes | string | One of the allowed source types below. |
| `source_ref` | yes | string | Citation of the source (standard, paper, textbook, official data). |
| `license` | yes | string | `Public Domain`, `CC0`, `CC-BY` / `CC-BY-4.0`, or `Open Standard`. |
| `tags` | no | list of strings | Optional keywords. |
| `submitted_by` | no | string | Optional public handle for attribution. Never an email address or personal contact details. |

Unknown fields are rejected so submissions stay compatible with the Root
Common Knowledge DB import format.

Example line (pretty-printed here; keep each entry on one line in the file):

```json
{"domain": "Physics", "title": "Archimedes' Principle of Buoyancy", "fact": "A body wholly or partially immersed in a fluid is buoyed up by a force equal to the weight of the fluid it displaces.", "source_type": "authoritative_reference", "source_ref": "Archimedes, On Floating Bodies; standard fluid statics references", "license": "Public Domain", "tags": ["physics", "fluids", "buoyancy"]}
```

## Allowed source types (Sovereignty Gate)

| `source_type` | Meaning |
| --- | --- |
| `authoritative_reference` | Established reference works, textbooks, official data. |
| `peer_reviewed` | Peer-reviewed scientific or technical literature. |
| `standards_body` | Publications of standards bodies (for example SI, ISO, NIST). |
| `empirical_walked` | Results verified by direct measurement, experiment, or reproduction. |
| `mathematical_axiom` | Definitions, axioms, and proven mathematical results. |

Rejected: `social_media`, `unverified_web`, anonymous blogs, forums, hearsay,
and any entry that cites social or unverified web platforms (for example
x.com, twitter.com, reddit.com) as its source.

## Zero-PII Gate

Entries must not contain personal information or secrets, including email
addresses, phone numbers, social security numbers, street addresses, payment
card numbers, API keys or tokens, private key blocks, or personal ID numbers.

## How submissions are screened

Run the screener from the repository root:

```bash
python3 scripts/screen_submission.py
```

It checks every `.jsonl` file under `submissions/` for:

1. **Secret file guard**: no key, license, database or environment files, and no private key blocks anywhere in the repository (`SECRET_FILE_BLOCKED`).
2. **Schema**: valid JSONL, required fields present and non-empty (`SCHEMA_INVALID`).
3. **Zero-PII** (`PII_REJECTED`).
4. **Sovereignty**: allowed source type and no unverified sources (`UNVERIFIED_SOURCE_REJECTED`).
5. **License**: allowed open license (`LICENSE_REJECTED`).
6. **Duplicates** within and across submission files (`DUPLICATE_REJECTED`).

A clean run ends with `INTAKE_GATE_PASSED` and exit code 0. Add `--json`
for machine-readable output, or `--repo DIR` to screen another copy. The same
check runs on every push and pull request through GitHub Actions.

## How submissions are promoted

1. A submission passes the intake gate in CI.
2. A maintainer reviews the content for accuracy, source quality, and fit.
3. Accepted entries are imported **offline** into the private Root Common
   Knowledge DB, which runs its own Zero-PII and sovereignty gates again.
4. A new snapshot is signed offline with the publisher's private key, which is
   never stored in any repository.
5. The signed snapshot is published in the read-only `veritasscript-commons`
   repository, where anyone can verify it.

Passing the gate means a submission is eligible for review, not that it is
accepted. Rejected submissions may be corrected and resubmitted.
