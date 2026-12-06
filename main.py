"""One Line, One Excuse - make.fun entry.

Writes a single funny sentence (at most 200 characters) giving an excuse
for why a game studio delayed its biggest game yet again, to
/output/entry.txt. Deterministic, no network, no input.
"""

import os

ENTRY = "We delayed the game because our hero keeps abandoning the main quest to run a bakery, and honestly his sourdough outsells the game."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
