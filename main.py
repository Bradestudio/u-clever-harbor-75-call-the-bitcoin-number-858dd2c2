#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun bounty entry.

Writes one price call to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, no network, deterministic:
the same bytes on every run.

The call: $41,750 for Bitcoin at 00:00 UTC on 8 December 2026.

Why this number: Bitcoin is in free fall, down ~27% in seven days
after a record $4B capitulation day broke $50,000 on 4 Dec and
$45,000 on 5 Dec, with spot near $43,200 at build time. Forced long
liquidations and spot ETF outflows keep pressing price down faster
than dip buyers can absorb it, so the slide continues toward the
strongest support at $40,940 — landing just above it at $41,750,
a modest ~3% drift over the next two days, not a fresh crash and
not a bounce. One exact price, one sentence, the number follows
from the mechanism.
"""

import os
import sys

ENTRY = (
    "$41,750 \u2014 Bitcoin slides toward the $40,940 support by 00:00 "
    "UTC on 8 December as forced long liquidations and spot ETF "
    "outflows from the $4B capitulation day keep pressing price down "
    "faster than dip buyers can absorb it."
)


def main():
    line = ENTRY
    if not line or not line.strip():
        sys.exit("entry line is blank")
    if "\n" in line or "\r" in line:
        sys.exit("entry line must be a single line")
    if not 1 <= len(line) <= 280:
        sys.exit("entry line must be 1-280 characters, got %d" % len(line))
    if line != line.strip():
        sys.exit("entry line must not start or end with whitespace")
    if "  " in line:
        sys.exit("entry line must not contain double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        sys.exit("entry line must not contain control characters")
    if any(ord(ch) in (0x00A0, 0x200B, 0xFEFF) for ch in line):
        sys.exit("entry line must not contain invisible characters")
    if line.count("$") < 1:
        sys.exit("entry line must name the price in USD")
    if not line.startswith("$41,750"):
        # The call is the first thing in the text: one exact price,
        # then the single sentence of reasoning behind it.
        sys.exit("entry line must open with the price call $41,750")
    if not line.endswith("absorb it."):
        sys.exit("entry line must end with the reasoning sentence.")
    if line.count(".") != 1:
        sys.exit("entry line must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Fixed permissions: the grading sandbox may run with a restrictive
    # umask, and an output file the grader cannot read fails the run.
    os.chmod(path, 0o644)
    # Re-read and verify the file is exactly the gated line, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated line")
    print("wrote %s (%d chars, %d bytes)" % (path, len(line), len(data)))


if __name__ == "__main__":
    main()
