#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single sentence to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). The sentence is a brutally
honest, slightly unpopular truth about everyday life: the kind of
thing people half-know, rarely say out loud, and quietly agree with
the moment they read it.

Pure Python standard library. No network, no files read, no input:
the same bytes are written on every run.
"""

import os

# Final line, chosen after a pairwise tournament against 46
# candidates from 17 premise families and the strongest rival lines
# visible live. The first draft named the motive (ending your own
# discomfort); the winning revision names the timing instead: the
# apology waits until it is safe, until saying it costs nothing.
# That mechanism is the part people half-know and rarely admit, and
# the last word carries the turn.
LINE = "Most apologies arrive only after they stop costing anything."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
