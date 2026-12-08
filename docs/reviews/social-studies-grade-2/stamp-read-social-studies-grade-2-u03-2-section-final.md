STATUS: PASS
Line: section social-studies-grade-2 3.2 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-2/u03-2.md in full and its eleven pieces (opener, Advice Cards A and B, Advice Cards C and D, Recovery Card 2 caption, explanation sheet, option and message cards, repair cards, Action Record, Response Box slips, exit cards, exit key), against s03.md, days.csv rows 34 to 36, items.csv and wrongs.csv rows s03-X34 to X36b, s03-E9 to E11 and the practice rows of days 34 to 36, sources.csv rows 33B, 33C and 34A to 34H, DEFAULTS.md, UNIT-PLAN.md and the lens. As found, the section failed on four FIRMs: two supported-work blocks could not hold their teacher time, the day 34 six answered X34b before marking X34, and the day 36 paper mark was made on the one class Action Record with no sheet for each child. All four are fixed in the plan and pieces; the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-2.md:59 | FIRM | cannot run in its minutes | Day 34 supported work, 12 minutes: 4 for every child's Recovery Card 2 explanation, then "Next 8 minutes: the six heard (about 5 minutes); the small group (5 minutes)": 4 + 5 + 5 = 14 minutes of teacher-led time in 12 | Done: 14 minutes ("Next 10 minutes"); day 34 is 5 + 3 + 9 + 6 + 14 + 2 = 39 minutes |
| u03-2.md:72 | FIRM | cannot run in its minutes | Day 35 supported work, 11 minutes: 4 for every child's revision, then the six (5) and the small group (5): 14 minutes in 11 | Done: 14 minutes; day 35 is 5 + 4 + 8 + 6 + 14 + 2 = 39; header now "Days run 37 to 39 minutes" (frames.csv allows 40) |
| u03-2.md:59-60 | FIRM | answer heard before the mark | X34b ("Point to the line on Advice Card C that says the same as the first poster") uses the reserved School Message Case and is asked of the six in supported work; it pairs Poster 1 with Card C, which is X34's answer, before the six mark X34 | Done: each of the six marks X34 at the table first, then is asked X34b |
| u03-2.md:29; u03-2/cards-exits-34-36.md:29; u03-2/blank-action-record.md:33 | FIRM | paper mark with no sheet for each child | X36 is a paper mark ("circle the picture of the job you did, then finish the line") made on the class Action Record, one sheet for 30 children, so no child's mark can be scored | Done: a job strip for each child (the Action Record's four job pictures and "I helped by ___") is the day 36 exit card; plan field 3, the Action Record note and still-to-make name it |
| u03-2/cards-advice-c-d.md:22-26 | SOFT | card length | Advice Card D has four lines; the plan header and s03.md say at most three short sentences | Drop line 4 (clean water) when the card is next revised, or record the exception |
| u03-2/cards-exits-34-36.md:23-24 | SOFT | passable by matching words | Room 4's "Listen to the safety officials" matches line 2 "Listen to public safety officials" word for word | Reword the message ("Do what the safety helpers tell you") so meaning, not words, is matched |
| u03-2/cards-recovery-2.md:15 | SOFT | note does not match the caption | The teacher note says the caption names "shops filled with water"; the caption says "Floodwater damaged homes and shops" (reworded per sources.csv 33C) | Note: "homes and shops damaged by floodwater, mail by a mobile unit" |
| u03-2.md:28 | SOFT | weak spoken ask | X35b "Our poster is hung" is asked on day 35, before the vote and before anything is hung (the class may choose an announcement), and repeats X36b | Ask it on a pictured invented case, or drop it for X36b |
| u03-2.md:24 | SOFT | dangling words | "and the two daily rows above" names nothing | Cut the words |
| u03-2.md:84 | SOFT | tight minutes | Day 36 "Do it", 6 minutes, to hang six panels or walk the class to another room and back | Note that the announcement goes with six speakers and an adult, the rest stay |

Counts: 4 FIRM, 6 SOFT.

Items whose printed task or key changed: s03-X36 (the mark is now on a job strip for each child; stem, answer and key unchanged).
For the layer above: (1) items.csv s03-E9 answer: "shops filled with water" is not on the Recovery Card 2 caption; use "An effect on a person's day, such as homes and shops damaged by floodwater or mail served by a mobile postal unit." (2) s03.md field 5 exit rows for days 34 to 36 show the replaced exits; align to items.csv s03-X34 to X36b. (3) s03.md field 5 item 4 answer "interrupted travel" is on no card (sources.csv 33C: no card says a road closed); use an effect the Recovery Card 2 caption shows.
For the layers below: day 34 and day 35 day files: supported work is 14 minutes; on day 34 the six mark X34 at the table before X34b. Day 36 day file: hand out a job strip for each child for X36.

Checked:
- Days, kinds, goals, codes, minutes and item 4's revise-then-score path against days.csv and s03.md; four supported-work minutes on days 34, 35 and 36.
- Every exit stem, answer and wrong against items.csv, wrongs.csv and the key; Advice Card lines against sources.csv 34A; Recovery Card 2 facts against 33B and 33C.
- No invented safety rule; the class chooses among options the school allows; fair vote with a pass; no drills or cleanup; no child asked about a flood they lived through; nothing about the home reported.
Not checked: day files.

The read found 4 FIRM. Fixed and re-checked:
1. u03-2.md day 34: supported work 14 minutes.
2. u03-2.md day 35: supported work 14 minutes; header minutes.
3. u03-2.md day 34: the six mark X34 before X34b.
4. u03-2.md field 3 and still-to-make, cards-exits-34-36.md, blank-action-record.md: a job strip for each child for X36.
Checks: unitplan.py PASS for u03-2.md; plan.py prints only notes for days 34 to 36 (no line names a 3.2 file); printday.py and keypages.py clean; gate.py 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:3.2": {"courses/social-studies-grade-2/u03-2/blank-action-record.md": "64c62d88d00affe3", "courses/social-studies-grade-2/u03-2/blank-explanation-recovery-2.md": "d053e2c0b3228aef", "courses/social-studies-grade-2/u03-2/blank-response-slips.md": "29fb8acc9d6115af", "courses/social-studies-grade-2/u03-2/cards-advice-a-b.md": "6509e49e010c1695", "courses/social-studies-grade-2/u03-2/cards-advice-c-d.md": "3d8ffe9ff4488b24", "courses/social-studies-grade-2/u03-2/cards-exits-34-36.md": "811841c11c86bd12", "courses/social-studies-grade-2/u03-2/cards-options-messages.md": "138e3393c675173e", "courses/social-studies-grade-2/u03-2/cards-recovery-2.md": "c6eae9e58f1c1d28", "courses/social-studies-grade-2/u03-2/cards-repairs-34-36.md": "4fe084821e75e44f", "courses/social-studies-grade-2/u03-2/key-exits-34-36.md": "ef5cb707094022bd", "courses/social-studies-grade-2/u03-2/opener.md": "c0aed86c38515f15", "docs/courses/social-studies-grade-2/u03-2.md": "0f8b4bb2dff16305"}} -->
