#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing price
for tomorrow (Dec 11, 2026) plus the single catalyst behind it.
Stdlib only, deterministic, no network, no clock reads. The line below is
the sparring winner: the $51,570 target is the named on-chain realized-price
wall, and the catalyst is the dated $632M two-day spot ETF flows figure.
"""

import os

ENTRY = (
    "Bitcoin closes tomorrow at $51,570, reclaiming its realized-price wall "
    "on $632 million of spot ETF inflows in two days."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry length {len(text)} outside 1-160")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
