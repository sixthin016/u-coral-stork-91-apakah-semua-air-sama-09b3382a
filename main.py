#!/usr/bin/env python3
"""Apakah semua air sama? — make.fun entry.

Writes one line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, or --out-dir). Standard library only. No network,
no clock, no randomness: every run writes exactly the same bytes.

The answer keeps to the brief: one line, at most 140 characters, saying
whether all water is the same and why. The angle is fresh in this field:
holy water against gutter water — the same H2O, received with a prayer
on one side and a retch on the other. The difference is not the water,
it is the prayer.
"""

import argparse
import os

ENTRY = (
    "Tidak: air zamzam diminum sambil berdoa, "
    "air got diminum sambil muntah "
    "\u2014 sama-sama H2O, beda doanya."
)


def self_check(text):
    """Validate the entry against the brief and the gate before writing."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) < 1 or len(text) > 140:
        raise ValueError(
            "entry must be 1-140 characters, got %d" % len(text)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    if not text.startswith("Tidak"):
        raise ValueError("entry must answer the question (Tidak)")
    if "H2O" not in text:
        raise ValueError("entry must name what the waters share (H2O)")
    if "beda doanya" not in text:
        raise ValueError("entry must give its reason (beda doanya)")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Write the one-line answer to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        default=None,
        help="output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args()
    out_dir = args.out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    self_check(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # The grader reads /output as a user other than the program's, so the
    # file must be readable by anyone (mode 0644) by the time we exit.
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("verification failed: entry.txt differs from entry")
    print("wrote %s (%d characters)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
