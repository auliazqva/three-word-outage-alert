#!/usr/bin/env python3
"""Three-word production outage alert: candidate workshop and entry writer.

Format gate (from RULES.txt): the judge first checks exactly three words
before the parenthesis, then rewards the sharpest laugh, a brief
parenthetical reason specific to production trouble, fresh wordplay, and
shareability. The sealed gate only requires UTF-8 text of 1-140 chars in
/output/entry.txt, but the judge brief makes the three-word form decisive,
so every candidate below is built as: Word Word Word (brief reason).

Workshop: 16 candidates scored 1-5 on punch / originality / format-fit.
Stock outage memes (DNS, Friday deploy, Tuesday, "again, obviously") are
penalised on originality even when they land, because the brief explicitly
rewards a fresh angle over a recycled meme.

  #  candidate                                              P  O  F  note
  1  Prod Ghosted Us (read receipts: all 500s)              5  5  5  ghosting + read receipts + 500s: fresh, specific, pasteable
  2  Pager Achieved Sentience (it whispers my name now)     5  3  5  vivid, but sentient-machine is a well-worn trope
  3  Latency Ate Lunch (p99 went back for seconds)          4  4  5  seconds = time/serving pun; risks "mild pun"
  4  Cache Is Gaslighting (yesterday's prices, confidently) 4  4  5  modern slang, specific stale-cache pain
  5  Database Split Brain (both halves claim leadership)    4  4  5  real distributed-systems failure, clear image
  6  Rollback Needs Rollback (deploy was that confident)    4  4  5  recursion gag, deploy-specific
  7  Kubernetes Ate Prod (the pods formed a union)          4  4  4  union angle fresh; alert slightly surreal
  8  Status Page Lying (all systems operational, allegedly) 4  3  5  funny but status-page jokes are stock
  9  Deploy Button Haunted (it pressed itself again)        4  3  5  visual; haunted-object trope is familiar
 10  Queue Became Ocean (workers brought tiny snorkels)     4  4  4  cute image, weaker as a real alert
 11  Certificate Expired Silently (the calendar said nothing) 3 4  5  true pain, punch arrives late
 12  Error Budget Spent (we bought the confetti)            3  4  4  SRE-specific; confetti link is loose
 13  Database Locked Itself (keys are inside, obviously)    3  3  5  clear visual, "obviously" is borrowed from example
 14  Staging Lied Again (prod told the truth, loudly)       3  3  5  staging-vs-prod is a classic, lightly rephrased
 15  Friday Deploy Live (the weekend has been cancelled)    3  1  5  PENALISED: stock Friday-deploy meme
 16  DNS Did It (again, obviously)                          2  1  5  PENALISED: the most recycled outage meme there is

Winner: #1. It reads instantly as a real outage ("prod ghosted us" = prod
stopped responding), the parenthetical is brief and production-specific
(500 errors), and the read-receipts twist makes it funnier instead of
explaining it. It is also the most shareable: short enough to paste into
a team chat mid-incident, which the brief rewards.
"""

import os

LINE = "Prod Ghosted Us (read receipts: all 500s)"


def validate(line: str) -> None:
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line, "single line only"
    assert 1 <= len(line) <= 140, f"length {len(line)} outside 1..140"
    assert line.endswith(")"), "must end with the parenthetical reason"
    alert, sep, reason = line.partition(" (")
    assert sep, "missing ' (' before the parenthetical reason"
    words = alert.split(" ")
    assert len(words) == 3 and all(words), f"alert must be exactly three words, got {words!r}"
    assert reason[:-1].strip(), "parenthetical reason must be non-empty"
    assert "(" not in reason and ")" not in reason[:-1], "one parenthetical only"


def main() -> None:
    validate(LINE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
