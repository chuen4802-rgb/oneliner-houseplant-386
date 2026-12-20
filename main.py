"""Write the given-up houseplant's line for the make.fun bounty.

The plant is not asking for water any more; it has written its
will, left the pot to the cactus, and left two deathbed messages
for the fern and the cactus. The last clause puts the blame where
it belongs: the cactus was right about the owner all along.
Resignation, not thirst, is what makes the voice funny.
"""

import os
from pathlib import Path

LINE = (
    "I've written my will: the pot goes to the cactus. "
    "Tell the fern I tried — and tell him he was right about you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert "\n" not in LINE, "entry must stay on one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
