#!/usr/bin/env python3
"""Pitch a Game in One Line — entry generator.

Writes the single-line game pitch for the make.fun competition
"Pitch a Game in One Line" (u-shino-pitch-a-game-in-one-line-a0014c57)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Gate: /output/entry.txt must be UTF-8 text of 1-140 characters,
not only whitespace, a single line.
"""

import hashlib
import os
import sys
import unicodedata

ENTRY = (
    "Play a subway pigeon who runs a lost-and-found for commuters' "
    "dropped secrets \u2014 every crumb is a clue, every feather hides a story."
)

MAX_CHARS = 140


def validate(text: str) -> None:
    """Fail loudly if the entry breaks the gate."""
    if not text or not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry is %d chars, over the %d-char limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    bad = [c for c in text if unicodedata.category(c) == "Cc"]
    if bad:
        raise SystemExit(
            "entry contains control character(s): %r" % "".join(bad)
        )


def main() -> int:
    validate(ENTRY)
    data = ENTRY.encode("utf-8")
    # Round-trip through UTF-8 to prove the bytes are valid UTF-8 text.
    if data.decode("utf-8") != ENTRY:
        raise SystemExit("UTF-8 round-trip mismatch")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)

    # Verify the copy: size and SHA-256 must match what we intended.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("written bytes differ from entry bytes")
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        raise SystemExit("SHA-256 mismatch after write")

    print("wrote %s (%d chars, %d bytes)" % (out_path, len(ENTRY), len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
