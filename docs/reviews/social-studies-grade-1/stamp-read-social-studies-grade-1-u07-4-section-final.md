STATUS: PASS
Line: section social-studies-grade-1 7.4 (trusted final read)

Read cold: docs/courses/social-studies-grade-1/u07-4.md in full and every piece of the node (opener, exit cards and key 78 and 80, claim frame and its key, look-back columns, picture checklist, water-bottle model, day 79 packet, fresh-try cards, move cards), against s07.md (fields 5 to 7 and 10), days.csv rows 78 to 80 including check_min, and items.csv and wrongs.csv rows s07-X78, X80, X80b and s07-E1 to E6. As found, the section failed on two points. The day 79 paper parts could not fit their 20 minutes: 3 x 4 + 4 x 2 = 20 minutes of paper work, plus 3 minutes each child spends away in a spoken group, makes 23. The plan also left out the day 80 exit (s07-X80 and X80b, the lending shelf), which days.csv names as day 80's fresh try and which the exit card and key print, so its fresh-try minutes had no room for it. The packet matches s07 field 5 and its sources, the error repairs, the status limits and the "change, not cause" teaching are sound. Both FIRMs are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u07-4.md:67; courses/social-studies-grade-1/u07-4/opener.md:25 | FIRM | cannot run in its minutes | 20 min of paper work (items at 3, 3, 3, 4, 3, 4) + 3 min away in a spoken group = 23 > 20 | Paper parts are now about 2.5 minutes each (items 4 and 6 about 3.5), so 17 minutes of work plus 3 away makes 20. The opener says the same |
| docs/courses/social-studies-grade-1/u07-4.md:26,77,80 | FIRM | contradicts data; cannot run as written | No E80 in field 3, and the day 80 fresh try spent all 10 minutes hearing 20 children, with no room for exit card 80 | Added E80 (the X80 and X80b case, answers and errors L and B). Fresh try: mark 1 + six heard 3 + 12 fresh-try asks 6 = 10 minutes; Evidence names E80 |
| docs/courses/social-studies-grade-1/u07-4.md:57 | SOFT | layer above | Day 78 gives the local claim only a 2-minute pair check, and the teacher's note goes back after day 80. days.csv day 78 asks for written feedback and five further revision minutes before scoring, while s07 says day 78 local writing is never scored | See "For the layer above" |
| docs/courses/social-studies-grade-1/u07-4.md:50 | SOFT | tight time | 3 minutes to redraw, recount and log the baseline place | Let the teacher take the count before class, as on day 70 |
| courses/social-studies-grade-1/u07-4/packet-day-79.md:10 | SOFT | unclear | "The people in the first three cards are made up": the first cards printed are Sources A and B and the comparison cards, so this could be read as the comparison cards | Say "Nola, Paz and Ren are made up" |
| docs/courses/social-studies-grade-1/u07-4.md:66 | SOFT | time | A child whose spoken turn is ask 1 has no turn left to dictate the item 6 claim, which "is taken at the child's spoken turn" | Take item 6 dictation from a child who needs it on day 80, or during a free group slot |
| docs/courses/social-studies-grade-1/u07-4.md (days 78, 80) | SOFT | checker | plan.py shape-note FAIL on days 78 and 80. This is course-wide and in the baseline | Add a "Shared shape" note when the course does it |

Counts: 2 FIRM, 5 SOFT.

Items whose printed task or key changed: none.
For the layer above:
1. days.csv day 78's note ("Give the local claim written feedback ..., with five further writing minutes for revision before scoring") contradicts s07 field 5 ("Day 78 local writing is practice, never scored"). Change the day 78 note to "The local claim is practice, never scored; return written feedback after day 79".
2. s07 field 5 says "about three minutes each for items 1 to 3 and 5, four for items 4 and 6". With the 20-minute check_min row and 3 minutes away per child, that cannot fit. Change it to "about two and a half minutes each ..., about three and a half for items 4 and 6".
For the layers below: d079 should be checked against the 17-minute paper pacing. d078 sums to 30 with minutes different from the plan (1, 4, 5, 3, 6, 6, 2, 3); the plan's minutes are 3, 3, 5, 3, 5, 5, 2, 4.

Checked:
- Plan against s07 (the packet text, items 1 to 6 and their parts, the response allocation and moves, errors E, K and B).
- Pieces against the plan; exits and key against items.csv and wrongs.csv; the built key block left untouched.
- Day minutes: 78 and 80 sum to 30; 79 is 5 + 3 + 20 + 2.
- Spoken groups: 5 x 6 x 30 s = 15 minutes of the 20.
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u07-4.md day 79 paper pacing, with the opener aligned.
2. u07-4.md: E80 added and the day 80 fresh-try minutes re-split.
Checks: unitplan.py PASS. plan.py: only the course-wide shape-note lines. printday.py ("every check item prints on a page of its own day") and keypages.py (0 lines): no FAIL. gate.py: 0 failing findings against the baseline, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:7.4": {"courses/social-studies-grade-1/u07-4/cards-exits-78-80.md": "60ae2f2b943caa6c", "courses/social-studies-grade-1/u07-4/cards-fresh-tries-day-80.md": "557a802743af61a9", "courses/social-studies-grade-1/u07-4/cards-moves-day-80.md": "df03f109bfcd1b9d", "courses/social-studies-grade-1/u07-4/key-exits-78-80.md": "056f1235a73a8ae8", "courses/social-studies-grade-1/u07-4/key-sheet-claim-frame-day-78.md": "4471eac46dee0634", "courses/social-studies-grade-1/u07-4/opener.md": "0492801c0f36d5b1", "courses/social-studies-grade-1/u07-4/packet-day-79.md": "7838a687a9b2e6a7", "courses/social-studies-grade-1/u07-4/sheet-claim-frame-day-78.md": "ef2d53eb42166c81", "courses/social-studies-grade-1/u07-4/sheet-look-back-columns-day-78.md": "71b3129eba466332", "courses/social-studies-grade-1/u07-4/sheet-picture-checklist-day-78.md": "e558c5202705a5b1", "courses/social-studies-grade-1/u07-4/story-water-bottle-model-look-back-day-78.md": "388a71220c254311", "docs/courses/social-studies-grade-1/u07-4.md": "b7bfbb1236efc196"}} -->
