"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one line — the funniest dating-app bio a robot vacuum cleaner
would post about itself — to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(falling back to ``/output/entry.txt``).

The line was chosen from 36 candidates, each scored 0-5 against the
judge's five published criteria (see candidates.md in the build
workdir). Winner, 25/25, unique top scorer:

    I eat dirt for a living. Looking for someone filthy.

Why it wins: one concrete image (a vacuum eating dirt is its literal
job) plus the twist in the very last word ("filthy"); the dating
idiom "for a living" / "looking for someone" is literalized by the
machine; flirty in a voice a person would swipe on; 52 characters,
nothing to cut. Originality was checked against all 1,277 live entry
titles in the competition feed plus the 3,253-entry sibling vacuum
comp: no exact match, no title sharing 4+ content words.

Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 160 characters, not only whitespace. This program enforces the
gate itself before writing, and verifies the written bytes afterwards
against the pinned sha256, so a tampered copy fails loudly instead
of submitting a different line.

Verified 2026-12-01 ~01:10 WIB: three runs from two working
directories, exit 0, byte-identical 52-byte output, sha256
b537046e6c905b1c203d97b52321231e68d09fec052b3d1c555ada43d8b870b3;
a tampered copy (one added "!") raises ValueError and exits 1.
"""

import hashlib
import os
import sys

# The entry. One line, 52 characters, no trailing newline.
LINE = "I eat dirt for a living. Looking for someone filthy."

# sha256 of LINE encoded as UTF-8, with no trailing newline.
EXPECTED_SHA256 = "b537046e6c905b1c203d97b52321231e68d09fec052b3d1c555ada43d8b870b3"

# Gate limits from the competition brief (1 to 160 characters).
MIN_CHARS = 1
MAX_CHARS = 160


def check_gate(text: str) -> None:
    """Raise ValueError unless the text passes the competition gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, gate requires "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if text.strip() == "":
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in text):
        raise ValueError("entry contains control characters")


def main() -> int:
    check_gate(LINE)

    payload = LINE.encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(
            f"entry sha256 mismatch: got {digest}, "
            f"expected {EXPECTED_SHA256}"
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write(payload)

    # Read the file back and verify byte-for-byte what was written.
    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise ValueError("written entry.txt does not match the entry")
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise ValueError("written entry.txt sha256 mismatch")

    print(f"wrote {len(written)} bytes to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
