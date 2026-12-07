STATUS: PASS
Line: frame english-language-development-grades-k-to-2 (trusted final read)

I read the whole of docs/courses/english-language-development-grades-k-to-2/frame.md and checked it against the layers above: its frames.csv and course-list.csv rows (rows = grade:K|1|2), all 33 owned rows of data/progressions/eld.csv for grades K, 1 and 2, the grade 3 rows named in hands_on (one hop), the ELD lens, STANDARD.md, APPROACH.md, eld-edges.md, the AGENTS.md rules, and the WIDA id list. I also checked every host citation against data/plans/calendar.csv and the core frames' Units tables. As found, the frame was sound in its arithmetic, row placement, seams, standards and sensitivity controls. It had four FIRM faults: one line contradicted the Units table (SI rows "share" their unit's key language use, but unit 5 does not); unit 10's "If later" line got its own timing wrong; unit 17's day-2 retrieval left out an assumed row, against the frame's own retrieval rule; and two check days put a whole class's one-minute talk tasks into one 30-minute day, against the frame's own half-a-class-a-day planning figure. All four are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:13-15 | FIRM | internal consistency | "The four SI rows of each year ride inside the content unit whose key language use they share", but k-si-argue rides in unit 5 with k-ss-inform (Inform). The frame's own line 63 and the Units table both show this | Add ", except kindergarten SI Argue, which rides in unit 5 beside SS Inform, since no K content standard has an Argue id" |
| frame.md:235 (unit 10, If later) | FIRM | wrong fact, contradicts own weeks | "light starts in science in week 16, so the unit's first week is sound only". ELD unit 10 is weeks 14 to 17 and science grade 1 unit 5 opens on school day 79 (calendar.csv), so ELD days 67 to 78 (weeks 14, 15 and most of 16) are sound only, not one week | "light starts in science on school day 79 (week 16), so the unit's days 67 to 78 are sound only" |
| frame.md:242 (unit 17) | FIRM | ladder / internal consistency | The Course in brief says every row grade 2 assumes opens as a day-2 retrieval task. g2-sc-explain assumes g1-sc-inform, but unit 17's retrieval line names only g1-sc-explain and g1-si-argue | "Retrieval on day 2: grade 1's sound-and-light chain, its parent-and-young reports and its claims with reasons, ..." |
| frame.md:23-25 and :269 | FIRM | cannot run in its minutes / contradicts own check plan | The one-day mid-unit assessments (units 1, 2, 19) are talk tasks heard one student at a time, and the one-adult option for the K mid-year check puts "every talk task on day 87". At the frame's own "about a minute each" and class of 30, that fills the whole 30 minutes, while the check rows plan only about half a class a day | Mid-unit day: "(a talk task heard one student at a time, about a minute each: about half the class that day, the rest during the next day's partner rehearsal)". Day 87: "the talk tasks on day 87, any not heard finished during the respond day's paired rehearsal on day 88" |
| frame.md:251 (K mid-year check) | SOFT | precision | "Unit 3's end-of-unit record (days 82 and 83)". With unit 3 ending on day 85 and the respond day following the end-of-unit assessment inside the unit, days 83 and 84 is the likelier pair | Say "days 83 and 84", or leave the days to the scope and sequence |
| frame.md:235 (unit 10, end-of-unit) | SOFT | check design | "a new short clip or photo pair from the host's own records (rice jumping on a drum; a toy seen and unseen in a box)". These are things the class already saw in science (the toy box is the host's anchor), so they are not unseen content | "a new short clip or photo pair (Curio Class's own, of the same kind as the host's records)" |
| frame.md:229 (unit 4) | SOFT | safety wording | "a gentle push of a ball follows science grade K's own controls" is right in effect, but the row spells out "teacher-led under the host's full roll controls, including goggles for everyone" | Add "teacher-led, under the host's full roll controls, goggles for everyone" |
| frame.md:235 (unit 10) | SOFT | safety wording | The row says the sound record is played "at classroom volume"; the frame says only "follows science grade 1's controls" | Add "at classroom volume" |
| frame.md:227 (unit 2, Check set) | SOFT | internal wording | "bar item 12, the self-check page's first use", but every unit, unit 1 included, has the self-check moment (Course in brief) | "the self-check page's first use on a story's stages", or drop "first use" |
| frame.md:237 (unit 12) | SOFT | host timing | ELD days 113 to 117 come before science grade 1 unit 7 opens (school day 118). The unit is not listed among the "ahead" units and has no "If later" line of its own (the cross-subject table has one) | Add unit 12 to the "ahead" list, or copy the cross-subject "if later" line into the row |
| frame.md:240 (unit 15) | SOFT | consistency | Unit 15 has 19 days and two rows, like unit 14, but is not among the "three tight units" | Name it, or say why it is not tight (math unit 2 runs alongside it day for day) |
| frame.md:235 (unit 10) | SOFT | ids in full | The unit claims "every part of the grade 1 ids" but does not name "telling what was seen" or "linking events to what happened" from the row | Add both clauses to the SC Explain sentence |
| frame.md:101-102 (newcomer strand) | SOFT | precision | "the four K Inform ids" are four Inform pairs (eight ids), and "WIDA.ELD-LA.2-3.Inform" is shorthand for two ids | "the four K Inform pairs (eight ids)"; "the two WIDA.ELD-LA.2-3.Inform ids" |
| frame.md:245 (unit 20, Check set) | SOFT | rubric fit | "PRIME Breadth.ELD, a key language use carried across all three years" fits Breadth.KLU (key language uses growing across the year) better | "PRIME Breadth.KLU" |

Counts: 4 FIRM, 10 SOFT.

For the layer above: none

For the layers below:
- The scope and sequence should spread each mid-unit talk task over that day and the next (the fixed line), and spread the K mid-year talk tasks over days 87 and 88 where one adult gives both math and ELD.
- Unit 10: days 67 to 78 are sound only. Only days 79 to 82 can take light before the end-of-unit assessment, so the scope and sequence must fit the light part into those few days.
- Unit 12: days 113 to 117 come before its host opens.

Checked:
- frames.csv: 20 units, 480 days, 30 min, 5 a week, 96 weeks, year. The frame matches: 3 years x 32 weeks; 160 x 30 min = 80 h a year.
- Unit days: K 30+31+24+25+22+22 = 154; grade 1 24+22+20+19+24+23+22 = 154; grade 2 19+19+20+22+22+27+25 = 154. Each year has 6 check and respond days (K and grade 1: 86 to 88 and 136 to 138; grade 2: 81 to 83 and 133 to 135). Every unit's day and week range is contiguous and matches day/5 rounded up. Units over 25 days (1, 2, 19) each hold a mid-unit assessment; every unit has a two-day end-of-unit assessment and a respond day.
- All 33 rows are placed once (K: 10 in units 1 to 6; grade 1: 11 in units 7 to 13; grade 2: 12 in units 14 to 20). The 26 owned ids (12 K, 14 grade 1) sit in the right units. SI K-3 and the cluster 2-3 ids are marked as carried, with grade 3 as owner. Every code exists in wida-2020.txt.
- Seams: every assumes from K and grade 1 appears in the seams table, and the hands_on lists in the frame match the rows exactly. The grade 3 handoffs match the g3 rows' assumes and content (one hop).
- The models table matches each row's model_in and model_out.
- Host units, course days and weeks for all 12 core frames match calendar.csv and the core Units tables. This includes: ELA K stories from day 49 (ELA K days.csv); SS grade 2's two-accounts day on school day 107 and its year-end flood pair; math K's one-to-one check days 84 to 85; odd and even in math grade 2 unit 8; science grade 2 unit 3 opening on school day 45. Every ELA skill id sits in the unit the frame names.
- Core check weeks: K 14 to 17 and 29 to 32; grade 1 14, 15, 16, 19 and 29 to 32; grade 2 as listed (week 30 is a respond-only week). The ELD check weeks are free.
- Facts: EL Education 2017 edition is CC BY 4.0 and the 2025 edition CC BY-NC (BASE-TEXTS.md); Townsend's Aesop translation is from 1867. All the Spanish cognates and false friends are right, and the irregular past forms are right. The grade-level math and science content fits each grade (K comparisons up to 10, 1-LS1-2, grade 2 three-digit comparison up to 1,000).
- Sensitivity controls match the rows' teacher notes: work, parents and young, own-story prompts, arrival accounts, schools around the world; no student translates; no tool records voice.
- US spelling and no em dashes. `frame.py check`: 0 failures for this course before and after the fixes.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Course in brief, Units bullet (lines 13 to 15): now reads "ride inside the content unit whose key language use they share, except kindergarten SI Argue, which rides in unit 5 beside SS Inform, since no K content standard has an Argue id."
2. Course in brief, Days bullet (lines 23 to 25): now reads "each hold one mid-unit assessment day (a talk task heard one student at a time, about a minute each: about half the class that day, the rest during the next day's partner rehearsal)." Course-level checks, Weeks paragraph (line 269): now reads "the heard parts and the drawing go on day 86 and the talk tasks on day 87, any not heard finished during the respond day's paired rehearsal on day 88, so the one-to-one load starts two school days after math's."
3. Unit 10 (line 235): now reads "If later: light starts in science on school day 79 (week 16), so the unit's days 67 to 78 are sound only".
4. Unit 17 (line 242): now reads "Retrieval on day 2: grade 1's sound-and-light chain, its parent-and-young reports and its claims with reasons, since ELD-SC has no Argue id before 2-3."
`frame.py check`: 0 failures. Status flipped to PASS.


## Delta fix after the scope read (Claude final read)

1. **Unit 3 end days (kindergarten mid-year row).** Real fault: days.csv has unit 3's end-of-unit assessment on days 83 and 84 and its respond day on 85 (day 82 is Fluency). Line 251 now reads "Unit 3's end-of-unit record (days 83 and 84) is carried unscored", matching scope For the lead item 1.
2. **Kindergarten year-end weather item.** Real fault: unit 5's end task (days.csv day 133) has students "pick the picture", so "match the picture" broke the row's own rule that no task form from unit 5's last two weeks repeats. Line 252 now reads "a heard weather report on a new day (mark the weather it names on a blank chart strip)", the same as the scope (check table row and its item 3) and days.csv day 136.
3. **Fluency share (Day kinds).** Real fault: by the GLOSSARY definition, teaching days are Understanding, Fluency and Application (399 days), and Fluency is 118 of them (30 percent). Line 113 now reads "Fluency is a real share in K to 2 (about 30 percent of teaching days)", matching the scope (line 28 and its item 5).
4. **Stale C11 hold.** Real fault: the scope was written under Cory's 2026-11-26 call, so the frame no longer matches the record when it says the scope waits. Changes:
   - Line 399 (For the lead item 1) now reads: "This frame is written under Cory's 2026-11-25 call (DESK-ANSWERS, after-core frames), and the scope and sequence under his 2026-11-26 call ("do the rest of the scopes and sequences"); the unit plans, days and newcomer strand of all four ELD courses wait (COURSE-RUN stages 4 to 6) until C11 passes in the probe and guard units of two core subjects, one of them ELA. STANDARD section 6 still says the scope and sequence waits and wants the same update in place (if that is the call)."
   - Line 400 (item 2, proposed lens text) now reads: "The four band frames (Cory, 2026-11-25) and scopes and sequences (Cory, 2026-11-26) are written now; the unit plans and days wait until C11 is proven in the core courses (STANDARD.md section 6)."
   - Line 401 (item 3, proposed ADOPTION-BAR-SUBJECTS text) ends: "The scopes and sequences are written (Cory, 2026-11-26); the unit plans and days wait until C11 is proven in the core courses (STANDARD section 6)."

Not changed:
- STANDARD.md section 6 and docs/agents/lenses/eld.md are outside frame.md, so they are left for the lead. Frame For the lead items 1 and 2 now flag them.
- The grade 2 year-end row (line 256) still says "a written claim with its evidence". Scope item 3 swaps this for a claim with its drawing (MA Argue). That item was not on this brief's list, so it is left for the lead to accept.
- No progression row needed a change.
frame.py check: 0 failures. The frame still PASSES.

<!-- read-hashes {"frame:english-language-development-grades-k-to-2": {"docs/courses/english-language-development-grades-k-to-2/frame.md": "95d690e0d0125f9c"}} -->
