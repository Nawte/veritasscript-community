#!/usr/bin/env python3
"""VeritasScript Community intake gate.

Screens every dataset submission file (*.jsonl) under submissions/
before a maintainer reviews it. Standard library only; Python 3.8+.

Checks
  1. Secret/private-key leak guard over the whole repository
  2. Valid JSONL and schema (required fields present, non-empty strings)
  3. Zero-PII gate (emails, phones, SSNs, street addresses, Luhn card
     numbers, API keys/tokens, private key blocks, personal IDs)
  4. Sovereignty gate (allowed source_type; no social media / unverified web)
  5. License check (public domain, CC0, CC-BY, open standard)
  6. Duplicate detection within and across submission files

Exit code 0 and INTAKE_GATE_PASSED mean every submission passed.
Any failure prints the matching rejection code and exits non-zero:
  SECRET_FILE_BLOCKED (2), SCHEMA_INVALID (3), PII_REJECTED (4),
  UNVERIFIED_SOURCE_REJECTED (5), LICENSE_REJECTED (6), DUPLICATE_REJECTED (7).

Usage:
  python3 scripts/screen_submission.py [--repo DIR] [--json]
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

REQUIRED_FIELDS = ("domain", "title", "fact", "source_type", "source_ref", "license")
OPTIONAL_FIELDS = ("tags", "submitted_by")
ALLOWED_FIELDS = set(REQUIRED_FIELDS) | set(OPTIONAL_FIELDS)

ALLOWED_SOURCE_TYPES = {
    "authoritative_reference",
    "peer_reviewed",
    "standards_body",
    "empirical_walked",
    "mathematical_axiom",
}

BLOCKED_SOURCE_TYPES = {
    "social_media",
    "unverified_web",
    "anonymous_blog",
    "forum",
    "hearsay",
    "rumor",
}

UNVERIFIED_SOURCE_PATTERNS = [
    re.compile(
        r"(?:^|[^\w-])(?:twitter\.com|x\.com|reddit\.com|redd\.it|tiktok\.com|facebook\.com|"
        r"instagram\.com|4chan\.org|discord\.gg|discord\.com|threads\.net|bsky\.app|t\.me|"
        r"youtube\.com|youtu\.be|quora\.com|medium\.com|blogspot\.com|wordpress\.com|substack\.com)"
        r"(?:[^\w-]|$)",
        re.I,
    ),
    re.compile(
        r"\b(?:social[_\s-]?media|unverified[_\s-]?web|anonymous[_\s-]?blog|random[_\s-]?forum|"
        r"hearsay|rumou?r)\b",
        re.I,
    ),
]

ALLOWED_LICENSE_PATTERNS = [
    re.compile(r"^(?:public[ _-]?domain(?:[ _-]?(?:mark(?:[ _-]?1\.0)?|dedication))?|pd|pdm(?:[ _-]?1\.0)?)$", re.I),
    re.compile(r"^cc0(?:[ _-]?1\.0)?(?:[ _-]?universal)?$", re.I),
    re.compile(r"^cc[ _-]?by(?:[ _-]?[1-4]\.0)?$", re.I),
    re.compile(r"^open[ _-]?standard$", re.I),
]

# --- Zero-PII detectors (aligned with the Root Common Knowledge DB gates) ---
RE_EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
RE_PHONE_US = re.compile(r"(?<!\d)(?:\+?1[-.\s]?)?(?:\(\d{3}\)|\d{3})[-.\s]\d{3}[-.\s]\d{4}(?!\d)")
RE_PHONE_INTL = re.compile(r"(?<!\d)\+[2-9]\d{0,2}[-.\s]\d{2,4}[-.\s]\d{3,4}[-.\s]\d{3,4}(?!\d)")
RE_SSN = re.compile(r"\b(?!000|666|9\d\d)\d{3}[-\s](?!00)\d{2}[-\s](?!0000)\d{4}\b")
RE_SSN_LABEL = re.compile(r"\b(?:ssn|social\s+security(?:\s+number)?)\s*[:=#]?\s*\d{3}[-\s]?\d{2}[-\s]?\d{4}\b", re.I)
RE_STREET_ADDR = re.compile(
    r"\b\d{1,6}\s+(?:[NSEW]\.?\s+)?[A-Za-z0-9.'-]+\s+(?:[A-Za-z0-9.'-]+\s+)?"
    r"(?:Street|St\.?|Avenue|Ave\.?|Road|Rd\.?|Boulevard|Blvd\.?|Drive|Dr\.?|Lane|Ln\.?|"
    r"Court|Ct\.?|Parkway|Pkwy\.?|Circle|Cir\.?|Place|Pl\.?|Terrace|Ter\.?)\b",
    re.I,
)
RE_PO_BOX = re.compile(r"\bP\.?\s?O\.?\s+Box\s+\d+\b", re.I)
RE_CC_CANDIDATE = re.compile(r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)")
RE_API_KEYS = [
    ("api_key_sk", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b")),
    ("api_key_github", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("api_key_aws", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("api_key_google", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("api_key_slack", re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{10,}\b")),
    ("private_key_pem", re.compile(r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY(?: BLOCK)?-----")),
    ("putty_private_key", re.compile(r"PuTTY-User-Key-File-\d")),
    ("bearer_token", re.compile(r"\bBearer\s+[A-Za-z0-9._~+/=-]{20,}\b")),
    (
        "secret_assignment",
        re.compile(
            r"\b(?:api[_-]?key|secret[_-]?key|access[_-]?token|auth[_-]?token|password|passwd)\s*[:=]\s*['\"]?[A-Za-z0-9._/+=-]{10,}['\"]?",
            re.I,
        ),
    ),
]
RE_PERSONAL_ID = re.compile(
    r"\b(?:dob|date\s+of\s+birth)\s*[:=]\s*\d{1,4}[-/]\d{1,2}[-/]\d{1,4}\b|"
    r"\b(?:driver'?s?\s+license|passport)\s*(?:no\.?|num(?:ber)?|#)?\s*[:=]?\s*[A-Z0-9-]{6,}\b",
    re.I,
)

SECRET_FILE_PATTERNS = (
    "*.key", "*.pem", "*.lic", "*.p12", "*.pfx", "*.ppk", "*.jks", "*.keystore",
    "*.db", "*.db-wal", "*.db-shm", "*.sqlite", "*.sqlite3",
    ".env", ".env.*", "id_rsa*", "id_ed25519*", "id_ecdsa*", "id_dsa*", "*.kdbx",
)
SKIP_DIRS = {".git", "__pycache__"}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".jsonl", ".yml", ".yaml", ".py", ".csv", ".toml", ".cfg", ".ini", ""}
RE_PRIVATE_KEY_BLOCK = re.compile(r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY(?: BLOCK)?-----|PuTTY-User-Key-File-\d")

EXIT_CODES = {
    "SECRET_FILE_BLOCKED": 2,
    "SCHEMA_INVALID": 3,
    "PII_REJECTED": 4,
    "UNVERIFIED_SOURCE_REJECTED": 5,
    "LICENSE_REJECTED": 6,
    "DUPLICATE_REJECTED": 7,
}
# Lower number = reported first when several kinds of failure occur.
PRIORITY = ["SECRET_FILE_BLOCKED", "SCHEMA_INVALID", "PII_REJECTED", "UNVERIFIED_SOURCE_REJECTED",
            "LICENSE_REJECTED", "DUPLICATE_REJECTED"]


def luhn_valid(digits: str) -> bool:
    if not digits.isdigit() or not (13 <= len(digits) <= 19):
        return False
    total = 0
    for i, ch in enumerate(reversed(digits)):
        n = int(ch)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


def scan_pii_text(text: str) -> List[str]:
    hits: List[str] = []
    if RE_EMAIL.search(text):
        hits.append("email")
    if RE_PHONE_US.search(text) or RE_PHONE_INTL.search(text):
        hits.append("phone")
    if RE_SSN.search(text) or RE_SSN_LABEL.search(text):
        hits.append("ssn")
    if RE_STREET_ADDR.search(text) or RE_PO_BOX.search(text):
        hits.append("street_address")
    for m in RE_CC_CANDIDATE.finditer(text):
        if luhn_valid(re.sub(r"[ -]", "", m.group(0))):
            hits.append("credit_card")
            break
    for name, rx in RE_API_KEYS:
        if rx.search(text):
            hits.append(name)
    if RE_PERSONAL_ID.search(text):
        hits.append("personal_id")
    return hits


def flatten_strings(value: Any) -> List[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        out: List[str] = []
        for k, v in value.items():
            out.append(str(k))
            out.extend(flatten_strings(v))
        return out
    if isinstance(value, list):
        out = []
        for v in value:
            out.extend(flatten_strings(v))
        return out
    return []


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip().lower()).rstrip(".")


def check_secret_files(repo: Path) -> List[Dict[str, str]]:
    problems: List[Dict[str, str]] = []
    for path in sorted(repo.rglob("*")):
        rel_parts = path.relative_to(repo).parts
        if any(p in SKIP_DIRS for p in rel_parts):
            continue
        if not path.is_file():
            continue
        name = path.name
        rel = str(path.relative_to(repo))
        if any(fnmatch.fnmatch(name.lower(), pat) for pat in SECRET_FILE_PATTERNS):
            problems.append({"file": rel, "reason": "forbidden_secret_or_key_file"})
            continue
        if path.suffix.lower() in TEXT_SUFFIXES:
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            if RE_PRIVATE_KEY_BLOCK.search(text):
                problems.append({"file": rel, "reason": "private_key_block_in_file"})
    return problems


def iter_submission_files(repo: Path) -> List[Path]:
    sub = repo / "submissions"
    if not sub.is_dir():
        return []
    return sorted(p for p in sub.rglob("*.jsonl") if p.is_file())


def license_ok(value: str) -> bool:
    v = value.strip()
    return any(rx.match(v) for rx in ALLOWED_LICENSE_PATTERNS)


def screen(repo: Path) -> Dict[str, Any]:
    rejections: List[Dict[str, Any]] = []
    files = iter_submission_files(repo)
    entries_checked = 0

    for prob in check_secret_files(repo):
        rejections.append({"code": "SECRET_FILE_BLOCKED", "file": prob["file"], "line": None,
                           "detail": prob["reason"]})

    seen_content: Dict[Tuple[str, str, str], str] = {}
    seen_title: Dict[Tuple[str, str], str] = {}

    for path in files:
        rel = str(path.relative_to(repo))
        try:
            raw = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            rejections.append({"code": "SCHEMA_INVALID", "file": rel, "line": None,
                               "detail": f"unreadable_file:{type(exc).__name__}"})
            continue

        for lineno, line in enumerate(raw.splitlines(), 1):
            if not line.strip():
                continue
            where = f"{rel}:{lineno}"
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as exc:
                rejections.append({"code": "SCHEMA_INVALID", "file": rel, "line": lineno,
                                   "detail": f"invalid_json:{exc.msg}"})
                pii = scan_pii_text(line)
                if pii:
                    rejections.append({"code": "PII_REJECTED", "file": rel, "line": lineno,
                                       "detail": "pii_detected:" + ",".join(sorted(set(pii)))})
                continue
            if not isinstance(obj, dict):
                rejections.append({"code": "SCHEMA_INVALID", "file": rel, "line": lineno,
                                   "detail": "entry_not_object"})
                continue
            entries_checked += 1

            # Schema
            schema_problems: List[str] = []
            for f in REQUIRED_FIELDS:
                if f not in obj:
                    schema_problems.append(f"missing_field:{f}")
                elif not isinstance(obj[f], str):
                    schema_problems.append(f"field_not_string:{f}")
                elif not obj[f].strip():
                    schema_problems.append(f"empty_field:{f}")
            for f in obj:
                if f not in ALLOWED_FIELDS:
                    schema_problems.append(f"unknown_field:{f}")
            if "tags" in obj and not (isinstance(obj["tags"], list) and all(isinstance(t, str) for t in obj["tags"])):
                schema_problems.append("tags_not_string_list")
            if "submitted_by" in obj and not isinstance(obj["submitted_by"], str):
                schema_problems.append("field_not_string:submitted_by")
            for p in schema_problems:
                rejections.append({"code": "SCHEMA_INVALID", "file": rel, "line": lineno, "detail": p})

            # Zero-PII (all string values, including unknown fields)
            pii: List[str] = []
            for s in flatten_strings(obj):
                pii.extend(scan_pii_text(s))
            if pii:
                rejections.append({"code": "PII_REJECTED", "file": rel, "line": lineno,
                                   "detail": "pii_detected:" + ",".join(sorted(set(pii)))})

            # Sovereignty
            st = obj.get("source_type")
            if isinstance(st, str) and st.strip():
                stn = st.strip().lower()
                if stn in BLOCKED_SOURCE_TYPES:
                    rejections.append({"code": "UNVERIFIED_SOURCE_REJECTED", "file": rel, "line": lineno,
                                       "detail": f"blocked_source_type:{stn}"})
                elif stn not in ALLOWED_SOURCE_TYPES:
                    rejections.append({"code": "UNVERIFIED_SOURCE_REJECTED", "file": rel, "line": lineno,
                                       "detail": f"disallowed_source_type:{stn}"})
            sov_text = " ".join(flatten_strings({k: v for k, v in obj.items() if k in ("source_type", "source_ref", "fact", "title")}))
            for rx in UNVERIFIED_SOURCE_PATTERNS:
                m = rx.search(sov_text)
                if m:
                    rejections.append({"code": "UNVERIFIED_SOURCE_REJECTED", "file": rel, "line": lineno,
                                       "detail": "unverified_source_reference:" + m.group(0).strip()})
                    break

            # License
            lic = obj.get("license")
            if isinstance(lic, str) and lic.strip() and not license_ok(lic):
                rejections.append({"code": "LICENSE_REJECTED", "file": rel, "line": lineno,
                                   "detail": "license_not_allowed:" + lic.strip()[:60]})

            # Duplicates (only for well-formed entries)
            if not schema_problems:
                ck = (norm(obj["domain"]), norm(obj["title"]), norm(obj["fact"]))
                tk = (norm(obj["domain"]), norm(obj["title"]))
                if ck in seen_content:
                    rejections.append({"code": "DUPLICATE_REJECTED", "file": rel, "line": lineno,
                                       "detail": f"duplicate_entry_of:{seen_content[ck]}"})
                elif tk in seen_title:
                    rejections.append({"code": "DUPLICATE_REJECTED", "file": rel, "line": lineno,
                                       "detail": f"duplicate_domain_title_of:{seen_title[tk]}"})
                else:
                    seen_content[ck] = where
                    seen_title[tk] = where

    codes = sorted({r["code"] for r in rejections}, key=PRIORITY.index)
    return {
        "result": "INTAKE_GATE_PASSED" if not rejections else codes[0],
        "passed": not rejections,
        "submission_files": [str(p.relative_to(repo)) for p in files],
        "entries_checked": entries_checked,
        "rejection_codes": codes,
        "rejections": rejections,
    }


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Screen VeritasScript community dataset submissions.")
    ap.add_argument("--repo", default=None, help="repository root (default: parent of scripts/)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args(argv)

    repo = Path(args.repo).resolve() if args.repo else Path(__file__).resolve().parent.parent
    res = screen(repo)

    if args.json:
        print(json.dumps(res, indent=2, sort_keys=True))
    else:
        print("VeritasScript Community Intake Gate")
        print(f"  repository:        {repo}")
        print(f"  submission files:  {len(res['submission_files'])}")
        for f in res["submission_files"]:
            print(f"    - {f}")
        print(f"  entries checked:   {res['entries_checked']}")
        if res["passed"]:
            print("  schema:            OK")
            print("  zero_pii:          OK (pii_violations=0)")
            print("  sovereignty:       OK")
            print("  license:           OK")
            print("  duplicates:        OK")
            print("  secret_file_guard: OK")
            print("INTAKE_GATE_PASSED")
        else:
            for r in res["rejections"]:
                loc = r["file"] + (f":{r['line']}" if r["line"] else "")
                print(f"  {r['code']}  {loc}  {r['detail']}")
            for c in res["rejection_codes"]:
                print(c)
            print("INTAKE_GATE_FAILED")

    if res["passed"]:
        return 0
    return EXIT_CODES[res["result"]]


if __name__ == "__main__":
    sys.exit(main())
