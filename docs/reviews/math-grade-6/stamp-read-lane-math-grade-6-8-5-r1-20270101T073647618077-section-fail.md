STATUS: FAIL
Line: section math-grade-6 8.5

## Reader: clock (its own verdict: fail)

I read the complete section plan, opener, feedback form, both display sheets and all 18 folded retries against the unit plan, course timing rules, relevant CSV rows and the three day pages. Four timing and one-adult faults stand. The shortened schedules cut protected assessment or response minutes, the diagnostic scan exceeds its block, several independent repair routes run out of work, and the final marking budget cannot cover the required record.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-5.md:101–108,130–135,153–161` | FIRM | timing | `scope-and-sequence.md:139–143` requires the full 45-minute assessment or response core on the shorter path. All three plans retain five opening minutes and cut five core minutes. Day 155 leaves 14 + 21 = 35 investigation minutes against the required 40. Day 156 leaves 40 instead of 40 + 5 diagnostic minutes. Day 157 leaves 5 + 15 + 10 + 10 = 40 response minutes instead of 45. Each protected schedule with the retained opening costs 50 minutes. | Make Warm-up the first cut on all three days and change the corresponding day headers and shorter directions. Retain 14 + 5 + 21 + 5 on 155, 40 + 5 on 156, and 5 + 15 + 5 + 15 + 5 on 157. Place covered papers before class and pre-fold the day 157 retries on this path. |
| `u08-5.md:135`, `d156.md:45–47` | FIRM | one-adult | Four separate signals from every student require 4 × 30 × 3 = 360 seconds of individual glances. The day allows 120 seconds. With 120 seconds of private comparison and 60 seconds for collection the total is 540 seconds, nine minutes in a five-minute block. This applies when everyone finishes. | Keep two minutes of private comparison. Have students mark all four comparisons privately and signal their first unmatched task once, with a separate all-match signal. Allow 90 seconds for 30 glances, 30 seconds to note priority groups and one minute to collect. Retain the unfinished-work branch. |
| `u08-5.md:59,158–160`, `retry-d.md:12`, `retry-p.md:12`, `d157.md:45–57` | FIRM | one-adult | Students outside the teacher group have ten minutes on the starting example alone. The day explicitly stops them before the first change. For D, even allowing 60 seconds to read, 60 to draw the line, 5 × 10 seconds to label 16 through 20 and 60 to check gives 230 seconds. That leaves 370 of 600 seconds without another task. The second look can be similarly empty. Inserting 21.5, undoing it and comparing the marks can take 30 + 30 + 60 seconds, leaving 180 of 300 seconds. The first gap survives the shortened route. Secure students also have only one reason to verify during ten revision minutes. | Give each independent route a visible sequence of additional starting cases, with a way to check them, before the protected first change. Supply another case for the second look when its move is short. Give secure students a complete two-paper verification task with specified features to reconstruct and compare. Keep the retry unseen. Update the practice rows and folded faces together. |
| `u08-5.md:150–151,163,169`, `opener.md:18`, `u08-1/record.md:18–34`, `d157.md:91` | FIRM | timing | The Statistics record requires 23 report entries and 24 short-paper entries. Even at one three-second glance per feature, 47 × 3 = 141 seconds per student, exceeding 120 before entering scores, reading the evidence and remaining question, writing a next step or filing. Adding only the ten-second retry sort gives 30 × 151 = 4,530 seconds, or 75.5 minutes against 65. The previous marking sessions cannot supply final scores because revision precedes scoring. | Budget 260 seconds per revised record plus ten seconds per retry, 135 minutes for 30 students. Include reading, recording all 47 judgments, following carried errors, cueing and filing. Use three 45-minute batches before day 158. Update the opener, section and day marking lines and the combined total to 225 minutes if the first two sessions retain their combined 90 minutes. |

Counts: 4 FIRM, 0 SOFT

Data fixes for the lead: In `items.csv`, expand `s08-P157-3` through `s08-P157-20` with independently checkable practice sequences for the ten-minute repair and second look. Retain the existing first changes and reserved retries. Increment the changed item versions. The full-length `days.csv` allocations can remain unchanged.

For the layer above: none. The scope and sequence already specifies the required shorter schedules. The unit plan's 90 minutes of initial feedback can be preserved.

For the layers below: The day pages repeat the four findings above. The days report separately counts the undersized opening scans, initial marking allocations, return-and-sort check, no-printer preparation and short retry branches.

Checked / not checked:
- Checked all 22 section pieces, the unit plan, relevant course rules, day and materials records, handback allocations, practice alternatives and the Statistics record.
- Walked the 50-minute and 45-minute schedules for one adult and 30 students. The course has five meetings per week and supplies no once-a-week variant.
- Used the brief's timing assumptions. Additional task durations are estimates from the actual printed work, without classroom trials.
- Ran the read-only course shape command. Mechanical gates, question quality and general handoff review belong to the other readers under the narrowed assignment.
- No outside source or memory-based factual claim was needed. No safety fault found in the assigned scope.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, opener, record and display sheets, feedback form and all 18 folded retries against the unit plan, assessment record, relevant CSV rows and earlier teaching pages. The section needs corrections before the final read. The measurement legend supplies scored evidence, the revision procedure exposes the independent pair choice, and one repair repeats previously solved work.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `report-grid.md:12`; `u08-5.md:21,29,116` | FIRM | key | The printed legend gives “Paper strips • length • ruler • rounded to the nearest centimeter.” These are all four features credited for `s08-P1g` in `items.csv:1684` and `u08-1/record.md:21`. A student can copy them directly. The section explicitly prohibits a finished legend that can be copied. Removing sentence punctuation does not preserve the assessment. | Replace the completed legend with an uncaptioned measurement illustration showing a paper strip aligned with a centimeter ruler and a recording instruction to round to the nearest marked division. Retain the eight readings. Have students supply the complete measurement description themselves. |
| `u08-5.md:21,160,163`; `d155.md:142–148`; `d157.md:57,91` | FIRM | key | The initial fold protects `s08-P1h-2` on day 155. During scored revision on day 157, both sides are available. `s08-P1e-1` explicitly supplies “median and interquartile range,” the preferred answer to the separately credited pair choice. `days.csv:156` requires an independent choice, and `record.md:22` gives that choice its own mark. A student can replace an unsuccessful choice by copying the calculation request. | Preserve the original choice as dated evidence before opening the calculation panel. Specify that the pair-choice mark uses that original entry, assessed after revision alongside its justification. Permit correction of the calculations and defense. If a replacement choice is to earn the independent-choice mark, obtain it on a fresh distribution without named measures. |
| `retry-l.md:12`; `items.csv:1932` | FIRM | key | The first repair asks for the creases of 16 to 22 and 16 to 24. The sheet prints 19 for the first. Day 152 already supplied both results, including the identical second fold in `s08-P152-7` (`items.csv:1882`, `d152.md:53`). Students retain that practice (`d152.md:61`). The only new fold, ending at 26, is the optional second change omitted on the short and home paths. This breaks `lessons.txt` rule 61. | Keep the 16-to-22 fold as the demonstration. Use 16 to 28 for the first application and 16 to 30 for the second. Key the successive creases as 19, 22 and 23 centimeters. Update the matching student row and computation together. |
| `u08-5.md:40`; `retry-c.md:22` | SOFT | content | `s08-X157c` repeats the strip-color versus strip-length distinction and explanation already answered in `s08-X143` (`items.csv:1668`). The earlier ticket is closed during the retry, so I cannot establish direct copying. The repeated case nevertheless weakens the promised transfer. The unit plan itself specifies this case. | Have the lead replace the unit's C retry with a fresh attribute contrast, such as paper texture versus the number of folds, and carry the replacement through the section and item row. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s08-P1h-2`, `steps`: specify that the independent pair-choice component is judged from the entry recorded before the calculation panel opens. Retain the provision for a mathematically justified alternative.
- `items.csv`, `s08-P157-14`, `stem`: “Compare the creases. Then move the right end to 30 and fold again.” Change `answer`, `steps` and the meeting sample to 19, 22 and 23 centimeters. Change `compute` to `(16+30)/2` and `value` to `23`. Update the nonmeeting sample and corresponding `wrongs.csv` row to 46 centimeters for adding the final endpoints.
- Keep `s08-P1g` and its four scoring features intact. Correct the supplied record.

For the layer above:

- `s08.md:205` repeats the distinction already tested at `s08.md:186`. Replace the C question with “Which suits numerical dot positions, paper texture or the number of folds? Explain.” Credit a count as a numerical position and texture as a category. Update `items.csv` `s08-X157c`, its wrong answer and `ledger.csv:1873` together. This is advisory.
- `s08.md:143` requires displaying the short-paper key before the next day's scored revision. Consider reserving the full answers until revision is complete and using a checklist of required features for the private comparison. The current arrangement exposes the exact answers before revision, although the papers are collected and the key is no longer displayed when students revise.

For the layers below: Day 157 has additional prompt and key discrepancies and incomplete directions for two retry versions without printed copies. See the days report.

Checked / not checked:

- Checked every section piece, the SVG drawing code, assessment components, alternative responses, earlier examples and the availability of answers during revision.
- Verified the adapted investigation's mathematical purpose against [Using Data to Solve Problems, lesson 18](https://im.kendallhunt.com/MS/teachers/1/8/18/preparation.html) and `source-map.csv:142`. The supplied numerical cases are identified as invented in the ledger. Days 156 and 157 are original work under `source-map.csv:173–174`.
- Independently calculated the numerical answers. The error predictions are marked “From memory” in `errors.csv:116–133`. No mathematical verdict rests on an unverified recollection.
- Mechanical gates, timing and handoffs were excluded by the question-reader assignment. Read the drawing code without rendering or judging artwork.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 22 non-day pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining handoffs. The assessment inventory is complete, including all 18 changed retries. The section is not ready for final reading. The shorter calendar cuts protected work, an incoming paper disappears, several repair promises are incomplete, and the final retry lacks a subsequent repair opportunity.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-5.md:101,106,130,135,153,159 | FIRM | lost | `scope-and-sequence.md:139,143` explicitly removes unrelated mixed practice on 45-minute assessment and response days. Instead, the section removes five minutes of P1c, diagnostic marking and targeted repair respectively. This also breaks `s08.md:60,69,143`. Each proposed short path retains 5 opening minutes and only 40 core minutes. | Set all three `drop_first` fields to Warm-up. Preserve the 40-minute investigation and five-minute explanation on 155, the 40-minute assessment and five-minute diagnostic check on 156, and the 5 + 20 + 10 + 10 response allocation on 157. Move essential opening setup into preparation. Synchronize the day headers and shorter directions. |
| u08-5.md:157 | FIRM | handoff | `d154.md:96-98`, section 8.4's opener:18, `handbacks.csv:182` and `materials.csv:365` promise the marked Band folder page beneath E154, returned together in the first minute of day 157 Groups. The section lists only E154 and the two assessment records. The day repeats the omission. | Name the Band folder page in the return-and-sort part. Have students locate both formative papers in minute 1, read the slip corrections and leave both unscored and unrevised. Carry that instruction into the day and materials ledger. |
| u08-5.md:161-163 | FIRM | handoff | `lessons.txt:40,46` requires a named second opportunity after a failed repair. For A through R, the section ends with sorting E157 and recording remaining needs. `handbacks.csv:185` reserves one minute on 158 merely to locate a next step. Neither that minute nor the grade 7 record supplies a changed task for a student who misses again. | Specify a subsequent protected correction and changed check for unresolved E157 letters, with a route-specific prompt, time and receiving part. Coordinate that allocation with the course-level response plan. Preserve both independent course checks and record the receiving slot in `handbacks.csv`. |
| u08-5.md:70-71,80 and retry-h.md:12, retry-i.md:12, retry-q.md:12 | FIRM | lost | `s08.md:124-125,134,143` requires the diagnosed field 6 repair. H traces marks without sorting location and distance statements. I totals distances without averaging them. Q moves dots without requiring students to name center, spread and shape. The corresponding practice rows `items.csv:1928-1929,1938` do not restore those missing actions. | Add the location-versus-distance classification to H, divide each unsigned distance total by its observation count on I, and require the three-feature comparison before moving dots on Q. Carry the changes through the opener, masters, practice rows and keys. Keep each independent retry unseen. |
| materials.csv:347-349 and u08-5.md:163 | FIRM | handoff | `handbacks.csv:185` and `d157.md:91` send the marked report, short paper and assigned retry to day 158 for the opening return. None of their `used_days` lists includes 158. The teacher following the inventory would omit the return materials. | Add 158 to all three material rows, retaining the report's day 159 use and the original score days. Name the bundle in the receiving day's materials and return instructions when written. |
| u08-5.md:88 and retry-b.md:12, retry-d.md:12, retry-e.md:12, retry-f.md:12, retry-i.md:12, retry-j.md:12, retry-l.md:12, retry-m.md:12, retry-n.md:12, retry-o.md:12 | FIRM | content | The section promises an attribute, method and units on every measurement card, following `s08.md:22`. These practice faces give ruler readings in centimeters without identifying the measured attribute. The hidden retry's measurement description cannot supply it during repair. | Replace the generic measurement heading on these practice faces with “Paper-strip lengths measured by ruler in centimeters.” Retain the width descriptions on the routes that measure width. |

Counts: 6 FIRM, 0 SOFT.

**Data fixes for the lead:**

- `materials.csv:334`, Band folder page, change `used_days` to `143 154 157`.
- `materials.csv:347`, Paper-strip report, change `used_days` to `155 156 157 158 159`.
- `materials.csv:348`, Statistics short paper, change `used_days` to `156 157 158`.
- `materials.csv:349`, Folded retry, change `used_days` to `157 158`.
- `items.csv:1928-1929,1938`, add the missing H, I and Q repair actions and matching answers, look-fors and samples. Preserve the item IDs and increment their versions.
- Add the unresolved E157 repair handback once its receiving allocation is settled. Keep the existing one-minute return distinct from that repair.

**For the layer above:** `days.csv:159-161` and `scope-and-sequence.md:115,143` reserve days 158 and 159 for independent course checks, with no mixed-practice opening on their short paths. Allocate the unresolved statistics follow-up explicitly within day 160's response and handoff work, with separate minutes from the course-check repairs. Specify how the day 158 private return works on the shorter calendar without consuming assessment time.

**For the layers below:** Synchronize the three shorter paths and the Band folder return. Day 157 also loses the repair sentence frame, leaves the Feedback form's collection unspecified, gives conflicting group directions and omits necessary information from alternative delivery instructions. See the days report.

**Checked / not checked:**

- Checked the unit's field 5 assessment promises, field 6 error register, response allocation, all section pieces, incoming day 154 work, relevant CSV rows and outgoing course-level records.
- Matched every retry letter, stem and master. All 18 retry stems agree with the section plan.
- Both verbose day-shape reports showed zero departures. The frame check showed zero failures.
- The full filtered lesson check stopped because the sandbox had no usable temporary directory. The course-specific lesson checker with printing disabled returned zero failures for all three days and all 22 pieces.
- Days 158-160 are unwritten. Their eventual receiving instructions could not be verified.
- The plan identifies its error predictions as from memory. No outside factual claim required research for this promise read. Independent solving, detailed timing and rendered print inspection were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:8.5": {"courses/math-grade-6/u08-5/feedback.md": "ca3d424adc945cb8", "courses/math-grade-6/u08-5/opener.md": "d28726e5a914bf76", "courses/math-grade-6/u08-5/report-grid.md": "d6b85a8660bfbe58", "courses/math-grade-6/u08-5/retry-a.md": "0f93f86589793105", "courses/math-grade-6/u08-5/retry-b.md": "16d176d1567c20a1", "courses/math-grade-6/u08-5/retry-c.md": "306f179b96ba8493", "courses/math-grade-6/u08-5/retry-d.md": "31f8805f9c55e5ba", "courses/math-grade-6/u08-5/retry-e.md": "f14ba735db5f37b0", "courses/math-grade-6/u08-5/retry-f.md": "35cc892309fed7b0", "courses/math-grade-6/u08-5/retry-g.md": "3d0474aed987788f", "courses/math-grade-6/u08-5/retry-h.md": "082d88e30211b389", "courses/math-grade-6/u08-5/retry-i.md": "837f04e7d2dc8a70", "courses/math-grade-6/u08-5/retry-j.md": "c3bb24f592500dca", "courses/math-grade-6/u08-5/retry-k.md": "4610dc6354e5f7ff", "courses/math-grade-6/u08-5/retry-l.md": "bdb154647d61bb01", "courses/math-grade-6/u08-5/retry-m.md": "dddee10aeffa5838", "courses/math-grade-6/u08-5/retry-n.md": "c36a75da4d9e24d9", "courses/math-grade-6/u08-5/retry-o.md": "1f2bba03e9f3c9d9", "courses/math-grade-6/u08-5/retry-p.md": "93181106244e0c7e", "courses/math-grade-6/u08-5/retry-q.md": "95cfa4937df0a821", "courses/math-grade-6/u08-5/retry-r.md": "68bc61304ab713d4", "courses/math-grade-6/u08-5/short-grid.md": "710db9d04619fc5c", "docs/courses/math-grade-6/u08-5.md": "a66cec4c1af0c710"}} -->
