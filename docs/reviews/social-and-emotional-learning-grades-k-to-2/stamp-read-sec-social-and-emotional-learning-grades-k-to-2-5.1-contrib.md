STATUS: PASS
Line: section social-and-emotional-learning-grades-k-to-2 5.1

Read the section plan u05-1.md in full, all 14 pieces (opener, room, figures, places, line, recall, rug, bend, desk, new, key, family, log, record), s05, the days.csv rows 39-41, items, wrongs, handbacks, errors and materials rows, DEFAULTS and the engine rules. The plan agrees with the unit plan and data on days, kinds, goals, codes, exits, minutes and hand-backs. Two real faults found in the plan (E39 naming order against the printed Story time picture; day 39 Partners arithmetic) and one in day 41's Partners arithmetic; all fixed. unitplan.py PASSes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-1.md:21 (E39) | FIRM | content | Plan names the voices "quiet talk, table talk, calling"; the Story time picture and d039 run left to right "table talk, calling, quiet talk". A teacher following the plan would label the wrong mouth against the key. | Plan now says "from left to right ... table talk, calling, quiet talk." |
| u05-1.md:60 (day 39 Partners) | FIRM | timing | Four exchanges at 45 s each way = 4 x 90 s = 360 s = the whole 6 minutes, with no signals, switches or hand-out for 30 children (8 role switches at 10 s = 80 s over). | Two exchanges passing blocks plus one leading/following (each child leads 45 s) = 270 s; 90 s left for signals and switches. Same child roles, both leader and follower still done. |
| u05-1.md:90 (day 41 Partners) | FIRM | timing | Two scene exchanges (180 s) plus three minutes of trio building = 360 s with no time to form ten trios from 15 pairs. | Scenes 3 min, 30 s to form trios, trios 2.5 min (about 50 s a leader, leaders still change twice). |
| u05-1.md:5.2 return wording | SOFT | other | "Otherwise give everyone the replay..." in section 4 reads ambiguously against s05's "children who need it". | none |
| u05-1.md:59 (day 39 Together) | SOFT | timing | 3 sorts, 3 voices, 3 shows in 2 minutes (about 40 s each): tight. | none |
| u05-1.md:74 (day 40 Warm-up label) | SOFT | other | Label "E39 return" but the warm-up returns day 38 feedback (handbacks.csv 38 to 40 names it so). | none (data) |
| u05-1.md:5 | SOFT | other | s05 gives days 39-47 "4 to open, 4 to model, 9 practice, 3 exit"; days.csv rows for 40 and 41 split 5/1/11/3 and 5/3/9/3. The rows rule. | none |

Counts: 3 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: materials.csv row "Story time" note, and rug.md teacher_note (copy), name "quiet talk, table talk and calling" while the picture runs table talk, calling, quiet talk; reorder both to "table talk, calling and quiet talk as you point left to right". Not changed here (copies of data).
For the layer above: u04-2/d038.md "### Tomorrow" says only "Practice taking turns with blocks." and must name day 39, e.g. "Day 39 opens unit 5: practice taking turns with blocks." Evidence: lesson.py seam check ("Tomorrow of day 38 never names day 39").
For the layers below: day 39 and 41 Partners lines changed to match (see days report). Day 38 hand-off above.
Checked / not checked:
- Checked: plan vs s05, days.csv, items, handbacks, errors, materials; pieces' text and printed labels; leave-out bridge arithmetic (1+9 then 2+2+3, +3 exit = 20).
- Not checked: art quality; other sections' days; day 42 content beyond its named hand-off.
The read found 3 FIRM. Fixed and re-checked: (1) plan E39 order; (2) plan day 39 Partners; (3) plan day 41 Partners.
Checks after fixes: clean for the plan (unitplan PASS); daycheck shows one FAIL line on d038's Tomorrow (not my file).

Re-check after the day 38 Tomorrow and E39 mark-order changes (2026-12-20)
- E39 now says "medium, long and short sound marks"; rug.md's second svg paths run h47, h84, h14 left to right under Table talk, Calling, Quiet talk, so plan, picture and d039 agree. No edit needed.
- daycheck u05-1: 0 FAIL lines. daycheck u04-2: 0 FAIL lines. unitplan.py check: all PASS.
- 0 FIRM remain. STATUS PASS.

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:5.1": {"courses/social-and-emotional-learning-grades-k-to-2/u05-1/bend.md": "02ae17ffc0793799", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/desk.md": "17d410a008fcbed3", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/family.md": "d0de48a54f07af4b", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/figures.md": "f5a9335b0de04d2c", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/key.md": "7d09fbc714c52e0f", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/line.md": "f020ddc64f3ae24d", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/log.md": "ea2e80caedc53684", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/new.md": "3938ea0032d95d31", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/opener.md": "86c61df97757b67f", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/places.md": "6e335de9025ba30c", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/recall.md": "9c3ad188ee640743", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/record.md": "dcd0c52c53495cdd", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/room.md": "569815bd95ca9214", "courses/social-and-emotional-learning-grades-k-to-2/u05-1/rug.md": "9fe90311b7f4b73b", "docs/courses/social-and-emotional-learning-grades-k-to-2/u05-1.md": "1a3aa40016b1afad"}} -->
