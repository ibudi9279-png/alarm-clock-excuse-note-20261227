"""Alarm clock excuse note entry.

Candidate selection: drafted ten one-liners (see build-log.md) and kept the
one where the clock alone witnessed the owner's rehearsed lie, acted on it,
and owns the blame in a short closing clause. Stock snooze puns and pure
complaints were cut for lacking a consequence that already happened.
"""

import os
import sys

ENTRY = (
    "He rehearsed 'traffic was awful' in the mirror at 5:58, before I "
    "even rang\u2014so I let him sleep in and need it. Sorry, boss."
)


def main() -> int:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space,
    # single line.
    if not ENTRY.strip() or "\n" in ENTRY or not 1 <= len(ENTRY) <= 200:
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
