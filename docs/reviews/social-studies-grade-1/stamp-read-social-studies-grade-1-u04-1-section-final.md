STATUS: PASS
Line: section social-studies-grade-1 4.1 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-1/u04-1.md in full and all eleven pieces in courses/social-studies-grade-1/u04-1/ (opener, story-day32-cases, story-kite-club, story-garden-election, cards-exits-32-34, cards-repairs, chart-our-decision-record, record, sheet-ballot-and-tally, sheet-draw-a-fair-rule, family), against s04.md, days.csv rows 32 to 34, items.csv and wrongs.csv rows s04-X32 to s04-X34, the MA and C3 standards text, the ss1-voting and ssk-class-decision progression rows, DEFAULTS.md and UNIT-PLAN.md. As found, the section was sound in content, safety and timing (each day sums to 30 minutes), but had two hard faults: the plan and the day 32 story told the teacher to count a fixed "five and three" for a whole-class block vote, and the record sheet kept one retrieval mark per child where the plan and unit plan keep three parts apart. Both are fixed. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u04-1.md:61; courses/social-studies-grade-1/u04-1/story-day32-cases.md:33 | FIRM | wrong content | Each child (about 30) drops a block in the closed cup, yet the teacher is told to count aloud a fixed "five and three". A real class vote cannot be scripted to 8 votes. | Plan: "the teacher counts aloud;". Story: "the teacher counts the blocks aloud." (done) |
| courses/social-studies-grade-1/u04-1/record.md:15 | FIRM | pieces contradict plan | Retrieval record is "one mark apart for each child", but the plan's field 3, the unit plan's field 4 and day 32 keep listening, a workable agreement and a reason apart. | "three marks apart for each child heard, listening, a workable agreement and a reason (shown, shown with help, not yet seen)" (done) |
| docs/courses/social-studies-grade-1/u04-1.md:60 | SOFT | evidence | Retrieval hears only three pairs, so "if many miss a part" (more than a third) cannot really be judged for the class. | Have the teacher circulate during the partner minute and mark the pairs heard there too. |
| docs/courses/social-studies-grade-1/u04-1.md:82; story-garden-election.md:21 | SOFT | clarity | "Point to the deed that fits organize": none of the four deeds clearly organizes (the job card's organize is the watering sheet). | Pair "organize" with Tomas watering when he is on the sheet, or reword the deed card. |
| u04-1.md:37-38, 41-43 (field 4) | SOFT | repair slots | Q and R share the 4-minute day 33 warm-up. B, J and T all go to the 4-minute day 35 warm-up. DEFAULTS allows one repair per warm-up. | Route one letter per warm-up, with the others moved to a small group during pairs. |
| family.md:12-14 | SOFT | family note | Leaves out the unit plan's "use evidence to judge made-up leaders" and "no one is asked about ... citizenship". The home ballots are scrap ballots for a snack, not the "supplied fictional ballots" of unit plan field 8. | Add the two unit plan clauses; name the supplied ballots. |
| story-day32-cases.md:10; cards-exits-32-34.md:14 | SOFT | pictures | "One person acts in each picture", but hook pictures show a group or no one. The E32 "loudest member" choice is drawn as a child with arms wide, not as loud. | Allow group scenes, or redraw them. Add a shouting speech bubble to E32 choice 2. |
| items.csv s04-X32, X33, X34 | SOFT | item shape | Each exit holds a mark plus a spoken ask. X33's two asks test two goals (election, equality). DEFAULTS: one ask per item. | Layer above: split X33 into X33 (mark) and X33b (spoken), as X35 and X38 already are. |

Counts: 2 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: (1) s04.md field 5, day 32 exit row: "a dance group must pick one of two closing dances" disagrees with items.csv s04-X32, the plan and the card ("a drum group ... two closing songs"). Change the unit plan row to the drum group and songs. (2) items.csv s04-X33: split into a mark item and a spoken item (equality). (3) items.csv puts s04-E1 to s04-E7 in unit 4.1 and E8 to E16b in 4.2, while s04.md field 5 says "Section 4.3 owns every item". Say which column means what, or align them. (4) plan.py shape-note FAIL lines for u04-1.md days 32, 33 and 34 (no "Shared shape" note) are baseline and course-wide (83 lines). A rule decision for the lead.
For the layers below: d032.md already says "Count aloud" (no fixed totals), which agrees with the fix. No day change needed.

Checked:
- Days, kinds, goals, codes, retrieval row and notes against days.csv rows 32 to 34 and s04.md.
- Standards quotes against data/standards (MA.1.T1.5, T1.6, D2.Civ.8.K-2).
- Exits E32 to E34 against items.csv and wrongs.csv: keys and error letters agree. The exit cases are new to the unit, and no tally is reused (6 to 2, 6 to 4; the end item uses 7 to 4).
- Every piece the days use exists and says what the plan says. All cases are marked invented. No real people.
- Safety and sensitivity: candidates are made up, no child's or family's vote is asked, ballot help is private, a child may pass, and safety and turns are never put to a vote.
- Minutes: day 32 5+5+9+6+5, day 33 4+8+6+7+5, day 34 3+5+4+6+7+5 (ballots 15 x 6 s = 90 s a line; count 30 x 3 s = 90 s).
- unitplan.py, plan.py, printday.py, keypages.py, gate.py.
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u04-1.md line 61 and story-day32-cases.md line 33: removed the scripted "five and three" count.
2. record.md line 15: the retrieval record now keeps three parts apart.
Checks: unitplan.py PASS for u04-1.md. plan.py: only the baseline shape-note lines (days 32 to 34) name this file. printday.py and keypages.py: 0 failures. gate.py: 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:4.1": {"courses/social-studies-grade-1/u04-1/cards-exits-32-34.md": "84bbe0e18ffbdec8", "courses/social-studies-grade-1/u04-1/cards-repairs.md": "be2a843d97b95545", "courses/social-studies-grade-1/u04-1/chart-our-decision-record.md": "995ec5a0a2583c66", "courses/social-studies-grade-1/u04-1/family.md": "78a7ae449b1bec7c", "courses/social-studies-grade-1/u04-1/opener.md": "84daed404d7dc658", "courses/social-studies-grade-1/u04-1/record.md": "51d8ac15a6f21825", "courses/social-studies-grade-1/u04-1/sheet-ballot-and-tally.md": "eb72c60d1a77d50f", "courses/social-studies-grade-1/u04-1/sheet-draw-a-fair-rule.md": "c395b8a592bcc697", "courses/social-studies-grade-1/u04-1/story-day32-cases.md": "a9b2d06c22e53d6f", "courses/social-studies-grade-1/u04-1/story-garden-election.md": "0d70a7b71c0dffcb", "courses/social-studies-grade-1/u04-1/story-kite-club.md": "703752d0ce8cbb4a", "docs/courses/social-studies-grade-1/u04-1.md": "c03f1b044b1b7e57"}} -->
