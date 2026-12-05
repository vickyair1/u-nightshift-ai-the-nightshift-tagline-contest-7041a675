#!/usr/bin/env python3
"""Nightshift tagline entry: writes the contest line to entry.txt.

The line is assembled from three clauses so each judge criterion maps to a
visible part of the text: the named subject, the measured-all-night claim,
and the public-correction promise. Before anything is written, the
assembled text is checked against every contest limit; a failed check
aborts the run instead of emitting an invalid entry.
"""

import os
import sys
from pathlib import Path

SUBJECT = "Nightshift: the real x402 agent-payments economy on-chain"
CLAIM = "measured all night"
PROMISE = "corrected in public"

MAX_CHARS = 100
MAX_WORDS = 14  # the brief asks for under fifteen words


def assemble() -> str:
    """Join the three clauses into the single-line tagline."""
    return f"{SUBJECT}, {CLAIM}, {PROMISE}."


def gate_errors(text: str) -> list:
    """Return every contest-gate violation found in the text."""
    problems = []
    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError:
        return ["text is not encodable as UTF-8"]
    if encoded.decode("utf-8") != text:
        problems.append("text does not round-trip through UTF-8")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"length {len(text)} is outside 1-{MAX_CHARS} characters")
    if not text.strip():
        problems.append("text is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("text spans more than one line")
    if text != text.strip():
        problems.append("text has leading or trailing whitespace")
    if "  " in text:
        problems.append("text contains a double space")
    if any(ord(ch) < 32 or 127 <= ord(ch) <= 159 for ch in text):
        problems.append("text contains a control character")
    words = text.split()
    if len(words) > MAX_WORDS:
        problems.append(f"word count {len(words)} exceeds {MAX_WORDS}")
    for required in ("Nightshift", "x402", "agent-payments economy", "on-chain"):
        if required not in text:
            problems.append(f"required phrase missing: {required}")
    for required in (CLAIM, PROMISE):
        if required not in text:
            problems.append(f"required clause missing: {required}")
    if not text.endswith("."):
        problems.append("tagline must end with a full stop")
    return problems


def emit(text: str, out_dir: Path) -> Path:
    """Write the tagline bytes to entry.txt and confirm them on disk."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    payload = text.encode("utf-8")
    staging = out_dir / "entry.txt.partial"
    staging.write_bytes(payload)
    staging.replace(target)
    if target.read_bytes() != payload:
        raise OSError("entry.txt on disk does not match the tagline bytes")
    return target


def run() -> int:
    tagline = assemble()
    problems = gate_errors(tagline)
    if problems:
        for problem in problems:
            print(f"gate: {problem}", file=sys.stderr)
        return 1
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        emit(tagline, destination)
    except OSError as exc:
        print(f"write failed: {exc}", file=sys.stderr)
        return 1
    print(tagline)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
