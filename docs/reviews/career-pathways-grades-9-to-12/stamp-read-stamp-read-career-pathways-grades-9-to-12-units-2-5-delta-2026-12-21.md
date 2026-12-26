STATUS: PASS
Small-change read of unit:career-pathways-grades-9-to-12:2, :3, :4, :5. Only the changed text was judged, against the rest of each plan, its day list, the scope and sequence, the frame and the matching section plans. Two FIRM faults were found and fixed.

## unit:2 (s02.md)

Changed: the D16 prompt is now a two-blank entry, the Emergency response replacement question asks for the change in total requests, and the Education timing was rewritten.

Verdict: pass after one fix. D16's key fits the new blanks (check, 38 seconds). Emergency response: 23 + 16 = 39 and 18 + 27 = 45, so up 6. Education day 14: 10 + 3 + 10 + 15 + 2 + 5 = 45, matching u02-1.md, and ten trios need ten starters.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s02.md:199, 294, 389 | FIRM | The day 21, 30 and 40 assessment rows still printed the old D16 question, so the plan gave two versions of one item. | All three rows now carry the new prompt. |

## unit:3 (s03.md)

Changed: readiness item 3, items 2, 3, 8, 9 and 10, and unseen items A and C were reworded. The goal map exits for days 45, 48 and 49 changed.

Verdict: pass after one fix. The reworded prompts still ask for each look-for in their keys. Item 9: $6.67 x 2,000 = $13,340, and $9,340 is left after a $4,000 move cost. Item C: 48.2/440.9 = 10.9% and 0.8/40.5 = 2.0%, with 9.9% and 1.9% from the wrong base. The three exits match E45, E48 and E49 in u03-1.md.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s03.md, item A | FIRM | The new prompt has a manager apply the national share to one workplace. Agreeing with the manager is error A, but the key coded only D, which would send that student to the wrong repair group. | Added the miss “The manager is right, 87.3% of nurses here are women” (A). D stays. |
| s03.md, item C | SOFT | "What growth ranking do both percentage changes support" does not plainly tell the student to write both percents, which the key expects. | none |
| s03.md, day 45 goal map row | SOFT | The exit shape is dense. It could be read as using pay to judge openness (error E). E45 makes clear that only the tally counts. | none |
| s03.md, readiness 3 and item A | SOFT | Curly apostrophes are mixed with straight ones. | none |

## unit:4 (s04.md)

Changed: readiness item 3 is a fill-in entry, exit slips 62 and 63 have fuller cases, and the day 67 response and short session 3 were rewritten.

Verdict: pass. Readiness 3: 2 x 4 = 8 months and 2 x $350 = $700. Slip 62: 50 - 48 = 2 mm. Slip 63 gives the class, program and award its key needs. Day 67: 5 + 10 + 15 + 5 + 10 = 45, still four groups covering every letter used before. Short session 3: 30 + 10 + 5 = 45, with the 25 minutes of device turns running alongside. The pointer to s05 item 3 is right.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s04.md, readiness 3 | SOFT | The key adds "catalog 2026", but the new entry has no blank for the source or year. | none |

## unit:5 (s05.md)

Changed: the lost-meeting folds, the short-path minute splits, readiness item 3, items 1 to 9 and the marking paragraph. Sample answers moved from the yearbook to a costume crew.

Verdict: pass. Session 3: 5 + 11 + 6 + 10 + 8 + 5 = 45. Interview session with day 76 folded: 5 + 3 + 6 + 5 + 4 + 20 + 2 = 45. Plan session: 2 + 20 + 21 + 2 = 45. The folds match the scope and sequence order (71 within the first six, 74 within ten) and the early-senior path. The costume crew history agrees across items 1, 2, 3, 6 and 9, and the day 68 yearbook model no longer gives away a scored sample. Item 8c: 6/24 = 25%.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s05.md, Folded teaching sessions | SOFT | One very long paragraph covers four calendars. It is correct but hard to use. | none |

RIPPLE: none. Both fixes stay inside the unit plan. The section plans describe D16 and item A by shape and point to the unit plan for the wording.

## For the lower layers

Nothing.

## Fixed and re-checked

- s02.md: D16 wording now agrees in all four places.
- s03.md: item A's key now codes error A.
- `unitplan.py check career-pathways-grades-9-to-12` passes after the fixes.

<!-- read-kind delta -->
<!-- read-hashes {"unit:career-pathways-grades-9-to-12:2": {"docs/courses/career-pathways-grades-9-to-12/s02.md": "cc9486cddebdcf7c"}, "unit:career-pathways-grades-9-to-12:3": {"docs/courses/career-pathways-grades-9-to-12/s03.md": "771c7dd4923df676"}, "unit:career-pathways-grades-9-to-12:4": {"docs/courses/career-pathways-grades-9-to-12/s04.md": "19d037d87df842c1"}, "unit:career-pathways-grades-9-to-12:5": {"docs/courses/career-pathways-grades-9-to-12/s05.md": "7515f419e501a311"}} -->
