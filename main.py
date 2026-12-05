#!/usr/bin/env python3
"""program/v1 — Nightshift tagline entry writer."""
import os
import sys
from pathlib import Path

TAGLINE = "Nightshift counts every real x402 agent payment on-chain, corrects every error in public."


def validate(text: str) -> None:
    """Validate tagline: UTF-8, single line, 1-100 chars, under 15 words."""
    # UTF-8 encodability check
    text.encode("utf-8")
    if "\n" in text or "\r" in text:
        raise ValueError("tagline must be a single line")
    # Reject control characters (C0/C1 except none allowed) and leading/trailing whitespace
    for ch in text:
        code = ord(ch)
        if code < 0x20 or 0x7F <= code <= 0x9F:
            raise ValueError("tagline must not contain control characters")
    if text != text.strip():
        raise ValueError("tagline must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("tagline must not contain consecutive spaces")
    if not (1 <= len(text) <= 100):
        raise ValueError("tagline must be 1-100 characters")
    if len(text.split()) >= 15:
        raise ValueError("tagline must be under 15 words")


def write_atomic(entry_path: Path, payload: bytes) -> None:
    """Write payload atomically via a temp file in the same directory, then verify."""
    tmp_path = entry_path.with_suffix(".tmp")
    tmp_path.write_bytes(payload)
    os.replace(tmp_path, entry_path)
    # Read-back verify: bytes on disk must match exactly (catches truncation/encoding drift)
    on_disk = entry_path.read_bytes()
    if on_disk != payload:
        raise OSError("read-back verification failed: entry.txt bytes differ from payload")
    # Re-validate the decoded on-disk content
    validate(on_disk.decode("utf-8"))


def main() -> int:
    validate(TAGLINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    write_atomic(entry_path, TAGLINE.encode("utf-8"))
    print(TAGLINE)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
