"""Entry for make.fun bounty: One Line: The Worst Advice You Ever Actually Followed.

Writes one line (at most 140 characters) confessing the worst advice ever
actually followed, to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY_TEXT = "'Just wing the presentation,' they said; I did, and now the Q3 chart has a fan club and no labels."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
