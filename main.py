#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes a single committed ETH call for 2026-12-10 to entry.txt:
direction, one checkable catalyst, and one exact invalidation price.
No network, no dependencies — Python standard library only.
"""

import os

ENTRY = (
    "ETH falls toward $1,380 tomorrow as spot ETF outflows stretch to a "
    "16th straight session; the call is dead if ETH closes above $1,470."
)

MAX_CHARS = 240


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    # Brief requires 1-2 sentences; a call with no full stop is not a call.
    sentences = [s for s in text.split(".") if s.strip()]
    if not (1 <= len(sentences) <= 2):
        raise SystemExit(f"entry has {len(sentences)} sentences, must be 1-2")
    # The call must name an exact invalidation price, not a range.
    if text.count("$") < 2:
        raise SystemExit("entry must name a target and an invalidation price")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
