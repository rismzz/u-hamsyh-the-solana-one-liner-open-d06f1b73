#!/usr/bin/env python3
"""The Solana One-Liner Open — one line of copy pitching Solana.
Writes the line verbatim to entry.txt.

The pitch names something real the network does well: moving money
to anyone, anywhere, in seconds, for less than a penny. No coin, no
price, no promised return — just the network's everyday job, said in
plain words a non-crypto reader gets at once. Short, concrete, and
easy to repeat to a friend. It beats a generic slogan because it
could not sell any other network: only Solana pairs "seconds" with
"less than a penny" as its everyday, ordinary cost of sending money.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

LINE = "Solana lets you send money to anyone, anywhere, in seconds \u2014 for less than a penny."


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
