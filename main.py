"""Entry for make.fun bounty: One Line: The Worst Advice You Ever Actually Followed.

Writes one line (at most 140 characters) confessing the worst advice ever
actually followed, to entry.txt in the output directory.
"""

import os
from pathlib import Path

BAD_ADVICE = "'Just wing the presentation,' they said; I did, "
CHART_FALLOUT = "and now the Q3 chart has a fan club "
LABEL_PAYOFF = "and no labels."

PARTS = (BAD_ADVICE, CHART_FALLOUT, LABEL_PAYOFF)


def build_entry_text() -> str:
    """Assemble the worst-advice confession from its three named beats."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
