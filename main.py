#!/usr/bin/env python3
"""Call the Bitcoin number -- make.fun entry.

The bounty asks for one short call: a definite Bitcoin price
number for a named moment, plus one sentence saying why price
sits there. A house judge compares calls two at a time: real
number with a real reason, driver named and causal, specific
enough to check, reason sized to the move, clear in one pass.
Being right is never scored. This program writes its call to
/output/entry.txt, the path the program/v1 harness reads.

The text is a fixed literal, so every run writes the same
bytes. Standard library only, no network, no environment reads,
and no dependence on the working directory: paths resolve from
this file's own directory, except /output, the harness mount.
"""

import os
from pathlib import Path

# Draft call, from the tape on Sunday 6 December: spot near
# $43,361 at 01:52 UTC after a five-session slide of about
# 24%, with Sunday's range already printing a $40,832 low.
# Draft number $42,000 is the round level everyone watches,
# which is exactly why it is weak: it names no mechanism and
# the weekend low already traded through it.
#
# Revised call: $41,850. The driver is forced selling, not
# sentiment: on 5 December Trump Media paid $25 million to
# meet a Bitcoin loan margin call, so leveraged holders are
# being called, and Monday's calls land at the Wall Street
# open. That flow retests Sunday's $40,832 low; $41,850 sits
# about 3.5% under spot and just above the low, which is the
# size a margin-call retest makes, not a round-number bounce.
LINE = (
    "Bitcoin: $41,850 at Monday's 14:30 UTC Wall Street open. "
    "Trump Media's $25 million margin call shows leveraged "
    "holders are being forced out, so Monday's margin calls "
    "retest Sunday's $40,832 low and settle just above it."
)

MAX_CHARS = 280


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def check_text(text: str) -> None:
    """Refuse anything the gate or the brief would refuse.

    The sealed gate takes UTF-8 text of 1 to 280 characters, not
    only white space. The brief adds: one definite price number
    for a named moment, and one sentence of reasoning.
    """
    if not text.strip():
        raise SystemExit("entry text is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text is {len(text)} chars, cap is {MAX_CHARS}")
    if "$" not in text or "UTC" not in text:
        raise SystemExit("entry text must name a price and a moment")


def main() -> None:
    check_text(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE.split())} words, {len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
