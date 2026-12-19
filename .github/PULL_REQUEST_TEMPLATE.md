## Summary

<!-- What does this pull request change? Link related issues. -->

## Type of change

- [ ] Dataset submission (adds or updates a `.jsonl` file under `submissions/`)
- [ ] Documentation / release notes
- [ ] Intake screener or workflow

## Checklist for dataset submissions

- [ ] The file is under `submissions/` and is valid `.jsonl` (one JSON object per line).
- [ ] Every entry has non-empty `domain`, `title`, `fact`, `source_type`, `source_ref` and `license`.
- [ ] **Zero-PII:** no personal information, credentials, or private keys anywhere in the submission.
- [ ] **Verified source:** every entry uses `authoritative_reference`, `peer_reviewed`, `standards_body`, `empirical_walked`, or `mathematical_axiom`; no social media or unverified web sources.
- [ ] **License:** every entry is public domain, CC0, CC-BY, or from an open standard, and I have the right to contribute it.
- [ ] No duplicate entries within or across submission files.
- [ ] `python3 scripts/screen_submission.py` ends with `INTAKE_GATE_PASSED`.

## Checklist for all pull requests

- [ ] No `*.key`, `*.pem`, `*.lic`, database, or `.env` files are included.
- [ ] No personal names, emails, or private paths appear in the changes.

<!--
Passing the intake gate does not publish anything to the Root Common Knowledge DB.
Accepted candidates are promoted offline by a maintainer and published as a newly
signed snapshot in the read-only veritasscript-commons repository.
-->
