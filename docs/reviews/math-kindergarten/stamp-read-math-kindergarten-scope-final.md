STATUS: PASS
Line: ss math-kindergarten (trusted final read)

I read all of docs/courses/math-kindergarten/scope-and-sequence.md and every scope column of all 160 rows of data/plans/math-kindergarten/days.csv. I judged them against frame.md, the frames.csv and course-list.csv rows, the 20 grade K rows of data/progressions/math.csv, DEFAULTS.md and the AGENTS.md read rules. The scope agrees with the frame on unit count, order, names, spans, day counts, check, respond and review days, totals, safety controls and the source-map tallies. The read found three FIRM faults. One was a sequence.py failure: unit 2 had no mid-unit marker. One was a contradiction about day 153 minutes. One was a false claim in the shorter-path table that three fold-in days carry no assessment. All three are fixed in the scope's home, so the read passes. One caveat: the gate now shows 1 new failing finding in s02.md, the unit-plan layer below (see "For the layers below").

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 36 (unit 2) | FIRM | contradicts frame / sequence.py FAIL | Unit 2 has 26 days and the frame requires a mid-unit assessment. The scope closes it on day 36, but no unit 2 row had `assess = mid`, so sequence.py failed ("26 days and no mid-unit assessment"). | Day 36 `assess` changed from `observe` to `mid`. |
| scope-and-sequence.md:112 (year-end checks) | FIRM | scope vs days.csv contradiction; cannot run in its minutes | The scope gives day 153 as "six groups of five at four minutes per group, twenty-four minutes". Day 153 in days.csv gives eight minutes per group, 48 minutes in all, for two 45-second asks per child. Five children times two 45-second individual asks is 7.5 minutes, so four minutes per group cannot run. | Now reads "at eight minutes per group (two 45-second asks per child plus transitions), forty-eight minutes for thirty children." |
| scope-and-sequence.md:128-133 (shorter path) | FIRM | false claim | The table says "All fold-in days are outside observation windows and carry no assessment". Day 39 (`observe`, inside the days 34 to 39 mid-unit roster) and day 49 (`observe`, inside the F1 position roster on days 47 to 56) break that. So does day 137, which spends five funded minutes hearing pending unit 7 names and is the first day teaching ones beyond twenty. | Rows 39→38, 49→48 and 137→138 replaced with unassessed pairs 29→28, 73→72 and 107→106, each with the work it keeps. Ten folds and 600 minutes are unchanged. |
| days.csv day 106 | SOFT | kind | sequence.py note: day 106 is the first K.CC.A.2 day and is labeled Fluency. The scope says the count-on routine was prepared orally in unit 4, so practice is defensible. | none |
| days.csv day 147 | SOFT | kind | sequence.py note: day 147 is the first K.OA.A.5 day and is labeled Fluency. Spaced within-five games run from day 71, so this is defensible. | none |
| days.csv days 34, 36 to 40, 43 | SOFT | provenance | Notes leave out "Base K.2.16" to "K.2.22", although source-map.csv places them correctly. | none |
| days.csv units 5 and 6 safety | SOFT | safety wording | The frame's "supervise at a table, towers low" is not restated. The pieces are paper stand-ins (paper strips for cube towers), and supervision and no-mouthing are present. | none |
| scope-and-sequence.md unit 7 major-work line | SOFT | precision | The upper bound credits eight later days at 10 minutes. The lower bound uses five-minute warm-ups, and the extra five minutes are not explained. Both ends clear 75 percent. | none |
| scope-and-sequence.md (several) | SOFT | style | UK spellings "neighbour" and "practising". | none |

Counts: 3 FIRM, 6 SOFT.

For the layer above: none.

For the layers below:
- docs/courses/math-kindergarten/s02.md: its assessment table already keys the mid-unit block to day 36 (K.CC.B.4b, K.CC.B.5, K.CC.A.3). Now that day 36 is `mid`, unitplan.py also wants day 36 rows for K.CC.B.4c and K.CC.C.7. Those are taught on day 36 as formative new teaching and are not part of the mid-unit sample. s02 should add rows marking them as not sampled, or say where they are sampled (F1 and F3 on days 40 to 44). This is the 1 new failing gate finding.
- The notes for days 34, 36 to 40 and 43 could carry their base K.2.16 to K.2.22 labels for the day credits.

Checked:
- Days run 1 to 160 with no gaps. Unit spans are 1-18, 19-44, 45-63, 64-83, 87-103, 104-119, 120-134 and 135-151. Course-level days are 84-86 and 152-160, which makes 148 unit days and 12 course-level days. Unit 8's 17 + 5 = 22. All kinds are valid; `school_day` and `tools` are blank, as the scope states.
- Weeks: every unit and check week matches 5 days a week (for example, day 83 is in week 17, day 103 in week 21, day 151 in week 31, days 156 to 160 in week 32).
- Source map: 17+22+14+2 (K.7.8, K.7.9)+18+15+13+14+21 = 136 base lessons retained, K.3.15 cut, 10 added, 7 unit assessment days, base order held.
- Major-work table: each unit row recomputed (936; 1234 and 1225; 643 and 108.5; 1015 and 995; 886.25; 805; 555 and 160 to 312; 800 and 758; 300). Totals are 7174.25 and 6023.75 to 6175.75, which is 84.0 to 86.1 percent. The figures 7329.25 = 7174.25 + 155 and 34 and 35 minutes on days 41 and 42 also check out.
- Rosters: unit 1, 3 × 8 at 3.5 minutes + 6 at 3.5 = 105 minutes. Unit 2 mid-unit, 5 × 4 minutes daily over 6 days. Unit 3, 180 position cells and 150 shape-name cells. Unit 5, 2.25 minutes × 5, 10 and 15. Unit 6, 3 minutes × 8, 8, 8 and 6. Unit 7, 180 cells, then 6, 8, 8 and 8 children at 2.5 minutes. Unit 8, 10 × 3 = 30 and 10 × 3.25 = 32.5 of 35. Day 153 is now 6 × 8 = 48.
- Stagger: ELA checks are on days 77-78 and 158-159, so the gaps are 84 - 78 = 6 and 158 - 153 = 5. These cross-subject school days were confirmed from the other K courses' days.csv: ELA unit 1 on days 1-34, science 3-21, 23-44, 46-64, 73 and 100, social studies map unit 47-71.
- Every grade K progression row is placed and assessed in its owned unit. K.CC.A.3 and K.CC.B.5 start in unit 2 and are completed in unit 6. K.G.A.1, K.G.A.2 and K.G.B.4 start in unit 3 and are completed in unit 7. K.OA.A.2 continues to day 103. No code from another grade is claimed, and no `~` codes appear in days.csv. Every assessed code is taught before or on its assessed day.
- Safety: the pouring controls on day 56 match the frame and row (room-temperature water, unbreakable cups, tray, towel, child stays dry). So do no fingerprints on day 118 (crayon marks), no family materials in unit 7, no hundred chart, and no timer.
- Script runs: sequence.py check was 1 failure before and 0 failures after (2 notes, days 106 and 147). frame.py check gives 0 failures for math-kindergarten (2 notes).

Not checked: unit plans, section plans, days, items.

The read found 3 FIRM. Fixed in the scope and re-checked:
1. data/plans/math-kindergarten/days.csv day 36: `assess` changed from observe to mid (edited with the csv module; the file round-trips byte-identical apart from this cell).
2. scope-and-sequence.md year-end paragraph: day 153 now reads eight minutes per group and forty-eight minutes, matching days.csv.
3. scope-and-sequence.md shorter-path table: fold-in days 39, 49 and 137 replaced with 29 (into 28), 73 (into 72) and 107 (into 106). Every fold-in day is now unassessed and outside observation windows.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures. Gate: 1 new failing finding, in s02.md (unit-plan layer): "assessment day 36: no item for K.CC.B.4c / K.CC.C.7". This is the lower layer's disagreement with the new `mid` value. Plan-layer failing lines fell from 64 to 63. Result after fixes: PASS for the scope layer. The lead should note that the gate is not 0-new until s02.md adds the two day-36 rows.

Final message to the lead: PASS, 3 FIRM (all fixed), 6 SOFT. Changed data/plans/math-kindergarten/days.csv (day 36 assess set to mid, clearing the sequence.py failure). Changed docs/courses/math-kindergarten/scope-and-sequence.md (day 153 now eight minutes per group and 48 in all; shorter-path fold-ins 39, 49 and 137 replaced with 29, 73 and 107). sequence.py: 0 failures. Gate: 1 new failing finding, in s02.md (unit layer), which needs day-36 rows for the formative K.CC.B.4c and K.CC.C.7. Setting any unit 2 day to mid triggers a unitplan line, and day 36 is the one s02 already uses. Revert that one cell if 0-new is mandatory, but sequence.py then fails again.

Lead fix for the layer below (2026-12-06): marking day 36 mid made the unit plan check ask for items for K.CC.B.4c and K.CC.C.7, which day 36 first teaches. docs/courses/math-kindergarten/s02.md now carries two day 36 rows saying they are not sampled at mid-unit and are assessed on day 44 (which holds both codes). The unit 2 plan waits for its re-read. Gate: 0 new failing lines.

<!-- read-hashes {"ss:math-kindergarten": {"docs/courses/math-kindergarten/scope-and-sequence.md": "33612e262b8c0520", "data/plans/math-kindergarten/days.csv": "7b7d96d37f669369"}} -->
