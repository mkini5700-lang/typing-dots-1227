#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the typing-dots one-liner to entry.txt.

The line won the blind ten-variant tournament in TOURNAMENT.md and was
then revised: "typing" is now explicit so the subject lands on a first
read, and "as usual" gives the silence a lived-in history without
adding a second personal detail. The single detail is the labeled
leftovers; the punch is that, like the message, they left no note.
Standard library only, fully offline.
"""

import os
import re
from pathlib import Path

ENTRY = (
    "The typing dots vanished like my labeled leftovers: "
    "someone took the good part and, as usual, left no note."
)

MAX_CHARS = 140
# The one believable personal detail, anchored as a phrase so the
# validator can prove it appears exactly once and no second detail
# has crept in beside it.
PERSONAL_DETAIL = "my labeled leftovers"
_LINK_OR_HANDLE = re.compile(r"https?://|www\.|@\w", re.IGNORECASE)


def validate(entry: str) -> None:
    """Enforce the bounty gate and format rules before writing."""
    if entry != entry.strip() or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one tidy line, no stray whitespace")
    if "  " in entry or any(ord(char) < 32 for char in entry):
        raise ValueError("entry must carry no double spaces or controls")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")
    if "typing dots" not in entry:
        raise ValueError("entry must be about the typing dots vanishing")
    if entry.count(PERSONAL_DETAIL) != 1:
        raise ValueError("entry must carry exactly one personal detail")
    if not entry.endswith("."):
        raise ValueError("entry must land as one finished line")
    if _LINK_OR_HANDLE.search(entry):
        raise ValueError("entry must carry no links or account names")


def output_path() -> Path:
    """Resolve the output file, honouring the harness env vars."""
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return Path(output_dir) / "entry.txt"


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes directly to the final path (no temp file), then pin
    # the mode so the gate reads it regardless of the process umask.
    path.write_bytes((ENTRY + "\n").encode("utf-8"))
    path.chmod(0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
