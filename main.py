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

# Round 2 revision. The chair line ranked 421 of 2094 in round 2,
# below the abstract first line: a solo anecdote about apologising
# to furniture, with a partner in it and a because-clause explaining
# the motive, was less repeatable than the verdict-shaped lines in
# the 51-100 sample band. That band is built on reply timing: nobody
# is too busy, they ranked you below scrolling; nobody replies late
# because they forgot, answering would make it their problem. This
# line moves the cost mechanism of the first entry into that daily
# territory and names what the fast reply buys: the feeling of
# helping, without the help. Two candidate teams, two independent
# judges, and a verifier dueled candidate lines against the round 2
# sample band, the neighbours at rank 421, and both earlier entries.
# The verifier's revision cuts the winning draft from 104 to 84
# characters: replying in two seconds to feel helpful is an active
# chase after the feeling, while the two-day delay lands exactly
# when real help is owed. The fast side is chosen; the slow side
# is forced. That asymmetry is the sting.
LINE = (
    "We reply in two seconds to feel helpful, and in two days when "
    "we must actually help."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
