STATUS: FAIL
Line: unit social-and-emotional-learning-grades-3-to-5 12

Read cold: s12.md in full with its plan_facts view, the frame unit 12 row with its cross-subject seams, the scope unit 12 section, "How every unit runs", the shared cards, the shorter path and the once-a-week path, days.csv rows 117 to 128, the eight g4 progression rows with their g3 and g5 neighbours, the health rows the plan retrieves (g4-fn-food-claims-source-check, g4-s-decide-with-help), the eight CASEL codes, APPROACH, the lens, UNIT-PLAN and the AGENTS.md read rules. The day list matches days.csv word for word. Kinds (3 U, 3 F, 4 A, Check, Respond), sections, school days (band 292 to 319, grade 4 132 to 159), retrieval rows, the code-to-evidence map on 127, the short-year fold-in (day 125), the once-a-week count (six sessions) and the minute sums agree with the layers above. Two FIRMs as found. (1) The day 117 retrieval quoted two questions as health grade 4 unit 11's source check, but they are not health's source check. The frame says to use health's questions, which are who made it, what they want, is there evidence, does an adult I trust agree. (2) Check item 2 (RD3) reused the story of the unit's own class trial samples: a low wall sign that young readers can see while the lunch cart still passes (lines 60 to 61, and field 2's lunch sign). That breaks UNIT-PLAN rule 4 and the "new case" test. Both are fixed. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:44 | FIRM | cross-subject card wrong | “Who issued this notice? Which schedule covers that day?” was given as health grade 4 unit 11's source check. Health's source check (health.csv g4-fn-food-claims-source-check) is: who made it, what they want, is there evidence, does an adult I trust agree. | Fixed: “retrieve health grade 4 unit 11's source check on the announcement: “Who made it? What do they want? Is there evidence? Does an adult I trust agree?”” |
| s12.md:53 | FIRM | item not a new case (UNIT-PLAN rule 4) | Item 2 (young readers cannot see a sign; a cart needs the aisle clear; answer: a low wall sign) is the story of the unit's own trial and map samples (lines 60 to 61, field 2's lunch sign, the 122 exit). A remembered answer passes it. | Fixed: a new case. The youngest singers cannot see the song chart on the high board, and the music teacher needs the floor in front of it clear for dancing. Meets: a second low chart on the side wall. Not yet (B): an easel in the middle of the floor. |
| s12.md:103 | SOFT | error sources | Letters A, B, C, E, F and G cite a day goal or progression row as their "source", but those lines name the step, not the misreading. Only D (day 124 note) actually states its error. | Use "from memory (met on day NNN)" for A to C and E to G. |
| s12.md:21 | SOFT | clarity | The plan says to count direction requests "before and during the trial", but it never says when the before-count is taken or who counts. | Add "count on school days 304 to 306 (before) with the lunch staff's tally strip". |
| s12.md:59 | SOFT | clarity | The RD1 row describes a class-work-wall case with role slips, but line 65 gives a different puppet-show case for day 127. It is unclear which case belongs to which day. | Label the row's case "day 126" and the puppet-show case "day 127". |
| s12.md:121 | SOFT | time | On the once-a-week path each pair interviews both ways in 75 seconds, about 37 seconds a side, in the one Application session that also chooses the trial. It is very tight but it is arithmetic-true (14 x 75 s + 120 s = 19 min 30 s). | Consider 90 seconds with the class map work moved to the shared final session. |
| s12.md:125 | SOFT | field 8 | The frame's provisional cost (about $10 printing for 30) is not stated. | Add "Printing estimate for 30 is about $10." |
| s12.md:59 | SOFT | item | The RD1 Meets sample's second question ("What could they see there?") is weakly tied to the partner's reply. | Use "What do visitors at the door stop to look at?" |

Counts: 2 FIRM, 6 SOFT.

For the layer above: the frame's unit 12 row says "Retrieval: the grade 3 rows (units 2, 5 and 6)", but g3-rds-good-for-us is a unit 1 row (frame unit 1 row; sel.csv notes). Suggest "units 1, 2, 5 and 6". The scope's Shorter path line "Each folded task is repeated on the next Application (days 15, 19, 36, 40, 132, 136, 142, 156)" leaves out grade 4's days. Suggest adding 78, 103 and 126 once the lead confirms which days are the next Applications for 67, 77, 102 and 125.
For the layers below: none opened.

Checked:
- Day list against days.csv (117 to 128, word for word); header kinds, sections, school days and weeks.
- Codes and skills per day; the eight CASEL texts; frame end-of-unit evidence and the days.csv 127 evidence-by-code note against field 5.
- Retrieval rows on 117, 120 and 124 against `retrieves`, and their keys (6 to 4 votes, and so on); the health retrieval questions against health.csv.
- Item keys: item 1 (May 6 is the only overlap), item 4 (3 to 7 of 8 is four more), and the 119 exit (Friday).
- Grade 5 pickups on days 143, 149, 182 and 185 against days.csv; the ELA core link; AASL V.D.2 placement.
- Minute sums on 126, 127 and 128, marking (45 min = 30 x 90 s), the short year and the once-a-week path.
- Safety: invented cases, the private log scored on steps only, teacher-arranged visits, disclosure steps, no clinical words.
- Family note in English and Spanish with the leave-out ids; APPROACH fields 2 to 10.
- unitplan.py check: PASS on s12.md after the edits.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s12.md field 4 (line 44): the day 117 health source-check retrieval now quotes health's four source-check questions, applied to the announcement.
2. s12.md field 5 item 2 (line 53): RD3 item replaced with a new case (song chart and dance floor) with a Meets and a Not yet (B) sample. It no longer repeats the class trial's sign-and-cart story.
unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-3-to-5:12": {"docs/courses/social-and-emotional-learning-grades-3-to-5/s12.md": "01acbbe6906adc9c"}} -->
