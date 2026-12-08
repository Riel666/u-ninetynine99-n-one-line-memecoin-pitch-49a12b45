#!/usr/bin/env python3
"""Write the entry to /output/entry.txt.

The entry is "GASLIGHT": a made-up memecoin name with a one-sentence pitch for it, where the name and the pitch need each other. 107 characters, inside the
competition gate of 1-160 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """GASLIGHT ($GAS): the memecoin that tells you the chart never dumped — it just needed space, and so did you."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
