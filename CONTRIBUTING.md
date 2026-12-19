# Contributing to VeritasScript Community

Thanks for helping improve VeritasScript. There are four ways to contribute.

## 1. Report a bug

Open an issue with the **Bug report** form. Include your OS, the VeritasScript
version, and the output of `--verify-only`. Remove personal information,
license files and keys from anything you paste.

## 2. Request an upgrade

Open an issue with the **Upgrade request** form. Describe the problem, the
behavior you would like, and which tiers it affects.

## 3. Submit a dataset

- Follow the schema in `submissions/README.md`.
- Add a `.jsonl` file under `submissions/` in a pull request, or open a
  **Dataset submission** issue with a link.
- Run `python3 scripts/screen_submission.py` and make sure it prints
  `INTAKE_GATE_PASSED`.
- Only submit data you have the right to contribute under an open license.

## 4. Improve documentation

Documentation and release-note fixes are welcome as pull requests.

## Ground rules

- **Zero-PII:** no personal information about anyone, including yourself.
- **No secrets:** never commit keys, licenses, databases, tokens or `.env` files.
- **Verified sources:** knowledge claims should cite authoritative references,
  peer-reviewed work, standards bodies, empirically walked results, or
  mathematical definitions and proofs.
- **Be respectful.** Ethics and respect for people come first.

## What happens next

Maintainers triage issues and review pull requests. Fixes and features that
ship are listed in `CHANGELOG.md` and in `releases/`. Dataset candidates
that pass screening and review are promoted offline into the Root Common
Knowledge DB and published as a newly signed snapshot in the read-only
`veritasscript-commons` repository.

## Licensing of contributions

By contributing, you agree that your contributions are licensed under the
repository license: Apache-2.0 for code and templates, CC BY 4.0 for
documentation and submissions (see `LICENSE`).
