"""One-Line Language Roast: writes exactly one roast line to /output/entry.txt.

The gate allows 1-160 characters. The line below is a paradox twist on C's
design philosophy: C is famous for trusting the programmer completely -- no
bounds checks, no safety nets, manual memory management. The punchline turns
that trust back on itself: the very thing C programmers brag about is exactly
why nobody trusts the code it produces. The language is named twice, the joke
is one sentence, and the punch lands in the last few words.
"""

import os

ROAST = (
    "C is the only language that trusts you completely, "
    "and that's exactly why nobody trusts anything written in C."
)

chars = len(ROAST)
if chars < 1 or chars > 160:
    raise SystemExit(f"roast must be 1-160 characters, got {chars}")
if ROAST.strip() != ROAST:
    raise SystemExit("roast must not have leading or trailing whitespace")
if "\n" in ROAST:
    raise SystemExit("roast must be a single line")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ROAST)

print(f"wrote /output/entry.txt ({chars} characters)")
