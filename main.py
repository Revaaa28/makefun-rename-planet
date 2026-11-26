#!/usr/bin/env python3
"""Rename the Planet — make.fun entry (program/v1).

Writes a single original one-line planet rename (93 characters, UTF-8) to
/output/entry.txt. Fully deterministic: no input, no network, no randomness,
no environment reads — the same bytes on every run.

The line was chosen by manual ranking of 16 original candidates against the
kit judge brief (see candidates.md in the build workdir): names the planet
with a funny new name plus the why, idea-driven joke, planet-specific trait,
freshness, tight wording.
"""

import os

LINE = (
    "Rename Venus 'Overtime' \u2014 one day there outlasts its whole year, "
    "so nobody's shift ever ends."
)

# Pin: the line selected by manual ranking. Any drift here changes the entry,
# so validation fails loudly instead of writing a different line.
EXPECTED_LENGTH = 93


def validate_entry(text: str) -> str:
    """Enforce the kit entry gates (RULES.txt) on ``text`` and return it.

    Gates:
    - must be a str, not whitespace-only
    - length 1-200 characters
    - exactly one line: no newline anywhere, and no trailing newline
    - exactly EXPECTED_LENGTH characters (the pinned winning line)
    - no control characters (U+0000-U+001F, U+007F)

    Raises ValueError on the first failing gate.
    """
    if not isinstance(text, str):
        raise ValueError(f"entry must be str, got {type(text).__name__}")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if not 1 <= len(text) <= 200:
        raise ValueError(
            f"entry must be 1-200 characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line (no newline)")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry must be exactly {EXPECTED_LENGTH} characters, "
            f"got {len(text)}"
        )
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(
                f"entry contains control character U+{ord(ch):04X}"
            )
    return text


def main() -> None:
    entry = validate_entry(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Read-back verification: what landed on disk must be byte-identical
    # to the validated text, or the run has failed.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != entry.encode("utf-8"):
        raise AssertionError(
            "read-back mismatch: /output/entry.txt differs from the "
            "validated entry"
        )


if __name__ == "__main__":
    main()
