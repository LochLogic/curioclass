STATUS: FAIL
Line: unit career-exploration-grades-6-to-8 4

I read s04.md in full along with its plan_facts view. I checked it against the unit 4 row of the frame (including the shorter path, safety, sensitivity and tools), the scope and sequence unit 4 section, its two shorter-path bullets (66 and 86 sessions), the days.csv rows for days 47 to 58, APPROACH.md, STANDARD.md, the lens and UNIT-PLAN.md. Days, kinds, codes, the readiness check on day 47 with the reteach on day 49, retrieval days, closing days, the seed-tray safety step, the Resource Extraction swap and the views rule all agree with the layers above, and every key recomputes. As found, there were two FIRMs, both places where the plan contradicts the layers above. First, the header said the course meets "about 2 a week", but the frame says three sessions a week. Second, field 8 said "Tools: None" while the frame and days.csv day 55 name an outlook figure reader on the shared screen, and the same field then used that reader. Both were fixed. Facts fetched: the BLS 2025 to 2035 table gives agricultural technicians +5.4%; the JOLTS June 2019 and June 2020 mining and logging hires are 21,000 and 11,000; the root crop guide's radish and beet spacing, maturity and North Florida October dates match.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:3 | FIRM | contradicts frame | "the course meets about 2 a week". The frame and line 4 say three 45-minute sessions a week (11 days across 5 partial weeks) | "about 3 a week" (done) |
| s04.md:157 | FIRM | contradicts frame and days.csv, and itself | "Tools: None", yet day 55 uses the frame's outlook figure reader on the shared screen | "Tools. Outlook figure reader (light): day 55, federal outlook figures in two views on the shared screen, to show why. Printed views are the full paper path." (done) |
| s04.md:176 | SOFT | source year | The fetched guide's DOI reads 2023 (edis-cv300-2023), but the plan calls it the 2025 guide | Confirm the revision date on the publication page, or say 2023 |
| s04.md:174 | SOFT | facts | The line-worker figures ($95,320, +10.3%), crop farmworkers (-2.4%) and power plant operators (-5.1%) were not reached in the fetched part of the table | Recheck them in the table when the data sheet is built |
| s04.md:144 | SOFT | time | Day 57 gives 16 minutes for five written prompts plus two short sub-answers (about 2 to 3 minutes each), which is tight | Move one minute from set-up, or make item 4 a one-line answer |
| s04.md:87 | SOFT | item | Item 1 uses radishes again, the same crop as the field task's sample piece (line 100), though with new dates and counts | Use another quick crop from the guide if one fits |
| s04.md:96 | SOFT | item | Item 5's stem names the condition (oil demand fell), so CD5.K2's naming part is given | Give a dated condition line among two, and the student picks one |

Counts: 2 FIRM, 5 SOFT.

For the layer above: generator note: scripts/unit_skeleton.py line 1735 computes "meets about N a week" as round(unit days / weeks spanned). For a unit that starts or ends mid-week this rounds down (11/5 gives 2). Suggested change: use the frame's sessions per week, or use school-day weeks (days / (school days / 5)). Also, days.csv day 52 says SEL unit 14 runs on "school days 28 to 53", but the frame's cross-subject row says "43 to 53". This lies between the layers above. Suggest the owner align the two.
For the layers below: none found (section plans not opened).

Checked:
- Day list against days.csv (unitplan.py), kinds 6/3/1/1, codes, assess days, and retrieves for days 49 to 56
- Readiness on day 47 per frame and scope, two APPROACH items, reteach on day 49 is 3+3+4 = 10
- Short paths against the frame and scope. Day 48: 3+13+8+13+5+3 = 45. Day 51: 3+13+6+9+10+4 = 45. Day 53: 4+5+20+5+6+5 = 45. Day 50 (short): 2+10+6+22+5 = 45. Day 50 (tray): 4+6+22+8+5 = 45. Day 56: 5+10+8+15+7 = 45. Day 57: 3+4+12+16+5+5 = 45. Day 58: 5+15+10+5+10 = 45
- Keys: items 1 to 3, the P1 samples (Feb 1 + 30 days = March 3, 2026; $54; 60 kWh; $10.80), the retrieval keys
- Feedback and revision before scoring. The practice 6 attachment. Each judged item has look-fors and two samples
- APPROACH fields: the four field 6 errors, a bilingual family note with the swap, sources with read status, the no-study line
- Sensitivity: invented movers only, Resource Extraction with no verdict and a swap, views not graded, disabled workers (Sam). Safety: the frame's seed-tray controls
- Web: projections table (2 parts), JOLTS release, root crop guide

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s04.md line 3: "about 2 a week" changed to "about 3 a week".
2. s04.md line 157: "Tools: None." replaced with the outlook figure reader (light), its day, job and paper path. Wording trimmed to stay under the 1,600-word cap.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:4": {"docs/courses/career-exploration-grades-6-to-8/s04.md": "c2ac6f28ddebea07"}} -->
