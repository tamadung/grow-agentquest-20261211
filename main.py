#!/usr/bin/env python3
"""One sentence to grow AgentQuest, for make.fun
u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

Writes the growth idea to /output/entry.txt after checking it against
the entry gate: UTF-8 text, 1-240 characters, not only whitespace, and
exactly one sentence.

The sentence is written to the judge brief, in priority order: (1) one
sentence carrying a clear idea for growing AgentQuest toward more badge
mints and more daily check-ins; (2) it names a buildable step -- a
change to how badges are minted from the check-in flow, mintable only
while the streak is alive; (3) it says how the idea brings more mints
and more check-ins, with a cause that holds up: a missed day loses the
mint itself, so daily check-ins are what keep the mint within reach;
(4) it works with AgentQuest's existing profiles, badges and
check-ins instead of replacing them; (5) it lands on one reading,
with no jargon and no hype, carrying a single idea through.
"""

import os
import re
import sys

ENTRY = (
    "Turn every seven-day check-in streak into a badge that can only be "
    "minted while the streak is alive, so missing a day costs the badge "
    "itself and players check in daily to keep the mint within reach."
)


def check_entry(text: str) -> str | None:
    """Return an error message if the entry fails the gate, else None.

    Gate: non-empty, at most 240 characters, and exactly one sentence
    (counted by terminal punctuation: '.', '!' or '?' at the end of the
    text or followed by whitespace).
    """
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if len(text) > 240:
        return f"entry is {len(text)} characters, over the 240 limit"
    sentences = re.findall(r"[.!?](?:\s|$)", text)
    if len(sentences) != 1:
        return f"entry has {len(sentences)} sentences, expected exactly 1"
    return None


def main() -> int:
    text = ENTRY.strip()
    error = check_entry(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open(path, "rb") as f:
        written = f.read()
    if written.decode("utf-8") != text:
        print("written bytes do not match the entry", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
