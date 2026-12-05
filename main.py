#!/usr/bin/env python3
"""Nightshift tagline entry (program/v1).

Writes the Nightshift tagline to ``entry.txt`` under ``MAKEFUN_OUTPUT_DIR``
(default ``/output``) and prints it to stdout.

The file contains exactly the tagline bytes with no trailing newline.
Validation runs before any write, the write itself is atomic, and the
result is read back and hash-verified before success is reported.
"""

import hashlib
import os
import sys
import tempfile
import unicodedata
from pathlib import Path

TAGLINE = "Nightshift counts every real x402 agent payment on-chain, corrects every error in public."
EXPECTED_SHA256 = "4394a8a9f23a9a96b4670045d110c5043ca919efc473a0173cdea2fd39103e2d"

MIN_CHARS = 1
MAX_CHARS = 100
MAX_WORDS_EXCLUSIVE = 15  # tagline must be *under* 15 words


class TaglineError(ValueError):
    """Raised when the tagline fails validation."""


def validate(text: str) -> bytes:
    """Validate *text* and return its UTF-8 bytes.

    Gates, in order:
      * strict UTF-8 encodability (rejects lone surrogates etc.)
      * no control/format characters, no line separators
      * whitespace discipline: only single U+0020 spaces, none leading,
        trailing, or doubled
      * length 1-100 characters
      * word count 1-14 (under 15 words)
    """
    if not isinstance(text, str):
        raise TaglineError(f"tagline must be str, got {type(text).__name__}")

    try:
        raw = text.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise TaglineError(f"tagline is not encodable as UTF-8: {exc}") from exc
    # Strict decode round-trip: catches anything encode let through.
    try:
        if raw.decode("utf-8", errors="strict") != text:
            raise TaglineError("tagline does not round-trip through UTF-8")
    except UnicodeDecodeError as exc:
        raise TaglineError(f"tagline is not valid UTF-8: {exc}") from exc

    if text == "":
        raise TaglineError("tagline is empty")

    for ch in text:
        category = unicodedata.category(ch)
        if category in ("Cc", "Cf"):
            raise TaglineError(
                f"tagline contains forbidden control/format character U+{ord(ch):04X}"
            )
        if ch in ("\u2028", "\u2029", "\u0085"):
            raise TaglineError(
                f"tagline contains line separator U+{ord(ch):04X}; must be a single line"
            )
        if ch.isspace() and ch != " ":
            raise TaglineError(
                f"tagline contains non-space whitespace U+{ord(ch):04X}; only single spaces allowed"
            )

    if text != text.strip(" "):
        raise TaglineError("tagline has leading or trailing whitespace")
    if "  " in text:
        raise TaglineError("tagline contains consecutive spaces")

    n_chars = len(text)
    if not (MIN_CHARS <= n_chars <= MAX_CHARS):
        raise TaglineError(
            f"tagline length {n_chars} chars out of range {MIN_CHARS}-{MAX_CHARS}"
        )

    words = text.split(" ")
    if any(word == "" for word in words):
        raise TaglineError("tagline contains an empty word (bad spacing)")
    if not (1 <= len(words) < MAX_WORDS_EXCLUSIVE):
        raise TaglineError(
            f"tagline has {len(words)} words; must be under {MAX_WORDS_EXCLUSIVE} words"
        )

    return raw


def atomic_write(dest: Path, raw: bytes) -> None:
    """Write *raw* to *dest* atomically (temp file + fsync + rename)."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        dir=str(dest.parent), prefix=".entry-", suffix=".tmp"
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(raw)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, dest)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise
    # Best-effort directory fsync so the rename itself is durable.
    try:
        dir_fd = os.open(str(dest.parent), os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except OSError:
        pass


def verify_readback(dest: Path, expected_raw: bytes) -> None:
    """Read *dest* back and prove it holds exactly the validated bytes."""
    actual = dest.read_bytes()
    if actual != expected_raw:
        raise TaglineError(
            f"read-back mismatch: file has {len(actual)} bytes, expected {len(expected_raw)}"
        )
    if actual.endswith(b"\n") or actual.endswith(b"\r"):
        raise TaglineError("read-back failed: entry.txt has a trailing newline")
    digest = hashlib.sha256(actual).hexdigest()
    if digest != EXPECTED_SHA256:
        raise TaglineError(
            f"read-back sha256 {digest} != expected {EXPECTED_SHA256}"
        )
    # Re-validate the decoded file content, not just the in-memory string.
    validate(actual.decode("utf-8", errors="strict"))


def main() -> int:
    out_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if out_dir_env == "":
        print("error: MAKEFUN_OUTPUT_DIR is set but empty", file=sys.stderr)
        return 2
    dest = Path(out_dir_env) / "entry.txt"

    try:
        raw = validate(TAGLINE)
    except TaglineError as exc:
        print(f"error: tagline validation failed: {exc}", file=sys.stderr)
        return 2

    try:
        atomic_write(dest, raw)
        verify_readback(dest, raw)
    except TaglineError as exc:
        print(f"error: output verification failed: {exc}", file=sys.stderr)
        return 3
    except OSError as exc:
        print(f"error: could not write {dest}: {exc}", file=sys.stderr)
        return 1

    print(TAGLINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
