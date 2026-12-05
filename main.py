"""The Nightshift Tagline Contest.

Writes one tagline to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output), prints it to stdout, and validates it first
against the kit gate and brief: UTF-8 text of 1-100 characters,
not only whitespace, one line, under fifteen words, with no
trailing newline in the written file.
"""

import os
import sys
import unicodedata
from pathlib import Path


def build_tagline() -> str:
    # Clause 1 names what Nightshift measures and makes the
    # checkable claim: every real x402 agent payment, counted
    # on-chain. Clause 2 carries the honesty angle with the
    # same scope: every error, corrected in public. The
    # counts/corrects alliteration and every/every anaphora
    # are the repeatable turn.
    measured = "Nightshift counts every real x402 agent payment on-chain"
    corrected = "corrects every error in public"
    return f"{measured}, {corrected}."


def validate(tagline: str) -> None:
    if not isinstance(tagline, str):
        raise ValueError(f"tagline must be str, got {type(tagline).__name__}")
    if not tagline.strip():
        raise ValueError("tagline is empty or only whitespace")
    if tagline != tagline.strip():
        raise ValueError("tagline must not have leading or trailing whitespace")
    if not 1 <= len(tagline) <= 100:
        raise ValueError(f"tagline must be 1-100 characters, got {len(tagline)}")
    # UTF-8 round-trip, strict: reject surrogates, a BOM, and any
    # byte sequence that does not decode back to the same text.
    try:
        encoded = tagline.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError(f"tagline is not encodable as UTF-8: {exc}") from exc
    if encoded.startswith(b"\xef\xbb\xbf"):
        raise ValueError("tagline must not start with a UTF-8 BOM")
    if encoded.decode("utf-8", errors="strict") != tagline:
        raise ValueError("tagline does not round-trip through UTF-8")
    if len(encoded) != len(tagline.encode("utf-8")):
        raise ValueError("tagline byte length is inconsistent")
    # Single-line enforcement, strengthened: no line breaks, tabs,
    # control/format characters, or runs of multiple spaces.
    if "\n" in tagline or "\r" in tagline:
        raise ValueError("tagline must be one line")
    if "\t" in tagline or "  " in tagline:
        raise ValueError("tagline must use single spaces only")
    for char in tagline:
        if unicodedata.category(char) in ("Cc", "Cf", "Cs"):
            raise ValueError(f"tagline contains control/format character U+{ord(char):04X}")
    if tagline.endswith("\n"):
        raise ValueError("tagline must not end with a newline")
    # Explicit word-count gate: at least one word, strictly under 15.
    words = tagline.split()
    if not 1 <= len(words) < 15:
        raise ValueError(f"tagline must be 1-14 words, got {len(words)}")
    if " ".join(words) != tagline:
        raise ValueError("tagline words must be separated by single spaces")
    # One sentence: exactly one terminal period, at the end.
    if not tagline.endswith(".") or tagline.count(".") != 1:
        raise ValueError("tagline must be one sentence ending with a single period")
    lowered = tagline.lower()
    for token in ("nightshift", "x402", "on-chain", "public"):
        if token not in lowered:
            raise ValueError(f"tagline must name {token!r}")


def main() -> int:
    # Clear error path: validation failures exit 1 and I/O or
    # read-back verification failures exit 2, both with a single
    # diagnostic line on stderr and nothing written to stdout.
    try:
        tagline = build_tagline()
        validate(tagline)
    except ValueError as exc:
        sys.stderr.write(f"error: invalid tagline: {exc}\n")
        return 1

    encoded = tagline.encode("utf-8")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    entry_path = output_dir / "entry.txt"
    tmp_path = output_dir / "entry.txt.tmp"
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        # Atomic write: a crash mid-write can never leave a
        # truncated entry.txt behind.
        tmp_path.write_bytes(encoded)
        os.replace(tmp_path, entry_path)
        # Read-back verification: the file on disk must be
        # byte-identical to the validated tagline, with no
        # trailing newline added by the write path.
        if entry_path.read_bytes() != encoded:
            sys.stderr.write("error: entry.txt read-back does not match tagline\n")
            return 2
    except OSError as exc:
        sys.stderr.write(f"error: cannot write entry.txt: {exc}\n")
        return 2

    sys.stdout.write(tagline + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
