"""Write the battery's flatpack verdict as a deterministic UTF-8 artifact.

Twelve tutorials establish the draining habit; trapping the charging cable
behind a wall-fastened wardrobe gives the battery a concrete final consequence.
The 150-character sentence plus one LF is 151 bytes in UTF-8.
"""

import os
from pathlib import Path


ENTRY = (
    "I'm at 3% after twelve flatpack assembly tutorials, and you've permanently "
    "trapped my charging cable behind the wardrobe you just screwed to the wall."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
