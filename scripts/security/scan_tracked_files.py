#!/usr/bin/env python3
"""Supplementary high-confidence secret hygiene scan for tracked text files."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
FORBIDDEN_NAMES = {
    "credentials.json", "secrets.json", "id_rsa", "id_ed25519",
}
FORBIDDEN_SUFFIXES = {
    ".pem", ".key", ".p12", ".pfx", ".p8", ".jks", ".keystore",
    ".mobileprovision", ".kdbx",
}
PATTERNS = (
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{30,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b"),
    re.compile(r"(?i)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret)\s*[:=]\s*['\"][A-Za-z0-9_./+=-]{20,}['\"]"),
)


def tracked_paths() -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True
    )
    return [
        item.decode("utf-8", "surrogateescape")
        for item in result.stdout.split(b"\0")
        if item
    ]


def scan(paths: list[str]) -> list[str]:
    findings: list[str] = []
    for rel in paths:
        if rel == SELF:
            continue
        path = ROOT / rel
        if path.name in FORBIDDEN_NAMES or path.suffix.lower() in FORBIDDEN_SUFFIXES:
            findings.append(f"{rel}: credential-like filename or file type is tracked")
            continue
        try:
            content = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if any(pattern.search(content) for pattern in PATTERNS):
            findings.append(f"{rel}: configured high-confidence secret pattern detected")
    return findings


def main() -> int:
    paths = tracked_paths()
    findings = scan(paths)
    if findings:
        print("FAIL: possible secret material found; values are intentionally not printed.")
        for finding in findings:
            print(f"- {finding}")
        return 1
    print(
        f"PASS: scanned {len(paths)} tracked paths; no configured high-confidence "
        "patterns found. This is not a complete or historical secret scan."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
