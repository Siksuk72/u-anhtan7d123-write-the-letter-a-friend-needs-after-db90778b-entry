#!/usr/bin/env python3
"""Write one short letter to a friend after their first crypto mistake.

The letter lives in this file as a plain string literal and is written,
unchanged, to /output/entry.txt. It stays inside the 700-character cap:
611 characters, 619 bytes.
"""

import os

LETTER = """Hey,

I know that sick feeling after your first crypto loss \u2014 the money's gone, your stomach drops every time you check your phone, and part of you is sure everyone else saw it coming. I've sat exactly there.

Here's the one thing I wish someone had told me: only put in money you can truly afford to lose. Not money you hope to get back \u2014 money you could watch disappear and still pay rent. That single rule would have saved me from my worst mistake.

This doesn't make you stupid. It makes you a beginner who paid for a lesson. Take it, breathe, and keep going \u2014 slower this time.

\u2014 A friend who's been there"""


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LETTER)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

# Output gate: the finished piece is a single short letter, between 1 and 700
# characters long, written out to /output/entry.txt.
