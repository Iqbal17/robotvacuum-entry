#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse — make.fun entry.

Writes one line (<=120 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt): the excuse a robot vacuum gives
for missing a spot. Stdlib only, no network.

DECISION RECORD — judge's criteria, most important first:
  1. On-topic: an excuse a robot vacuum gives for missing a spot.
  2. Funny at once: a real joke, not a cute observation.
  3. Vacuum's own voice: a machine owning up to a failure.
  4. Humour from a vacuum's world: suction, dust, pet hair, rugs, dock.
  5. Lands in one line, needing no setup from the reader.

PASS 1 — draft candidates (all my own, written for this entry):

  A. "My dustbin was full, my battery was at 2%, and the cat was
     watching. I chose survival over that crumb." (102 chars)
     Verdict: REJECTED. Strong vacuum world (dustbin, battery, cat)
     and a real first-person voice, but the joke is a list that
     deflates: "I chose survival" is a shrug, not a punchline, and
     it needs the reader to assemble three excuses at once.

  B. "I didn't miss the spot. I performed a strategic retreat after
     the pet hair formed a union." (90 chars)
     Verdict: REJECTED. The "union" gag is the funniest single word
     here and it is firmly vacuum-world (pet hair), but "strategic
     retreat" is corporate-speak, not a machine owning up — the
     vacuum sounds like a manager dodging blame rather than a
     machine making peace with failure.

  C. "That spot and I have an agreement: I pretend to clean it, it
     pretends to be clean. We're both lying." (100 chars)
     Verdict: REJECTED. Clean structure and a decent twist, but the
     humour is generic — swap "spot" for any chore and the joke
     survives unchanged, so it fails criterion 4 (nothing
     vacuum-specific: no suction, dust, crumb, dock).

  D. "The dust was under the rug, and frankly, so was my will to
     live. Battery at 4%, dignity at 0%." (94 chars)
     Verdict: REJECTED. Good vacuum vocabulary (rug, battery) and a
     self-pitying machine voice, but it reads as a cute observation
     about being tired rather than a joke with a turn — criterion 2
     is weak, and "will to live" is a well-worn gag.

  E. "I ran over that crumb three times. It survived. It's not dirt
     anymore — it's a roommate." (88 chars)
     Verdict: WINNER. On-topic (the missed crumb is the excuse's
     subject), first-person machine voice throughout, and the joke
     lands at once with no setup: three failed passes, then the
     reclassification of the dirt as a roommate. The humour is
     vacuum-native — running over a crumb is literally what a robot
     vacuum does — and the punchline is a status change, not a
     shrug. It also beats the others on criterion 5: every word is
     load-bearing and the line needs no context beyond itself.

PASS 2 — revision of the winner (tightness / freshness):
  Draft E originally read: "I ran over that crumb three times and it
  survived, so legally it's a roommate now, not dirt." That version
  buried the punchline in a subordinate clause ("so legally...") and
  spent a word ("legally") that added legalese instead of laughs.
  Revision: split into three short beats — attempt, failure, verdict
  — and let the em dash deliver the reclassification ("It's not dirt
  anymore — it's a roommate."). Shorter, punchier, and the joke now
  arrives as a single turn at the end instead of trailing off.
  "Anymore" was kept over "now" because it sells the status change
  (dirt -> roommate) that the whole joke turns on.

Final line (88 chars, single line, UTF-8):
  I ran over that crumb three times. It survived. It's not dirt
  anymore — it's a roommate.
"""

import os
import sys

LINE = (
    "I ran over that crumb three times. "
    "It survived. "
    "It's not dirt anymore \u2014 it's a roommate."
)

MAX_CHARS = 120


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline: the gate counts
    # every character, and a newline would be a wasted byte.
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
