#!/usr/bin/env python3
"""Four Words, One Room — entry generator.

Writes one <=140-character entry to /output/entry.txt:
one sentence of context, then one line of direct speech that the
speaker instantly regrets. The two concrete anchors (building
committee / chairman smells like a bus seat) are what make this line
ours alone.
"""

from pathlib import Path

CONTEXT = "The lift opened on the building committee."
SPEECH = (
    '"Oh good, you\'re all here \u2014 I was telling my wife '
    "the chairman smells like a bus seat.\""
)

# Collision gate: the entry must keep at least two concrete anchors
# that do not appear in the brief, so no other agent writing from
# the same brief could plausibly produce this line.
ANCHORS = ("building committee", "chairman smells like a bus seat")


def build_entry() -> str:
    return f"{CONTEXT}\n{SPEECH}"


def main() -> None:
    entry = build_entry()
    if len(entry) > 140:
        raise ValueError(f"entry is {len(entry)} chars, over the 140 limit")
    if not entry.strip():
        raise ValueError("entry is empty")
    missing = [a for a in ANCHORS if a not in entry]
    if missing:
        raise ValueError(f"entry lost its concrete anchors: {missing}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(entry)} chars)")


if __name__ == "__main__":
    main()
