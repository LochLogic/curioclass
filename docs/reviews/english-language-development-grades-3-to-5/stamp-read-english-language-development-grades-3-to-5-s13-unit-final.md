STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 13

Read cold: s13.md in full with its plan_facts view, the frame row for unit 13 and every frame line naming it (seams, models carried, checks), the scope's unit 13 section, grade 4 year map, retrieval table and course-level checks, days.csv rows 232 to 252 (and the later rows field 3 names: 271, 304, 310, 343, 346, 410), progression rows g4-sc-explain, g4-si-explain and one hop (g3-sc-explain, g3-si-explain), the ELD approach, lens, UNIT-PLAN fields, AGENTS read rules, and the three ids in wida-2020-words.txt. The host was confirmed in science grade 4 (frame, days.csv, s04, u04-1, s02/u01 search). The plan is strong: the beach assessment is new and keyed, every part of all three ids has an item, every teacher-judged item has look-fors and a meets / not-yet sample at each entry point, the minutes add up on 236, 250, 251 and 252, and withdrawal days match days.csv. As found it had one FIRM in its own prose (a wrong host skill id) and carries one FIRM from the layer above: the day list (days.csv 242 to 244) sends the teacher to "unit 2's ball test", but the marble-and-cup ball test is science grade 4 unit 1 (s4-speed-energy, s4-collisions); science unit 2 has no ball test. The plan's own prose teaches the right case (marble to cup, Ramp record R, the collision account), but the day list cannot be corrected here, so the read stays FAIL until days.csv and the frame are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:29 | FIRM | wrong id | Host-teacher note tagged the collision record s4-energy-transfer; the ramp and collision records are science unit 1 (s4-speed-energy, s4-collisions) | Fixed: "the earlier energy model (s4-energy-transfer, science unit 2) and the ramp and collision records (s4-speed-energy and s4-collisions, science unit 1)" |
| s13.md:149-151 (day list, from days.csv 242 to 244) | FIRM (layer above) | wrong host fact | "how energy moved in unit 2's ball test": the ball test is science grade 4 unit 1, days 1 to 15 | Cannot fix in the unit plan; see For the layer above |
| s13.md:48 | SOFT | time | Paired sketch is 45 + 45 + 30 + 60 + 60 seconds = exactly 4 minutes with nothing left to hand out the gray copies | Lay the gray copy face down with the set-out on 250 (inside the 3 set-up minutes) |
| s13.md:50 | SOFT | time | 15 one-minute turns with one minute in all for 15 changeovers is very tight | Hear at seats (as unit 14 does) or allow 2 minutes for moves from the quiet-work block |
| s13.md:14 | SOFT | wording | "Grade 5 ... extends the model to branching causes" while g4-si-explain's own row already names the 4 to 5 stage as branching causes | Say grade 5 adds causes weighed and food-energy chains, or drop the clause |
| s13.md:132 | SOFT | source | "consulted the published SI Explain list" cannot be checked here; the scope says the printed expectation lists are not loaded | Name the page read and date, or mark "source to check" |
| s13.md:128-136 | SOFT | field 10 | No explicit "no claim of effect" line (none is made) | Add "No claim of effect is made." |

Counts: 2 FIRM, 5 SOFT.

For the layer above:
- days.csv rows 242, 243 and 244 (goal): change "unit 2's ball test" to "unit 1's ball test".
- frame.md row 13 (What students learn): change "then how energy moved in unit 2's ball test" to "then how energy moved in unit 1's ball test"; in the host cell add "faster and harder (s4-speed-energy, s4-collisions, science grade 4 unit 1, days 1 to 15; weeks 1 to 3) retrieved" beside the unit 2 energy model.
- scope-and-sequence.md unit 13: Arc "Day 242 meets the second part, how energy moved in unit 2's ball test" and Host-teacher note "unit 2's ball test" to "unit 1's ball test"; Host line add science grade 4 unit 1 retrieved. Its Host line also has a stray "S.cience".
- data/progressions/eld.csv g4-sc-explain cross_subject: consider adding science:s4-collisions (host investigation) since the row's ball-test explanation leans on it (owner call).

For the layers below: none (no u13-*.md file exists).

Generator note: the plan_facts view prints the field 5 "Time: 30 minutes a day" skel line twice (3 rows, then 2 rows); not a unit fault.

Checked:
- Day span, kinds (6/3/6/2/1), section, codes per day, assess days, retrieval day 236, day list against days.csv (unitplan.py PASS).
- Carried ids marked ~, SI 4-12 Explain owned; all parts itemized (1, 2, 3, 5; 4a-b, 6a-d).
- Withdrawal days: 5 and 6 after 240 (SC) and 246 (SI); 3 and 4 from 247; 1 and 2 lose the cloze before the check.
- Items: one ask, new case, keys, error letters, look-fors and two samples per level; no reuse of practice cases.
- Minutes: 236 (3+3+2+2), 250 (3+5+4+16+2), 251 (3+24+3), 252 (3+20+5+2); marking time stated.
- APPROACH fields: host note, change of audience 246, self-check 247, error reasons and remedies, family note in English and Spanish with the flood preview and alternate text, disclosure steps, language-or-disability line, newcomer, long-term learner and disability notes.
- Field 3 forward links (271, 304, 310, 343, 346, 410) against days.csv.
- Host science facts against science grade 4 days.csv, s04, u04-1 and u01.
- Late leans: none listed for this unit.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s13.md:29, host-teacher note: collision record relabeled s4-collisions (with s4-speed-energy, science unit 1); energy model kept as s4-energy-transfer, science unit 2.
The day list FIRM (days.csv 242 to 244) needs the layer above and stays open.
unitplan.py check: 0 failures on s13.md. Result after fixes: FAIL (one FIRM waits on days.csv and the frame).

Lead note: the layer-above FIRM is now fixed in the same change: days.csv 242 to 244, frame row 13 and the scope's unit 13 Arc and host-teacher note all say "unit 1's ball test" (science grade 4 unit 1, the marble-and-cup trials, days 1 to 15), and the s13 day list copies the new days.csv goals. Both FIRMs are fixed, so the unit passes. Adding science unit 1 to the host cell as retrieved is left as a SOFT.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:13": {"docs/courses/english-language-development-grades-3-to-5/s13.md": "16a2ae74c1a89ead"}} -->
