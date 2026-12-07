STATUS: PASS
Line: ss world-geography-and-ancient-civilizations-ii (trusted final read)

Read cold: docs/courses/world-geography-and-ancient-civilizations-ii/scope-and-sequence.md in full and every row of data/plans/world-geography-and-ancient-civilizations-ii/days.csv (scope columns only), against frame.md, the course's frames.csv and course-list.csv rows, all 29 grade 7 rows of data/progressions/social-studies.csv (no grade 7 exclusions), DEFAULTS.md, the social studies lens and the AGENTS.md read rules. Structure, unit spans, day counts, check placement, code coverage and ladder order all agree with the frame and progression. The read found four FIRM faults: three claims in the scope that the frame or the day arithmetic does not support (the frame said to differ when it does not; the look-back called four weeks after the action when it is five; days 56 and 57 said to count for the unit 5 comparison codes while day 61's own note scores only day 59), and a sensitivity control the scope claims for every faith and slavery day but four such days lacked. All four are fixed in the scope's home; verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:7, :101, :157 | FIRM | claim the source does not support | Line 7 calls the look-back placement "one change from the frame's own day ranges", but frame.md sets the same ranges (unit 8 87 to 100, unit 9 101 to 115, check 2 116 to 119, day 120, unit 10 121 to 133). Line 101 says "The frame's calendar shows 117 to 118"; frame.md and data/plans/calendar.csv both show check days 116 to 117. Line 157 says calendar.csv will follow days.csv later; it already does. | Line 7: "One placement the frame sets: unit 8 holds...". Line 101: "The frame sets these days: the look-back on day 120 moves check 2 one day earlier inside the same week." Line 157: "data/plans/calendar.csv shows the same days." |
| scope-and-sequence.md:83 | FIRM | wrong quantity | "The look-back is day 120, four weeks after the action": the action is day 94 (week 19) and day 120 is week 24, 26 school days, so five weeks. | "five weeks after the action (day 94)" |
| scope-and-sequence.md:53; days.csv day 61 goal | FIRM | scope and days.csv contradict each other | The scope and day 61's goal say the India and China comparisons of days 56 and 57 (first-teaching days) count for MA.7.T1b.2 and MA.7.T2b.2. Day 61's note says to score only the later day 59 independent responses, with 56 and 57 as practice. | Scope: "the India and China comparisons, practiced on days 56 and 57 and written independently on day 59, count for...". Day 61 goal: "the later India and China responses (day 59, after days 56 and 57 practice) count for MA.7.T1b.2 and MA.7.T2b.2" (the wording the unit plan already uses). |
| scope-and-sequence.md:5; days.csv days 16, 53, 96, 147 | FIRM | safety control claimed but not carried | Line 5 says the days with faith, caste or slavery content carry their own sensitivity note. Day 16 (the Buddha's teachings), day 53 (Buddhism and Shinto in Japan), day 96 (Sparta's helots) and day 147 (Christianity in the late empire) had an empty note. The frame's controls (faiths as their followers' account; helots and slavery named plainly, no role play) were not on those days. | Notes added. Day 16: "Taught as the Buddhist account, from its own texts; no student asked about family faith". Day 53: "Buddhism and Shinto described as their followers describe them; no student asked about family faith". Day 96: "Helots' subjection by force named plainly; no role play". Day 147: "Christianity taught as its followers' account and as history; no student asked about family faith". |
| scope-and-sequence.md:153 | SOFT | shorter path | The 150-day path folds day 146 into 145 and day 147 into 146, so day 145 would hold three days' content. It also folds day 119, which holds unit 10's readiness check, without saying where the check goes. The scope says the path is not yet shown to fit. | Accepted; the unit plans test it. |
| scope-and-sequence.md:35 (unit 3) | SOFT | omission | Unit 3 has no "Readiness:" line, though the other units have one. Nothing is assumed from two grades back. | Accepted. |
| days.csv day 114 | SOFT | precision | MA.7.T4b.7a to 7e are taught (105, 112) but only the parent MA.7.T4b.7 is listed as assessed. This matches the frame: each student researches one part and the class covers all five. | Accepted. |

Counts: 4 FIRM, 3 SOFT.

For the layer above: frame.md (informed action bullet) and the ss7-athenian-democracy progression row put the look-back "about four weeks later". The frame's own placement (action day 94, look-back day 120) is 26 school days, about five weeks. Only the wording is off, and nothing needs to move.

For the layers below:
- docs/courses/world-geography-and-ancient-civilizations-ii/s05.md line 232 (days table) quotes day 61's old goal ("the India and China comparisons (days 56 and 57) count..."). Its line 48 already has the new wording.
- The unit plans for units 2, 5, 8 and 12 should carry the new day notes on days 16, 53, 96 and 147.

Checked:
- Units: 12, in frame order with frame names. Day counts are 11, 14, 12, 14, 11, 11, 9, 15 (including day 120), 15, 13, 11, 12, which makes 148. With the 12 check and respond days, the total is 160. Days run 1 to 160 with no gaps. Stretch counts match. Kinds are Understanding, Application, Fluency, Check and Respond only.
- Weeks: week = (day - 1) // 5 + 1. Every unit's week span in the scope is right. Check 1 is days 63 to 66 (weeks 13 to 14), check 2 is days 116 to 119 (week 24) and check 3 is days 157 to 160 (week 32). These match calendar.csv. Each check's content matches the frame's "What it checks".
- Other subjects' checks: ELA 7 is on days 57 to 58, 109 to 110 and 157 to 158. Math 7 is on days 45, 119 and 158 to 159. Science 7 is on days 67 and 159. No two mid-year checks share a day, as the scope says. The cross-subject day ranges the scope gives (math 69 to 77 inside unit 5, days 69 to 91; percent 47 to 68; ELA units 3 and 4, days 61 to 86 and 87 to 108) match calendar.csv.
- Codes: all 29 progression skills are placed. Every owned code is taught before its assessment, and every code exists in ma-hss-2018.txt or c3-indicators.txt. No `~` partial codes are used. The lettered parts MA.7.T4b.3a to 3e and 7a to 7e are carried as the frame says. Literacy codes sit in the notes on the days the frame names (43, 81, 97, 105, 106, 107, 109, 142, 151).
- Readiness and retrieval: ss5-constitution is not used in grade 6, so it gets a readiness check (day 119, assess=readiness). ss3-money-saving is used in grade 6 day 78 (unit 6), so it opens as a retrieval task. Grade 6's Kush, faith rule (unit 7) and Silk Roads (unit 8) are confirmed in the grade 6 days and calendar.
- Every unit's first day carries its sensitivity flag.
- Facts checked: Qin 221 to 206 BCE; Han 206 BCE to 220 CE; untouchability outlawed in 1950; nearly 1.2 billion Hindus in 2020 (Pew); Buddhism in China about the 1st century CE and in Japan through Korea; Kamakura Pure Land and Zen; Maori arrival about 1300 CE and Wairau Bar; 15 degrees an hour; the West's end by 476 with the East lasting to 1453; Constantine; the 33 CE credit crisis; Thucydides; the Gracchi; maniples.
- sequence.py check: 0 failures (six Fluency notes only). frame.py check: 0 failures for this course.

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md lines 7, 101 and 157 now say the frame and calendar.csv set the day 120 placement and check 2 on days 116 to 117.
2. scope-and-sequence.md line 83 now says "five weeks after the action (day 94)".
3. scope-and-sequence.md line 53 and the day 61 goal in days.csv now count the day 59 independent responses, with days 56 and 57 as practice.
4. days.csv days 16, 53, 96 and 147 now have sensitivity notes (done with Python csv; the file round-trips byte for byte).

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines (the one existing failing line is a UK spelling in s06.md, from before this read). Result after fixes: PASS.

<!-- read-hashes {"ss:world-geography-and-ancient-civilizations-ii": {"docs/courses/world-geography-and-ancient-civilizations-ii/scope-and-sequence.md": "61efc26320086b00", "data/plans/world-geography-and-ancient-civilizations-ii/days.csv": "1d21c752602e65e9"}} -->
