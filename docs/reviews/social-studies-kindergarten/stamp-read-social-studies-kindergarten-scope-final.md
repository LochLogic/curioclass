STATUS: PASS
Line: ss social-studies-kindergarten (trusted final read)

Read cold: docs/courses/social-studies-kindergarten/scope-and-sequence.md in full and every row of data/plans/social-studies-kindergarten/days.csv (scope columns only), against frame.md, the course's frames.csv and course-list.csv rows, the 19 grade:K rows of data/progressions/social-studies.csv (none excluded at K), DEFAULTS.md, the social studies lens, the AGENTS.md read rules and the named MA 2018 and C3 codes. Units, day spans, checks, respond days, minutes, sessions and safety controls agree with the frame; every owned row is taught and assessed in its unit; standard codes exist and are used correctly. Five FIRM faults were found, all contradictions or wrong quantities inside the scope's home, and all five are fixed. The verdict after fixes is PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 1 | FIRM | contradiction with frame and scope | assess `readiness`, but the frame and scope line 19 say kindergarten has no earlier grade, so no unit opens with a readiness check | assess set to blank |
| scope-and-sequence.md:114 | FIRM | scope vs days.csv | Day 44 in days.csv adds a Juneteenth picture card (with a sensitivity flag). The scope names only Independence Day and Memorial Day as cards | "Independence Day, Memorial Day and Juneteenth join as picture cards"; line 126 sensitivity list adds "the Juneteenth card" |
| scope-and-sequence.md:82 | FIRM | scope vs days.csv | The unit 3 assessment counts "each child's day 28 location work" and "the maps and models of days 25 and 26". days.csv days 25, 26, 28 and 29 make day 28 location work and the first products practice, and score only the revised model and graph (day 26) and the redrawn map (day 28) | "with the revised model and graph of day 26 and the redrawn map of day 28 (day 28 location work is practice)" |
| scope-and-sequence.md:96 | FIRM | scope vs days.csv | The picture-strip timeline is placed on "(days 34 to 36)" in the same sentence that puts sequence words on day 34 and time words on day 35. days.csv introduces the timeline model on day 36 | "(day 36)" |
| scope-and-sequence.md:11-12 | FIRM | wrong quantity | "32 lessons in weeks 1 to 14": school days 1 to 70 hold days 1 to 29 plus 41 and 42, which is 31 (day 30 is school day 71, week 15). "A little under two (26 lessons in weeks 17 to 29)": 26 over 13 weeks is exactly two | "31 lessons in weeks 1 to 14", "about two (26 lessons in weeks 17 to 29)" |
| scope-and-sequence.md:164 | SOFT (fixed, as a false claim in one line) | unsupported claim | The shorter path said each folded lesson's codes "are taught on another lesson too". This is false for 7 (D2.Civ.10), 28 (MA.K.T2.4) and 46 (MA.K.T1.4b), although the work moves with each fold | "and the work moves with them, so each code or skill they carry is still taught" |
| scope-and-sequence.md:120 | SOFT | precision | "observation task over days 45 to 50", but the days.csv notes make days 45 to 48 first-teaching practice and count only the revised explanations of days 48 and 49 | accepted |
| days.csv days 15-16 | SOFT | precision | Day 16 revisits "the rule made and followed on day 15", but day 15's goal names only fair and caring characters. The read-aloud does carry the rule (u02-3), so this is not false | accepted. The `shows` field quotes the phrase |
| days.csv days 24-29 | SOFT | precision | D2.Geo.2's "connections that shape" places (the path bends around the pond) is in the unit plan but not named in any goal | accepted |
| days.csv notes, many days | SOFT | style | The revision and scoring sentences appended to notes have missing periods ("response on day 10 First-teaching ...") and read as day-layer text | accepted (recurring) |

Counts: 5 FIRM, 5 SOFT.

For the layer above: none.
For the layers below:
- s01.md and u01-1 plan a twelve-minute readiness check on day 1. The frame and scope have none, and days.csv day 1 no longer marks one.
- s05/u05-1 Juneteenth card: now matches the scope. No change is needed below.
- s02 and days.csv day 15: the day 15 goal could name the read-aloud's rule made and followed, so that day 16's revisit has an anchor.

Checked:
- Units: 6, in the frame's order and names. Days 10, 9, 11, 7, 11 and 10 total 58. Plus 4 check days and 2 respond days, that is 64 = frames.csv. 20 to 30 minutes, 2 a week, 30 weeks.
- The unit 5 block, days 44 to 51, is 8 days, matching the frame.
- Each unit's observation task is followed by one respond day. Course checks: 31 and 32, respond 33, then 62 and 63, respond 64.
- school_day is 5 per week. Holidays: 34, 58 and 94 fall in weeks 7, 12 and 19, between days 14/15, 24/25 and 38/39 as stated. Checks: 73 and 75 in week 15, respond 78 in week 16, 146 to 150 in week 30. Unit week ranges are 1-5, 5-9, 10-15, 17-20, 21-24 and 25-29.
- All 19 grade:K rows are taught and assessed in their frame unit. Every owned code is on its unit's observation day. MA.K.T1.4a to d are on days 45 to 47 and 50. MA.K.T3.3a and b are on days 34 to 36 and 39. No other grade's row is claimed. No `assumes` at K. No `~` codes.
- Every code exists in ma-hss-2018.txt or c3-indicators.txt.
- Facts:
  - 1777 flag resolution (13 stripes); 1818 Flag Act (a star per state); Great Seal 1782 with the bald eagle, a bird found only in North America.
  - "The Star-Spangled Banner": written 1814, made the anthem by law in 1931.
  - West Virginia State Board of Education v. Barnette, 1943.
  - Veterans Day (Nov 11) and Thanksgiving (Nov 22 to 28) never share a week.
  - The 1621 harvest meal and the Wampanoag nations today, as in the progression row.
- Safety controls carried from the frame and rows:
  - school address only, own-state method;
  - home jobs as examples only;
  - no family photographs;
  - a Pledge opt-out;
  - no costume play;
  - traditions described, never practiced;
  - money examples kept away from what a family can afford, with tokens only;
  - informed action is the class's choice, with the plant vote as warm-up only.
- Shorter path: 64 - 10 = 54.
- sequence.py check social-studies-kindergarten: 0 failures. frame.py check: social-studies-kindergarten 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 5 FIRM. Fixed in the scope and re-checked:
1. days.csv day 1: assess `readiness` set to blank (edited with the csv module; the round trip was byte-identical apart from that field).
2. scope-and-sequence.md:114 and 126: the Juneteenth card is named on day 44 and in the sensitivity list.
3. scope-and-sequence.md:82: the unit 3 evidence now matches days.csv (revised products scored, day 28 location work practice).
4. scope-and-sequence.md:96: the timeline is placed on day 36.
5. scope-and-sequence.md:11-12: the lesson counts are corrected (31 in weeks 1 to 14; about two a week after).
SOFT fixes applied: scope-and-sequence.md:164, the shorter-path claim. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:social-studies-kindergarten": {"docs/courses/social-studies-kindergarten/scope-and-sequence.md": "736a715ea93f4d5f", "data/plans/social-studies-kindergarten/days.csv": "475e76bb28d39c4e"}} -->
