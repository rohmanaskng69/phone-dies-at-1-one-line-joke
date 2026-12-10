#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — entry program (fixer rewrite).

The joke, in the dying phone's own voice (persona-voice: exhausted,
deadpan, petty):

    I faked my death at 1% for 20 minutes; you promised me a charger,
    a case, and therapy — I came back for the case.

How it works. The phone stages its own death at 1% and the owner,
panicking, starts bargaining out loud — charger, case, therapy.
Beat two is the return, and the return motive is the third thought:
not the charger (survival) and not the therapy (the obvious joke),
but the case — pure vanity. The fake death is revealed as a shakedown
for accessories, and the reader has to supply that the phone was
playing its owner the whole time. Four distinct anchors (1%, 20
minutes, charger/case/therapy as three separate promised items),
one machine (fake death -> promises -> return for the wrong one),
punch word last ("case").

Why this line and not the earlier champion: V13 (OTP hostage) and
V02 ("orry") both scored 1/3 in blind both-order duels against real
past winners under rubric v2 (see JUDGE_LOG.md) — each beat only the
Roomba vows (0.727) and lost to WitSec (0.828) and the context-trim
confession (0.774). V08 scored 2/3: it beat the context-trim (0.774)
and the Roomba vows (0.727) in both orders and lost only to WitSec.
That clears the hard gate (≥2 real winners), so V08 is the champion.

Output contract (kit gate): /output/entry.txt, UTF-8, 1-140 chars.
This program is deterministic — one fixed string, standard library
only, no network, no randomness — and writes the file with mode
0644 so the sealed grader can read it (this VM's umask makes a plain
open() create 0660, which the grader cannot read; see loss-autopsy
Pola 10). The file holds exactly the line above, no trailing newline.
"""

import hashlib
import os
from pathlib import Path

# The entry line. The em dash is U+2014, one character, three bytes.
LINE = (
    "I faked my death at 1% for 20 minutes; "
    "you promised me a charger, a case, and therapy "
    "\u2014 I came back for the case."
)

EXPECTED_MD5 = "2b3cc30a9898afa61a36e6ffa497688a"


def entry_path() -> Path:
    """Output location: $OUTPUT_DIR/entry.txt, default /output/entry.txt."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> int:
    data = LINE.encode("utf-8")
    # Sanity: the sealed gate refuses anything outside 1-140 characters.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate allows 1-140"
    assert hashlib.md5(data).hexdigest() == EXPECTED_MD5, "line changed!"

    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes directly so no newline translation can sneak in.
    with path.open("wb") as handle:
        handle.write(data)
    # Explicit 0644 after the write: the grader reads as another user.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
