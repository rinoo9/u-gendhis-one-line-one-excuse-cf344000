#!/usr/bin/env python3
"""One-line entry for the make.fun bounty "One Line, One Excuse".

The excuse: the game is delayed because the NPCs went on strike.
The joke lands on the contract angle — being murdered by the hero
every Tuesday was never in their job description, so the whole
world is on hold until management negotiates with the background
characters. One line, no setup beyond the delay itself.
"""
import os

ENTRY = "We delayed the game because the NPCs went on strike \u2014 turns out being murdered by the hero every Tuesday isn't in their contract."

if not 1 <= len(ENTRY) <= 200:
    raise ValueError("entry must be 1-200 chars, got %d" % len(ENTRY))
# Verified by running main.py: entry.txt holds exactly this line, 129 chars.

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
