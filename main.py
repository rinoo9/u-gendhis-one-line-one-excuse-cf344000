"""One Line, One Excuse — entry program.

Writes a single original excuse sentence to /output/entry.txt.
The game studio delayed the game because the hero will not stop
baking sourdough, and the sourdough is outselling the game.
"""

import os

ENTRY = (
    "We delayed the game because our hero keeps abandoning the "
    "main quest to run a bakery, and honestly his sourdough "
    "outsells the game."
)

MAX_ENTRY_CHARS = 200


def main():
    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_ENTRY_CHARS:
        raise ValueError(
            "entry must be 1-%d chars, got %d" % (MAX_ENTRY_CHARS, len(line))
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read().rstrip("\n")
    if written != line:
        raise ValueError("read-back mismatch: file does not match entry")
    print("wrote %d chars to %s" % (len(line), path))


if __name__ == "__main__":
    main()
