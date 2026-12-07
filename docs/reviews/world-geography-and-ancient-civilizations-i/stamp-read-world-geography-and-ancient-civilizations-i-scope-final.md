STATUS: PASS
Line: ss world-geography-and-ancient-civilizations-i (trusted final read)

Read cold: docs/courses/world-geography-and-ancient-civilizations-i/scope-and-sequence.md in full and every row of data/plans/world-geography-and-ancient-civilizations-i/days.csv (scope columns only), judged against frame.md, the course's frames.csv and course-list.csv rows, the 29 grade 6 rows of data/progressions/social-studies.csv (none excluded at grade 6), the social studies lens, DEFAULTS.md, AGENTS.md's read rules and the named standards files. Structure, day spans, weeks, unit order, owned codes, assessments, checks and nearly all facts hold. The read found five FIRM faults, all small and all in days.csv notes or goals: two grade 5 retrievals the scope's own rule and a progression row require but that were never placed, a frame sensitivity control for unit 8 not carried, one unit 7 goal stating scripture's account as plain history, and one assessment row whose goal and note contradict each other. All five are fixed. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 35 (and scope-and-sequence.md:37) | FIRM | ladder gap / progression not carried | ss6-mena-settlement says "Retrieve the grade 5 routine of weighing options and predicting an outcome before choosing the class step" (ss5-informed-action, used the year before); the scope's own rule makes that a retrieval task inside a day, and no day placed it | Day 35 note: "Retrieval task on ss5-informed-action (weigh options and predict an outcome before choosing the step)"; scope line 37 names it |
| days.csv day 30 (and scope-and-sequence.md:37) | FIRM | ladder gap | ss6-mena-settlement assumes ss5-colonial-regions (grade 5, the year before); the scope's rule needs a retrieval task inside a day; none was placed anywhere | Day 30 note adds "Retrieval task on ss5-colonial-regions (how climate and land shape ways of life)"; scope line 37 names it |
| days.csv day 105 | FIRM | frame safety control not carried | Frame unit 8 places a control on days 105 to 111: Jewish, Christian and Muslim contributions attributed accurately and shown with their internal diversity, using unit 7's community sources first. Neither days.csv nor the scope carried it (day 108 has only the "significance, never religious truth" line) | Day 105 note adds: "Jewish, Christian and Muslim contributions (days 105 to 111) attributed accurately and shown with their internal diversity, from unit 7's community sources first" |
| days.csv day 87 | FIRM | sensitivity control / claim the source does not support | The goal stated the united kingdom of Saul, David and Solomon as plain fact. The frame says "each scripture named as its followers' account", ss6-ancient-israel and MA.6.T3e.3b frame it as "the Hebrew Bible's account", and the scope (line 79) says so too | Goal now opens "The Hebrew Bible's account of the kingdom of Saul, David (who made Jerusalem its capital) and Solomon, beside what archaeology shows; the first temple, ..." |
| days.csv day 130 | FIRM | days.csv contradicts itself | The goal counted "the student's keyed map and graph (day 121)"; the note says to count only the new map and graph from day 122 (revised day 123), and that day 121's map and graph do not count | Goal: "the student's independent keyed map and graph (made on day 122, revised on day 123) counted"; note's "named in the goal" dropped |
| days.csv day 76 | SOFT | spelling | "harbours" (UK); it is the gate's one standing baseline lint line | "harbors" (not applied; not a line under edit) |
| scope-and-sequence.md:92 | SOFT | precision | "in the week of ELA's and math's checks": ELA's check (days 109 to 110) is week 22, math's (day 118) week 24, and day 112 is week 23, between them | "in the weeks between ELA's and math's checks" |
| scope-and-sequence.md:35 | SOFT | precision | Look-back "about three and a half weeks after the share day": day 36 to day 55 is 19 school days, about four weeks (the frame's figure) | "about four weeks" |
| days.csv days 109, 110, 121, 135 | SOFT | punctuation | Notes run two sentences together with no period (for example "settlement layer The construction draft") | add the period |
| days.csv day 40 (and 119, 144) | SOFT | kind | Fluency on the first day for MA.6.T3b.2 (sequence.py note); 119 and 144 are honest practice of unit 3's map skill in a new region | Day 40 could be Understanding |
| days.csv units 3 | SOFT | base | Frame lists Oak key stage 3 geography Middle East as a possible partial base for unit 3; no unit 3 day names it (other units' partial bases are noted) | Add "Partial base: Oak key stage 3 geography Middle East unit" to day 26 note |

Counts: 5 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: s03.md, s07.md, s08.md and s09.md (and their sections) should pick up the changed notes and goals on days 30, 35, 87, 105 and 130 where they restate them. That covers the two retrieval tasks, the day 87 "Hebrew Bible's account" framing, the unit 8 faith-contribution control, and day 130 counting the day 122 to 123 map rather than day 121's. Not opened to check.

Checked:
- Units: 11, in the frame's order and with its names. Counts are 10, 15, 14 (13 plus day 55), 16, 15, 10, 15, 14, 14, 11 and 14, which makes 148 unit days. Add 12 check and respond days (71 to 74, 114 to 117, 157 to 160) for 160 in all, matching frames.csv (160 days, 50 minutes, 5 a week, 32 weeks).
- Weeks by (day - 1) // 5 + 1: every header is right, including day 55 in week 11, check 1 in week 15, check 2 on days 114 to 115 in week 23 with respond days in weeks 23 to 24, and check 3 in week 32.
- Look-back: day 55 sits just before unit 5 (day 56), as the frame sets. The action cycle is 3 days plus 1, the frame's "about 4".
- Each unit's arc in the scope matches days.csv day by day. Every unit ends with an end-of-unit assessment and one respond day; no unit is over 25 days.
- Owned codes: all 67 Massachusetts grade 6 codes are placed and assessed. MA.6.T2.6a to 6g are taught on days 19 to 20. Every code in days.csv exists in ma-hss-2018.txt or c3-indicators.txt. Literacy codes appear only in notes. Unit 7 claims no C3 code, as the frame says.
- Teaching order: every assessed code is taught before its assessment day, and the shorter-path fold list keeps every code (8 days plus 117 and 160, which makes 150).
- Retrievals: ss4-exploration (day 4), ss4-first-peoples-evidence (day 11), ss5-civil-rights-research (day 2), ss5-revolution-causes (day 3), ss5-republic-growth (day 26), ss5-new-england-industry (day 41) and ss3-money-saving (day 78, as the frame now says). ss5-sourcing-corroboration is in use from day 1.
- Course-level checks: the other grade 6 courses' days.csv put ELA's checks on days 59 to 60 and 109 to 110, math's on day 80 and 118, and science's on day 90, so no mid-year check day is shared. The leans' unit spans match those files (ELA units 2, 3 and 4 on days 33 to 58, 63 to 86 and 87 to 108; math unit 7 on days 120 to 141; science units 3 and 4 on days 52 to 89 and 92 to 115).
- Facts: Jebel Irhoud is about 300,000 years old (redated 2017). Paleolithic dates and 2 BCE to 2 CE being 3 years are right. The Nile flows north, with the first cataract at Aswan. Kandake queens, the 25th dynasty and Meroitic (readable signs, language largely unknown) are right. The Phoenician alphabet had about 22 consonant letters, and Lydian coins date to about 600 BCE. Muhammad lived 570 to about 632, the hijra was in 622, and the second temple fell in 70 CE. Axum turned to Christianity in the 300s. The Maya books burned by Spanish clergy and the Taino, who did not vanish, are named correctly. Hammurabi's laws cover canals, loans and building collapse.
- Safety controls carried: no role play; slavery named plainly in units 4, 5, 6 and 9; no student states a belief on human origins; no images of Muhammad; no family water or energy data; Indigenous peoples in the present tense; paper path for the electronic map; a sensitivity flag in each unit's notes.
- sequence.py check: 0 failures, before and after. frame.py check: 0 failures for this course.

Not checked: unit plans, section plans, days, items.

The read found 5 FIRM. Fixed in the scope and re-checked:
1. days.csv day 30 note: ss5-colonial-regions retrieval task added.
2. days.csv day 35 note: ss5-informed-action retrieval task added. scope-and-sequence.md line 37 now names both retrievals.
3. days.csv day 105 note: the frame's unit 8 faith-contribution control (days 105 to 111) added.
4. days.csv day 87 goal: framed as "The Hebrew Bible's account of the kingdom ..., beside what archaeology shows".
5. days.csv day 130 goal and note: now count the independent map and graph from days 122 to 123, matching the note.
Edits were made with Python's csv module, and only those five rows changed; no other row was re-flowed.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines (the one standing line is the baseline UK-spelling lint). Result after fixes: PASS.

<!-- read-hashes {"ss:world-geography-and-ancient-civilizations-i": {"docs/courses/world-geography-and-ancient-civilizations-i/scope-and-sequence.md": "0a739e34e7f568ea", "data/plans/world-geography-and-ancient-civilizations-i/days.csv": "f932feefc3bad307"}} -->
