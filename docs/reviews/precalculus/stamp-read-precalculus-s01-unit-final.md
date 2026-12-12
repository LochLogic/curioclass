STATUS: PASS
Line: unit precalculus 01

I read docs/courses/precalculus/s01.md in full along with its facts (plan_facts.py), and checked it against the frame (the unit 1 row, Seams, models carried, source map, Readiness after a gap, Grade 12 calendar), the scope's Unit 1 section, the minutes line and check 1, the days.csv rows for days 1 to 16, the progression rows pc-function-analysis, pc-composition and pc-inverse-functions with their assumes, and the standards lines. The day span, sections, kinds (10 Understanding, 3 Application, 1 Fluency, 1 Check, 1 Respond), codes, the day 15 end and day 16 respond, the retrieval-only field 4 (days 1, 2, 6 and 10, as the scope places them), the practices (MP6 day 2, MP7 day 9), the language goals, the extensions (day 8 chain, day 11 inverse with y = x), the day 8 sensitivity line and the tools all match the layers above. The day list matches days.csv word for word. I re-solved every key and retrieval prompt, and all are correct. The minutes add up (day 1 = 50, sitting 5 + 2 + 40 + 3 = 50 with items summing to 40, respond = 50), and so do the minutes on earlier courses (25 + 50 + 5 + 5 = 85). The ISA values (288.15, 284.90 and 281.65 K at 0, 500 and 1,000 m) are right. Verdict as found: no FIRM, so PASS. The SOFTs below are mostly about item design.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/precalculus/s01.md:55 | SOFT | item gives away | Item 2 has three cases for three named families, so it can be passed by elimination. The description "a smooth wave repeating ... peaks and troughs" also names the sinusoid. | Describe the third case without "wave" (for example "a quantity that is highest every 12 hours and lowest halfway between") and offer four family names, one of them unused. |
| docs/courses/precalculus/s01.md:57 | SOFT | one ask | Item 4 puts two asks in one item: build a composite table, and read a composite from graphs. | Split it into 4a (tables) and 4b (graphs) and keep the 4 minutes. |
| docs/courses/precalculus/s01.md:62 | SOFT | stem gives part away; key placement | The stem of item 9 says which branch to keep ("the entire rising branch including its turn"), so the branch choice that F-BF.B.4d asks for is given. The row's key cell also has no key; the key sits only in the "Meets" sample. | Ask for "a largest domain containing x = 0 on which q is invertible". Add the key "[−6,∞); q⁻¹(y) = −6 + √(y + 7), y ≥ −7" to the row. |
| docs/courses/precalculus/s01.md:87 | SOFT | exit not a transfer | The day 12 exit ("restrict squaring to its rising side ... give the inverse") is the day's own worked case. DEFAULTS asks for a new case. | Make the exit a shifted square such as (x − 3)² + 2 on its rising side. |
| docs/courses/precalculus/s01.md:86 | SOFT | one ask | The day 11 exit has two asks: read inverse values, and draw a function with its inverse and y = x. | Keep the reading as the exit and move the drawing into practice (or the reverse). |
| docs/courses/precalculus/s01.md:113 | SOFT | marking load | Teacher marking of every paper (90 minutes) replaces field 7's standard step, in which students self-mark the short items against the key. That is heavy for a teacher with no prep time. | Students self-mark keyed items 1, 3, 4, 5, 7 and 8 against the key at the start of day 16. The teacher reads items 2, 6 and 9 after class. |
| docs/courses/precalculus/s01.md:125 | SOFT | field 8 form | The tool verdicts link to data/instruments.csv, not to a course TOOL-ASKS.md (rule 10). The ideal instrument is not named before the verdict. | Name the ideal instrument in one clause and link docs/courses/precalculus/TOOL-ASKS.md once it exists. |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none
For the layers below:
- Tooling (plan_facts.py), not this plan: the rendered field 2 says "CUR-PC.1: no own-word line in the standards file; code not found", but data/standards/curio-math-electives.txt line 6 has it. The rendered field 10 calls the base text "Illustrative Mathematics K-12 (CC BY 4.0)"; the frame names OpenStax Precalculus 1st edition.
- No unit 1 section plans (u01-*.md) exist yet, so there is nothing to compare.

Checked:
- Header: days 1 to 16, weeks 1 to 4, sections and their days, weight, and day kinds counted against days.csv.
- Field 2 against the frame row, scope and progression limits: interval notation is the one new tool, end behavior stays in words and arrows, three composed functions are shown once, rational inverses stay linear over linear, and trigonometric inverses wait for unit 4. The model is tied on day 1 and withdrawn on days 9 and 14.
- Field 3: the progression is cited, and handoffs are marked strong or weak. The come-back days (34, 60, 153 and 154) were checked against days.csv.
- Field 4: retrieval only, matching the frame's "Start-of-year check: none needed". All four prompts were re-solved.
- Field 5: all nine keys re-solved (17 − x²; √(2x − 14) on [7,∞) at 15 is 4; table (6,29), (8,31); c(−3) = 3, d(3) = 6; 29² = 841 cm²; the cube-root pair; m⁻¹(25) = 13, n⁻¹(4) = −5; q⁻¹). Each part of 4b, 4c and 4d has its own item. The teacher-judged items 2, 6 and 9 have look-fors and two samples. The minutes fit.
- Field 6: one misconception per letter, and wrong answers filed under matching letters.
- Field 7: 50 minutes and grouping. Field 8: tools, days, paper path and cost against days.csv and the frame. Field 9 present in English and Spanish.
- Field 10: sources named, the OpenStax 1st edition credit line, and the ISA arithmetic (lapse rate 6.5 K/km).
- unitplan.py check precalculus: PASS on s01.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:precalculus:1": {"docs/courses/precalculus/s01.md": "5dd1082dcfb0195b"}} -->
