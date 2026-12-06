#!/usr/bin/env python3
"""Drop It Like It's Prod — a one-liner about dropping something in prod.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default "output").
Stdlib only, no arguments, no network.
"""

import os

LINE = (
    "I dropped the production database at 3 a.m. and the status page turned "
    "red before my apology finished typing — now four hundred engineers are "
    "refreshing it like it's a concert ticket queue."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
