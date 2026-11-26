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

CRITERION SCORECARD — each candidate judged against the brief's
criteria in order (1 = on-topic, 2 = funny at once, 3 = vacuum's own
voice, 4 = humour from a vacuum's world, 5 = lands in one line):

  A: (1) pass — a missed crumb, three excuses at once. (2) weak —
     the laugh is spread across a list, no single turn. (3) pass —
     first-person machine voice. (4) pass — dustbin, battery, cat.
     (5) weak — three excuses ask the reader to assemble the joke.
     First failing criterion: 2. OUT.

  B: (1) pass — the missed spot, reframed as a retreat. (2) pass —
     "union" is a genuine turn. (3) weak — "strategic retreat" is
     management-speak, not a machine owning up. (4) pass — pet hair.
     (5) pass — one sentence, no setup. First failing criterion: 3.
     OUT.

  C: (1) pass — the spot is the subject. (2) pass — the "both
     lying" twist lands. (3) pass — first-person, confessional.
     (4) FAIL — nothing vacuum-specific: swap "spot" for any chore
     and the joke is unchanged (no suction, dust, crumb, dock).
     (5) pass. First failing criterion: 4. OUT.

  D: (1) pass — dust under the rug, the missed spot. (2) weak —
     "will to live" is a familiar gag, more observation than turn.
     (3) pass — self-pitying machine voice. (4) pass — rug, battery.
     (5) pass — one line, no setup. First failing criterion: 2. OUT.

  E: (1) pass — the crumb is the missed spot itself. (2) pass — the
     reclassification is a single turn at the end. (3) pass — "I ran
     over", a machine reporting its own failure. (4) pass — running
     over a crumb is literally what a robot vacuum does. (5) pass —
     three short beats, no setup beyond the line. No failing
     criterion. WINNER — and its margin is on criterion 2: the other
     passable lines (B, C) turn on a word or a twist, while E turns
     on the whole situation changing (dirt becomes a roommate).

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


def validate_line(line: str) -> str | None:
    """Check one candidate line against the gate; None means valid.

    The gate (competition.yaml): UTF-8 text, 1-120 characters, not
    only whitespace, a single line. Returning the failure reason as a
    string keeps main() small and lets a future caller reuse the same
    checks for other candidate lines without duplicating them.
    """
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return "line is not encodable as UTF-8"
    if not 1 <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} chars, must be 1-{MAX_CHARS}"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if not line.strip():
        return "line must not be only whitespace"
    return None


def main() -> int:
    # Revision note (2026-11-26): the original inline checks in main()
    # were factored out into validate_line() so the gate rules live in
    # exactly one place; the line itself was not touched.
    problem = validate_line(LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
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
