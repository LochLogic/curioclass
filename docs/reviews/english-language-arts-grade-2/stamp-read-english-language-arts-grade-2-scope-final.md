STATUS: PASS
Line: ss english-language-arts-grade-2 (trusted final read)

Read cold, in full: docs/courses/english-language-arts-grade-2/scope-and-sequence.md and every row of data/plans/english-language-arts-grade-2/days.csv (scope columns only: day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves). Judged against the frame (in full), the course's frames.csv and course-list.csv rows, all 30 grade 2 rows of data/progressions/ela.csv (ela-excluded.csv has no rows), the ELA lens, RUBRIC-ELA.md, DEFAULTS.md and the CCSS codes named. The scope agrees with the frame on units, order, day spans, checks, minutes and safety controls. Every owned row is placed, taught before it is assessed, and assessed. Six FIRM faults were found: the frame's week 1 placement screen was not carried; RI.2.9 was marked as assessed one day before it was taught; three assessment rows coded evidence that their tasks do not collect, or their skills did not name; day 103's response omitted assessed day 101; day 160's response coded the wrong window; and the scope gave a false placeholder statement about the `unit` column. All six are fixed in the scope's home. After the fixes, the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:97; days.csv day 1 | FIRM | frame not carried | The frame (Days bullet, line 62, Units table unit 1) places "a short placement screen" in week 1 to arrange groups. Neither the scope nor days.csv carried it. | Scope: added "The cycle 1 oral turns on days 1 to 5, read beside the grade 1 day 160 needs record, are the frame's short placement screen; they arrange foundations groups only." Day 1 note: added a matching sentence (grouping only, no score). No minutes added. |
| days.csv day 133 | FIRM | ladder gap | `assess=observe` row codes RI.2.9. RI.2.9 is not in the row's skills or goal, and the informational comparison is first taught on day 134. | Removed "; RI.2.9" from day 133 codes. |
| days.csv days 83, 113, 117 | FIRM | assessment codes vs skills and task | Scope line 89 says an assessment row's skills name the rows sampled. Day 83 (mid) coded RI.2.7, RI.2.4, RI.2.5, RI.2.2 and L.2.4, which its goal samples, but its skills listed only fluency and connections. Day 113 (observe) coded RL.2.10 on a poster-presentation day with no literature reading. Day 117 (observe) coded W.2.3, L.2.5 and L.2.6 on an oral recording day: W.2.3 is a writing standard, and the scope places L.2.5 and L.2.6 on days 113 to 115. | Day 83 skills: added e2-images-and-text, e2-word-strategies, e2-text-features and e2-main-topic-paragraphs. Day 113 codes: removed RL.2.10. Day 117 codes: removed W.2.3, L.2.5 and L.2.6. |
| days.csv day 103 | FIRM | scope vs days.csv | The scope (line 121) makes day 103 "the single response slot" for the days 99 to 101 assessed components. The note said "Response to days 99 and 100", which leaves the day 101 editing evidence without a response. | Note: "Response to days 99 and 100;" changed to "Response to days 99 to 101;". |
| days.csv day 160 | FIRM | scope vs days.csv | The scope and frame make day 160 the response to the year-end window (days 158 to 159), whose only writing is the W.2.3 narrative. The row coded W.2.1 and RI.2.9, which the window does not sample, and omitted W.2.3. | Skills: "e2-opinion; e2-compare-texts" replaced with "e2-narrative". Codes: "W.2.1; RI.2.9" replaced with "W.2.3". |
| scope-and-sequence.md:5 | FIRM | false claim about days.csv | The scope said "The `unit` values remain 1.1 to 4.1 as placeholders until sections are planned". days.csv holds planned sections 1.1 to 1.6, 2.1 to 2.9, 3.1 to 3.12 and 4.1 to 4.10. | Replaced with "The `unit` values name the sections: 1.1 to 1.6, 2.1 to 2.9, 3.1 to 3.12 and 4.1 to 4.10." |
| days.csv days 82, 87, 92, 97, 102, 107, 112, 123, 128, 133, 138, 143, 148 | SOFT | flag consistency | In units 3 and 4 the foundations cycle-check days carry `assess=observe`. In units 1 and 2 they do not, and the scope does not describe the flag. On day 123 the flag sits on the first teaching day of RL.2.6. | Leave. A later pass could either flag cycle-check days the same way in every unit or remove the flag. |
| days.csv day 133 goal | SOFT | wording | The goal says "Read a garden article", but the day's new selection is g2-u4-05-b, the fewer-sprays article. The garden article was read on day 132. | The fix broke the day-layer `shows` match in the gate, so it was reverted. Fix the goal and `shows` together at the day layer. |
| days.csv days 27, 28 | SOFT | duplicate codes | RF.2.4a, RF.2.4b and RF.2.4c are each listed twice in codes. | Remove the duplicates on the next edit. |
| days.csv days 16, 29, 66, 89, 105, 116, 144 | SOFT | skills/codes cells | On these days the codes and skills do not match each other, for example W.2.6 without e2-revise-edit. Day 29 (observe) codes W.2.2 and L.2.2e, which its skills do not name. | Align the cells on the next edit. |
| days.csv day 77 | SOFT | response scope | The response day codes RI.2.2, which the mid-year window does not sample. | Optional: replace RI.2.2 with RI.2.1. |
| days.csv day 150 goal | SOFT | wording | "the first P1 groups" is an unexplained token. | Change to "the first observation groups". |
| scope-and-sequence.md:33, 37, 39, 165 | SOFT | spelling and process talk | UK spellings "catalogue" and "neighbouring"; the days.csv notes also use "catalogue" 19 times. Line 39 names an outside model ("Codex finding 2") in a page teachers may read. Line 49 refers to "this job's rule 2". | Use US spelling and drop the process references on the next edit. |

Counts: 6 FIRM, 7 SOFT.

For the layer above:
- The frame's source map (line 203) calls M4 U3 L8 and L10 "unscored preparation". The scope and days.csv carry RL.2.4 sound-device observations on those days (150 and 152), as the frame's own check 2 text implies ("days 150 to 153 literature observations"). Consider making the source-map wording say that the base lessons' own tasks are unscored, not the added RL.2.4 observation.

For the layers below:
- Day 133: the goal names the garden article while the new selection is the fewer-sprays article. Fix the goal and `shows` together.
- The unit 3 and unit 4 plans (s03, s04, u03-*, u04-*) should not treat the cycle-check `observe` flags as topic assessments.
- The day 117 and 118 plans should take W.2.3, L.2.5 and L.2.6 off the recording-day evidence. Day 160 should plan a narrative retry, not an opinion or paired-article retry.

Checked:
- Days numbered 1 to 160 with no gaps. Units: 32 (days 1 to 32), 42 (33 to 74), 41 (78 to 118), 39 (119 to 157), total 154. Course check days 75 and 76 (respond 77) and 158 and 159 (respond 160), total 160. This matches frames.csv (4 units, 160 days, 120 minutes, 5 a week, 32 weeks) and course-list (rows grade:2). Weeks: 32 = 7, 74 = 15, 75 = 15, 76 and 77 = 16, 78 = 16, 118 and 119 = 24, 157 to 160 = 32. All match.
- Kinds are all valid. `school_day` is blank and 160 = 160, as the scope states. `retrieves` is blank; retrieval is named in the notes.
- Topic lessons: 11+9+10+12+12+15+10+15+13+12+11+13 = 143. Added topic blocks: days 12 and 32; 42, 58 and the split L12 on days 70 and 71; 103, 117 and 118; 131, 156 and 157. Foundations lessons 1 to 130 sit in source order. The extra blocks are 7+7+6+4 = 24, and the cycle-check days match the scope lists.
- All 30 owned rows and every lettered code appear and are taught before they are assessed. After the fix, a script finds no ladder gap except day 123, where RL.2.6 is taught the same day as a cycle-check flag. Parents L.2.1 and L.2.2 close through all their lettered parts. Every code exists in the CCSS file. No other grade's row is claimed.
- The 31 grade 1 retrieval rows and their grade 2 days match the day notes. Each claimed grade 1 evidence day carries that row in grade 1's days.csv.
- Minutes: 6×2 = 12 oral; 6×4 = 24 conferences (days 26 to 30); 15×5 = 75 course check; 3×6 = 18 (days 99, 100, 150, 152); 10×3 = 30 posters; 20×2+10 = 50 and 10×2+5 = 25, then 43, then 58 (days 117 and 118); 6×5 = 30 (days 129, 153, 154).
- 100-minute route: 20+8+12+5 = 45; 15+10+10+15+5 = 55; lesson 5: 10+12+15+15+3 = 55; day 117 40 minutes; day 118 35 minutes; check days 75+25 = 100.
- Fold-ins: ten unassessed days, no cycle checks, 1,200 minutes, 150 meetings. The cycle-check days named for each neighbor are correct.
- Text record child ids and their first-read days (13/14/15, 37/46/49, 78 and 92 to 94, 85/87, 132 to 134, 126/127) match the day notes. Anchor count is 4 of 7 informational, 57.1 percent, as in the frame.
- Facts: Jacobs, The Fables of Aesop (1894), Ant and Grasshopper: a summer encounter and the moral "prepare for the days of necessity". La Fontaine book I fable I, Wright translation: the winter request to borrow and the refusal. Ozaki's edition holds "The Old Man Who Made Withered Trees to Flower", and the dog's death is in the tale. The hummingbird tale's origin is hedged. Mary Anning: poor family, excluded from the Geological Society of London. The grades 2 to 3 band is about 420 to 820.
- Calendar: math checks fall on days 90 and 91 and 144 and 145 (weeks 18 and 19, 29). Science checks are on school days 96 and 98 (week 20) and 136 and 138 (week 28). Social studies checks are on days 68 (week 14) and 152 to 154 (week 31). ELA to math separations are 14 and 13 days, and no check week is shared. Science and social studies bridge dates match the frame.
- Safety controls match the frame and the progression rows: no probing of home moves; no number scale for fossil time; invented product names; bee allergy checks, supervision and complete indoor photographs; audio stays in class with a partner option; tales credited with no mocking voices; forest fire without danger to people; class pot, no yard questions.
- No em dashes in either file.
- sequence.py check: 0 failures (4 notes, none new). frame.py check: english-language-arts-grade-2 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. Placement screen: scope line 97 and the day 1 note now carry the frame's week 1 screen, inside the existing cycle 1 oral turns.
2. Day 133: RI.2.9 removed from codes.
3. Day 83: four skills added. Day 113: RL.2.10 removed. Day 117: W.2.3, L.2.5 and L.2.6 removed.
4. Day 103 note now responds to days 99 to 101.
5. Day 160: skills now e2-narrative in place of e2-opinion and e2-compare-texts; codes now W.2.3 in place of W.2.1 and RI.2.9.
6. Scope line 5: the false placeholder sentence now names the sections.
SOFT fixes applied: none. A day 133 goal fix was tried and reverted because it breaks the day-layer `shows` match. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:english-language-arts-grade-2": {"docs/courses/english-language-arts-grade-2/scope-and-sequence.md": "3e6b626532c46149", "data/plans/english-language-arts-grade-2/days.csv": "65aa7e54bdd0a48a"}} -->
