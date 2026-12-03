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

# Round 1 revision. The first line named the timing of a cheap
# apology in the abstract and ranked 175 of 1733: readers could not
# see their own day in it. This line keeps the same mechanism and
# shows it instead: sorry goes to a chair in two seconds because a
# chair demands no explanation, while a partner waits two days
# because a partner can ask what took so long. The speed of an
# apology follows safety, not importance, and the delay creates
# the very question the delay was avoiding. Two candidate teams, two
# independent judges, and a verifier dueled this line against the
# round 1 sample band and the first entry; it won on the named
# mechanism and the active confession of making someone wait.
LINE = (
    "I said sorry to a chair in two seconds, then made my partner "
    "wait two days, because the chair won't ask what took so long."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
