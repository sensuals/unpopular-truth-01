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

# Revised line. The first draft said apologies ask for relief, not
# change; this version sharpens it to the two people in the room:
# the speaker wants their own discomfort to end, and repairing the
# other person comes second. Everyone who has said sorry knows it.
LINE = "Most people say sorry to end their own discomfort, not to repair yours."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
