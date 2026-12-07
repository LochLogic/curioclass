STATUS: PASS
Line: frame social-and-emotional-learning-grades-3-to-5 (trusted final read)

Read cold: docs/courses/social-and-emotional-learning-grades-3-to-5/frame.md in full, against its frames.csv and course-list.csv rows, all 120 grade 3, 4 and 5 rows of data/progressions/sel.csv (plus the 40 grade 2 rows the seams name and the 40 grade 6 rows the handoffs name, one hop), data/standards/casel-5.txt for the codes named, data/progressions/library-excluded.csv for the three AASL codes, STANDARD sections 2 and 3, the SEL lens, sel-edges.md, AGENTS.md's read rules, and CALENDAR.md for the core check weeks. The frame matches the layers above in counts, placement, ownership, order and the course-level check weeks. As found, the read failed on five FIRMs. Two cells (units 6 and 12) said their items are "sampled again" by the next year's mid-year check, but the frame's own check table and units 8 and 15 move those items into retrieval openings. The grade 6 handoff table gave five unit titles that differ from the sel.csv grade 6 rows. Unit 10 left out the stretch-room control and the breathing or counting option that g4-sm-calm-down states, and the frame's Safety and Sensitivity lists left unit 10 out. Unit 6 loosened g3-sa-skills-grow's "jump-rope count during supervised PE" to "the class's own time or in PE". All five are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:198 | FIRM | self-contradiction | Unit 6's evidence says "sampled again by grade 4's mid-year check". The Course-level checks paragraph and table and unit 8 (line 200) say the grade 3 if-then item was moved out of the mid-year check into unit 8's retrieval openings. | "its if-then item returns as a retrieval item opening unit 8" |
| frame.md:204 | FIRM | self-contradiction | Unit 12's evidence says "sampled again by grade 5's mid-year check". The check table and unit 15 (line 207) say the source-check item opens unit 15 instead, and the grade 5 mid-year check samples only units 13 and 14. | "its source-check item returns as a retrieval item opening unit 15" |
| frame.md:133, 139, 144, 152, 160 | FIRM | contradicts layer above | The handoff table says its grade 6 unit names are "the rows' unit notes", but five titles differ from sel.csv: "Who I am in a new place", "Calm and careful", "Friends and talk", "Rules, feeds and facts" and "Our class proposal". | Use the row titles: "Who am I now?", "Stress and strong feelings", "Friendships that change", "Online and offline norms", "Goals and our team" |
| frame.md:202 (and 22, 24) | FIRM | safety control missing | g4-sm-calm-down's notes give the stretch control (room beside the desk to reach without touching furniture or another person) and the breathing or counting option. Unit 10 uses calm-down plans with body tools but states neither, and the Safety bullet and the safety-read list name only units 1 and 13. | Unit 10 Sens adds "stretches beside desks with room to reach, and a student may choose breathing or counting instead" and "safety (body tools)". Safety bullet: "(units 1, 10 and 13)". Sensitivity reads: "Units 1, 6, 7, 10, 13, 17 and 18" |
| frame.md:198 | FIRM | safety control does not match row | g3-sa-skills-grow says "multiplication facts in class, or a jump-rope count during supervised PE". The frame said either could be "practiced in the class's own time or in PE", which would allow rope jumping in the classroom. | "(multiplication facts in class, or a jump-rope count during supervised PE)" |
| frame.md:196 | SOFT | stale | Unit 4's Check set adds says the I-statement and listening wording will be "settled with health grade 3 unit 4 before either unit plan is written", but For the lead 4 says that wording is already settled. | Say "as settled with health (For the lead 4)" |
| frame.md:197 | SOFT | precision | Unit 5's Check set adds times the coat-hook test "so its check falls before session 51". Unit 5's Check is session 52 (the year-end check), and 51 is its last teaching session. | "before session 52" or "by session 51" |
| frame.md:204 | SOFT | wording | Unit 12's Sens says "Use the source-check questions from health grade 4 unit 11" as a rule. Elsewhere SEL teaches the step itself where health is not run. | Add "where the school runs health; otherwise SEL states them" |
| frame.md:325 | SOFT | stale fact | For the lead 9 lists media arts among grade 3's week 26 clashes, but CALENDAR.md now puts media arts grade 3's year-end in week 32. This is a historical note and the clash is settled. | Drop "media arts" or mark it "as at 2026-11-25" |
| frame.md:30, 267, 207 | SOFT | opaque reference | "(lesson 16's count)" and "(lesson 13)" point to a source the frame never names. | Name the doc or drop the parenthesis |
| frame.md:194-210 (units 2, 6, 7, 8, 9, 12, 14, 15, 17, 18) | SOFT | lens wording | The lens wants the reporting-route line in every unit's teacher notes. Unit 1 and the Disclosure bullet cover all units, but several unit Sens cells do not repeat it. | Optional: add "Disclosure: health's steps" to each Sens cell |
| frame.md:193 | SOFT | missing option | g3-sm-calm-down lets a student choose breathing or counting in place of a stretch, but unit 1's Sens names only the stretch control. | Add "or breathing or counting instead" |

Counts: 5 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: none were opened. The scope and sequence and unit plans should pick up the fixed lines: unit 6's if-then item opens unit 8, unit 12's source-check item opens unit 15, the jump-rope record is during supervised PE, and unit 10 gets a safety read and the stretch-room control.

Checked:
- frames.csv: 18 units, 192 days, 30 minutes, 2 a week, 96 weeks (3 x 32), term "year". course-list.csv rows are `grade:3|4|5`.
- Unit days by year come to 60 in each grade (G3 11+8+11+10+9+11, G4 10+10+8+11+9+12, G5 10+10+8+11+10+11), plus 4 check and respond sessions, so 64 a year. The unit before a check shows its size minus 2. frame.py reports the same.
- Every session and week range is consistent at two sessions a week (session n is in week ceil(n/2)), for every unit and every check, in all three years.
- Short path: G3 5,6,5,6,5,5; G4 5,5,5,6,5,6; G5 5,5,5,6,6,5. Each year is 32, and the check weeks (11 and 27; 15 and 26; 15 and 27) are as stated.
- Core check weeks from CALENDAR.md: G3 9,12,14,16,20,23,25,28,30-32; G4 8,10,12,16,19,21,23,27,30-32; G5 10,11,16,17,21,22,29-32. Health checks are in weeks 15/29, 14/29 and 14/28. No SEL check week (full or short path) falls on any of them.
- All 120 owned rows are placed once, each in the unit its sel.csv note names (year unit + 6 or 12). Nothing extra is claimed. There are no intra-grade assumes. Every assumes is one year back and every hands_on one year on.
- Grade 3 to 4 owned rows carry ~ codes and are listed as "begun" with matching code sets. Grade 5 Owned standards equal the rows' standard cells, including the AASL codes in units 14 and 17. All 40 CASEL codes exist in casel-5.txt and fit the content. The three AASL codes are in library-excluded.csv and accepted by progression.py.
- All 40 grade 2 seam rows' K to 2 units match their row notes, and the K to 2 grade 2 unit weeks match. The grade 6 handoffs' assumes and content match the g6 rows (titles fixed).
- Group sizes: no Understanding session introduces more than 3 sub-skills in any unit. Two-group and three-group splits match the stated session counts. Multi-week trackers fit inside their units.
- Course-level check pages are unit page items plus 2 samples, at most 5.
- Cross-subject facts spot-checked: health 3 to 5 unit numbers and titles; PE units 5, 6, 11, 16 and 18 and the jianzi and Pilolo picks; CS grade 5 unit 3 in weeks 11 to 17; the ELA 4 and 5 and social studies 3, 4 and 5 unit placements of each named lean.
- Brown v. Board of Education, 1954, Supreme Court, school segregation struck down: correct. Families in the cases lost jobs and loans (Briggs v. Elliott): consistent with the record.
- Safety, sensitivity and disclosure controls were compared with each row's notes; the two gaps are fixed above.
- No em dashes, US spelling, "Curio Class" in full, no product names. Ids unchanged.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Line 198 (unit 6): "sampled again by grade 4's mid-year check" became "its if-then item returns as a retrieval item opening unit 8".
2. Line 204 (unit 12): "sampled again by grade 5's mid-year check" became "its source-check item returns as a retrieval item opening unit 15".
3. Lines 133, 139, 144, 152 and 160: the grade 6 unit titles are now "(2, Who am I now?)", "(3, Stress and strong feelings)", "(4, Friendships that change)", "(5, Online and offline norms)" and "(6, Goals and our team)".
4. Line 202 (unit 10 Sens): now reads "Body tools with no spiritual framing; stretches beside desks with room to reach, and a student may choose breathing or counting instead. ... Agent reads: sensitivity; safety (body tools)." Line 22 now reads "(units 1, 10 and 13)". Line 24 now reads "Units 1, 6, 7, 10, 13, 17 and 18 also get the safety agent's read."
5. Line 198 (unit 6): now reads "(multiplication facts in class, or a jump-rope count during supervised PE)".
`frame.py check`: 0 failures. Status flipped to PASS.


## Delta fix after the scope read (Claude final read)

1. Unit 3 gratitude wall and unit 8 team project (frame line 195, unit 3; line 200, unit 8). Real frame fault. The two-week span ended before unit 3's three-part note is taught (group 3, sessions 7 to 9; days 28 to 30) and before unit 8's group 2 (days 79 to 82), so "two weeks" and "carries both groups" or "note uses SO5" could not both hold. The scope (For the lead 4) and days.csv (days 22 and 30; 75 and 82) run the wall days 22 to 30 and the project days 75 to 82, each closing before its Check. The frame now says the same:
   - Line 195 (unit 3): "The class gratitude wall starts on session 1 and runs the unit to session 9 (weeks 11 to 15), so group 3's three-part notes go on it, closing before the Check session (the carry-out cue)."
   - Line 200 (unit 8), Description: "A team project (a class guide to our routines for a substitute teacher day, reusing unit 7's substitute-day case so it does not repeat grade 3's welcome kit) starts on session 1, carries both groups and closes on session 8 (weeks 6 to 9, four weeks), before the Check session."
   - Line 200, Why here: "the four-week project fits its five weeks" (was "the two-week project").
   - Line 200, Check set adds: "Candidate: the class guide project sized so it ends before the Check session" (was "so its two weeks end").
2. Unit 14 four-week goal (frame line 206). Real fault in precision: "judged before the Check session" with a four-week goal from day 139 was ambiguous, since four calendar weeks from day 139 reach day 147, the Check. The scope and days.csv (day 139 start, day 146 "the four-week goal judged") judge it on the last Application session. The frame now reads: "The four-week goal and the three-week practice record start on session 1 (the carry-out cues) and are judged on session 8, the unit's last Application session, before the Check session; the goal's four weeks are the unit's four teaching weeks (weeks 6 to 9), one weekly check in each."

Not changed:
- Progression rows that still say two weeks (need a row change, the lead's call; not fixed): g3-soc-thankful ("The class keeps a gratitude wall for two weeks") and g4-sm-stay-on-task ("Across a two-week team project"). Both now differ from the frame and scope, which run the wall about four and a half weeks (days 22 to 30) and the project four weeks (days 75 to 82). The fix would be "for the unit" or similar in each row.
- Frame line 38 (Seams table, "Thanks become a two-week habit on a gratitude wall") copies the g3-soc-thankful row's step-up, so it stays until that row changes.
- g5-sm-set-goal's row ("a four-week goal ... runs inside the unit and is judged at its end") still holds with the new frame wording. No change.

frame.py check: 0 failures. The frame still PASSES.

<!-- read-hashes {"frame:social-and-emotional-learning-grades-3-to-5": {"docs/courses/social-and-emotional-learning-grades-3-to-5/frame.md": "a598620985819b46"}} -->
