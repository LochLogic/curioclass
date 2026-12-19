STATUS: PASS
Line: delta ss:media-arts-grades-3-to-5
RIPPLE: none

days.csv scope columns changed in three places. Day 1's goal and note now say "bathing and wrestling" scenes. Day 15's note now dates the zoetrope strip "place unrecorded, circa 1860". Every talk-and-written check day note (days 13, 61, 77, 125, 143, 189) now runs the self-check inside the table time ("(18) while the others self-check (5 of those minutes)"), which brings the day to 40 minutes. The old wording added up to 45. All of these changes match the frame and are correct. scope-and-sequence.md has no matching text to update: its unit 2 arc says only "a zoetrope strip", and nothing there names racing. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv day 48 and 110 notes (unchanged) | SOFT | The talk-only check days still read "while the others self-check and finish work, self-check 5, ... slack 10". This sums to 40 if the self-check is counted separately, so it is fine. It is now phrased differently from the six changed days. | Optional wording alignment. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Days 13, 61, 77, 125, 143, 189: 4 + 10 + 18 + 3 + 5 slack = 40, with self-check 5 inside the 18 (the frame's form, frame.md lines 114 to 118). One teacher hears one table while the rest self-check.
- Days 48 and 110: 4 + 18 + 5 + 3 + 10 = 40.
- Day 1: bathing and wrestling are first-scroll scenes; the temple-rite parody is still excluded; the frame row 1 sensitivity cell matches.
- Day 15: circa 1860, place unrecorded, matches the Cooper Hewitt record (1958-46-1-e via Commons) and the frame row 2.
- Day numbers, codes, kinds and school days unchanged. sequence.py check: 0 failures; plan.py check run.
Fixed and re-checked: none. unitplan.py check: PASS (no edit).

<!-- read-hashes {"ss:media-arts-grades-3-to-5": {"data/plans/media-arts-grades-3-to-5/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "19a366951246b5a9", "docs/courses/media-arts-grades-3-to-5/scope-and-sequence.md": "eea73d9afc8b48bc"}} -->
<!-- read-kind delta -->
