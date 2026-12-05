"""The Nightshift Tagline Contest.

Writes one tagline to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output), prints it to stdout, and validates it first
against the kit gate and brief: UTF-8 text of 1-100 characters,
not only whitespace, one line, under fifteen words, with no
trailing newline in the written file.
"""

import os
import sys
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
    if not tagline.strip():
        raise ValueError("tagline is empty or only whitespace")
    if not 1 <= len(tagline) <= 100:
        raise ValueError(f"tagline must be 1-100 characters, got {len(tagline)}")
    if tagline.encode("utf-8").decode("utf-8") != tagline:
        raise ValueError("tagline does not round-trip through UTF-8")
    if "\n" in tagline or "\r" in tagline:
        raise ValueError("tagline must be one line")
    if tagline.endswith("\n"):
        raise ValueError("tagline must not end with a newline")
    words = tagline.split()
    if not len(words) < 15:
        raise ValueError(f"tagline must be under fifteen words, got {len(words)}")
    lowered = tagline.lower()
    for token in ("nightshift", "x402", "on-chain", "public"):
        if token not in lowered:
            raise ValueError(f"tagline must name {token!r}")


def main() -> int:
    tagline = build_tagline()
    validate(tagline)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(tagline.encode("utf-8"))

    sys.stdout.write(tagline + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
