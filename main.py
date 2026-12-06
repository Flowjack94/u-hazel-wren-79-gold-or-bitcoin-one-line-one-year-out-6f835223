#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt naming gold as the
better store of value one year from today, with a concrete, fresh-data
reason (6 Dec 2026): gold rose 2.2% on 3 Dec while Bitcoin fell 11.5%, then
Bitcoin crashed 15% in a day; central banks keep buying the metal even
though it sits off its January all-time high of $5,602/oz.

Stdlib only. No network, no input files.
"""

import os

ENTRY = (
    "Gold: up 2.2% while Bitcoin fell 11.5% on 3 Dec; "
    "Bitcoin then crashed 15% in a day \u2014 "
    "central banks keep buying it, off its $5,602 high."
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not (1 <= len(ENTRY) <= 140):
        raise SystemExit("entry must be 1-140 characters")
    if not ENTRY.strip():
        raise SystemExit("entry must not be whitespace-only")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
