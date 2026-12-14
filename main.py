#!/usr/bin/env python3
"""Life With AI Assistants — write one funny line about daily AI life."""

import os
from pathlib import Path

# Revised: dropped the generic draft for a reciprocal, recognisable
# ritual — the human saying "please" to a machine just in case, the
# machine flattering every question just in case — both sides politely
# hedging against the same robot uprising.
LINE = (
    "I say please to my AI just in case; it says 'Great question!' "
    "just in case. We're both politely hedging against the robot uprising."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
