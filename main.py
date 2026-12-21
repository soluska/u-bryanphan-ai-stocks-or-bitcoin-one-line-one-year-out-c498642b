#!/usr/bin/env python3
"""Write the one-line make.fun bounty entry to /output/entry.txt.

Bounty: AI Stocks or Bitcoin: One Line, One Year Out
Rules: one sharp line, max 180 characters, in English, naming both
AI stocks and Bitcoin, clearly calling which outperforms over the
next 12 months and saying why.
"""

import os
from pathlib import Path

LINE = (
    "AI stocks will outperform Bitcoin over the next year: "
    "earnings compound into cash flow, while fixed supply "
    "only waits for a richer bidder."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 180, f"entry must be 1-180 characters, got {len(LINE)}"
    assert "AI stocks" in LINE and "Bitcoin" in LINE, "entry must name both assets"

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
