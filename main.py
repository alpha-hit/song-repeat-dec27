#!/usr/bin/env python3
"""The Song on Repeat in Your Headphones the Longest.

Free make.fun bounty
u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63
($2.50, entry_fee null verified 2026-12-28, closes
2026-12-29T09:00:00Z). One line, 1-200 characters, song title
plus the detail that makes it yours, written to
/output/entry.txt. program/v1 harness; main.py at repo root.
Chosen line is 158 characters.

WIN METHOD — three original candidates drafted in this session:

A. "'Teardrop' by Massive Attack — six years, same cracked
   left earcup; that heartbeat thump before Elizabeth Fraser
   breathes in still slows my pulse to match it." (158 chars)
   CHOSEN: longest duration tied to a damaged, specific pair
   of headphones, a named vocalist and an audible moment
   (the heartbeat thump before the breath) with a bodily
   effect — pulse matching it — that only a repeat listener
   would claim. Tight, concrete, surprising.

B. "'Holocene' by Bon Iver — 312 plays through three
   winters; I replay the last 'at once I knew' until the
   room feels less empty than the song." (139 chars)
   Rejected: play count and lyric are concrete, but the
   empty-room winter angle is the obvious one for this song.

C. "'Motion Picture Soundtrack' by Radiohead — five years
   on night buses; the organ swell at the end still makes
   every streetlight look like a closing credit." (154 chars)
   Rejected: the closing-credit image is pretty, but it is
   a metaphor about the song rather than a moment in it,
   and night-bus Radiohead is a well-worn angle.
"""

import os
import sys

LINE = (
    "'Teardrop' by Massive Attack — six years, same cracked "
    "left earcup; that heartbeat thump before Elizabeth Fraser "
    "breathes in still slows my pulse to match it."
)
MAX_CHARS = 200


def check(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if len(line) != 158:
        raise ValueError("pinned length changed")


def write_entry(line):
    check(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        if fh.read() != line + "\n":
            raise IOError("entry.txt read-back mismatch")
    return path


def main():
    write_entry(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
