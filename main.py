#!/usr/bin/env python3
"""One Polite Rule for the Office Microwave.

Deterministic program/v1 text entry: writes one ultra-polite rule
for a shared office microwave to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt). Standard library only; no randomness,
no input, no network.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Please, with all possible kindness, cover your food and wipe "
    "your splatters: the next person's lunch shouldn't arrive "
    "pre-seasoned with yours."
)

MAX_CHARS = 160



def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts from the spec."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII for a clean sign")
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be a single sentence ending in one period")
    if "!" in entry or "?" in entry:
        raise ValueError("a polite sign does not shout or interrogate")
    # Sign anchors: politeness, the rule, the shared-microwave truth.
    for anchor in (
        "Please",
        "all possible kindness",
        "cover your food",
        "wipe your splatters",
        "next person's lunch",
        "pre-seasoned with yours",
    ):
        if anchor not in entry:
            raise ValueError(f"entry is missing required anchor: {anchor}")



def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
