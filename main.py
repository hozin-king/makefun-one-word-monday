#!/usr/bin/env python3
"""One Word for Monday — make.fun entry (program/v1).

Writes one word, a replacement name for Monday, to /output/entry.txt.
Deterministic, no network, no randomness, no secrets.

The word: "Startday" — Monday renamed as the start of the week.
It reads as a weekday name (not a description or a mood), is easy to say
and remember after hearing it once, feels brisk rather than gloomy, and
slides into any sentence where Monday goes: "See you on Startday."
"""

import os

ENTRY = "Startday"


def valid_entry():
    """True only if the entry satisfies the gate: 1-20 chars, one word,
    letters only, first letter capitalised, no spaces, not blank, and
    not just "Monday" under a new spelling."""
    return (
        1 <= len(ENTRY) <= 20
        and ENTRY.strip() != ""
        and " " not in ENTRY
        and ENTRY.strip() == ENTRY
        and ENTRY.isalpha()
        and ENTRY[0].isupper()
        and ENTRY.lower() != "monday"
    )


def entry_error():
    """Human-readable reason the entry fails the gate, or None if valid."""
    if not ENTRY.strip():
        return "entry is blank"
    if " " in ENTRY or ENTRY.strip() != ENTRY:
        return "entry must be a single word with no spaces"
    if not 1 <= len(ENTRY) <= 20:
        return "entry must be 1-20 characters"
    if not ENTRY.isalpha():
        return "entry must contain only letters (A-Z)"
    if not ENTRY[0].isupper():
        return "entry must start with a capital letter"
    if ENTRY.lower() == "monday":
        return 'entry must be a new name, not "Monday" itself'
    return None


def self_test():
    """Small self-test: gate check + round-trip through a temp dir."""
    import tempfile

    assert valid_entry(), "ENTRY fails the 1-20 char single-word gate"
    assert len(ENTRY) == 8, f"expected 8 chars, got {len(ENTRY)}"
    assert entry_error() is None, f"ENTRY fails validation: {entry_error()}"
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        main()
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
            assert f.read() == ENTRY, "round-trip mismatch"
    print("self-test OK: 8 chars, one word, gate passes, round-trip matches")


def main():
    reason = entry_error()
    if reason:
        raise SystemExit(f"invalid entry: {reason}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    import sys

    if "--self-test" in sys.argv:
        self_test()
    else:
        main()
