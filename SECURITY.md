# Security policy

## What to report

- A VeritasScript release binary whose `--verify-only` output does not match
  the published SHA-256 or Ethics Merkle Root in `releases/`.
- A case where a modified binary or commons snapshot is accepted instead of
  being refused (`HALT_TAMPER`, `HALT_COMMONS_SIG`).
- Personal information, credentials, or private key material committed to this
  repository or present in a submission.
- A submission that passes `scripts/screen_submission.py` while containing
  personal information, secrets, or an unverified source.
- A security problem in the intake screener or workflow.

## How to report

Open a GitHub issue in this repository for non-sensitive problems. Do **not**
paste private keys, credentials, license files, or personal information into
an issue; describe where the problem is and which check fails instead.

## Check submissions yourself

```bash
python3 scripts/screen_submission.py
```

Exit code 0 and `INTAKE_GATE_PASSED` mean the schema, Zero-PII, sovereignty,
license, duplicate and secret-file checks all passed.

## Key handling

No private keys, signing keys, or license files belong in this repository.
The publisher's signing key for the Root Common Knowledge DB is kept offline
and is never stored here.
