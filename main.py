"""One emoji for the market today: the crypto flash crash of Dec 5, 2026.

Bitcoin flash-crashed to about $41,541 and is hovering near $42,450, ETH
near $1,300. One word for a day like that in crypto: bloodbath.

Writes exactly one emoji -- BLOOD DROP (U+1FA78) -- and nothing else to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, no network.
"""

import os
import sys
import unicodedata

EMOJI = "\U0001FA78"  # BLOOD DROP


def is_single_emoji(text: str) -> bool:
    """True only if text is exactly one emoji character, nothing else."""
    return (
        len(text) == 1
        and unicodedata.category(text) == "So"
        and text.encode("utf-8") == EMOJI.encode("utf-8")
    )


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Self-check gate: verify what was written is exactly one emoji.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if not is_single_emoji(written):
        print(f"error: entry.txt is not exactly one emoji: {written!r}",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
