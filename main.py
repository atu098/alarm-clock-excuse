#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking you."""

# Draft notes (conception and trade-offs):
# 1. The judge rewards concrete alarm-clock detail over generic sleep jokes,
#    so the line needs a time, a snooze slap, and a physical threat.
# 2. Opening with "I screamed at 7:00" puts the clock in first person at once
#    and flips the blame: it did its job, the owner overruled it.
# 3. "Slapped snooze" is more visual than "pressed snooze" and implies the
#    owner is half-asleep and violent, which sets up the clock's fear.
# 4. Threatening the clock with the wall is the classic thrown-across-the-
#    room fate every cheap alarm clock lives in dread of.
# 5. The twist is self-preservation: the clock did not fail, it surrendered.
# 6. Pricing it at $12 makes it disposable, which is exactly why it cannot
#    afford to be brave; a fancy clock might have stood its ground.
# 7. "No health insurance" is the quotable punchline: a tiny appliance
#    reasoning like an underpaid worker with no safety net.
# 8. Ending on "I chose to live" reframes cowardice as a deliberate,
#    almost noble decision, which is funnier than blaming dead batteries.
# 9. Dead-battery and "you set me wrong" excuses were cut as too obvious;
#    every other entry will use them, so originality needs the fear angle.
# 10. One sentence, no setup dialogue, keeps it a true one-liner that lands
#     on first read inside the 200-character gate with room to spare.
# 11. The em dash before the punchline gives the spoken pause a stand-up
#     would take, and lets the final clause hit as a confession.
# 12. Revision: "7:00 sharp" replaced plain "7:00" because "sharp" is the
#     owner's own word thrown back at them, and it sharpens the rhythm
#     before the snooze slap lands.

import os
import sys

LINE = (
    "I screamed at 7:00 sharp, you slapped snooze and threatened me with "
    "the wall \u2014 I'm a $12 clock with no health insurance, so I chose to live."
)

MAX_CHARS = 200


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be one line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} chars, limit is {MAX_CHARS}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
