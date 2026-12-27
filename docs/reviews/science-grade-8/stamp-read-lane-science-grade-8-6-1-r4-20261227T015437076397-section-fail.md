STATUS: FAIL
Line: section science-grade-8 6.1

I read the complete section plan, all nine non-day pieces, the unit plan, the applicable frame and scope rules, the course defaults, the relevant data rows and the day-engine requirements. The fossil comparison is supported by the cited discovery evidence, the invented measurements are distinguishable from the discovery, and the argument has all three required comparisons. Two timing conflicts need resolution before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/science-grade-8/u06-1.md:79-80,130-131,155-156,182-183` | FIRM | timing | `s06.md:172` says marking stays at 15 minutes a day. On days 132, 134 and 135 the previous unit already requires 30 × 30 seconds = 15 minutes each night (`s05.md:217-219`). Adding 30 × 14 seconds for tickets makes 22 minutes. Day 136 requires 30 × 40 seconds for comments plus 30 × 10 seconds for tickets = 25 minutes. The declared budgets exceed the unit promise by 7 + 7 + 7 + 10 = 31 minutes. The short paths remove no marking. | Reconcile the two units' marking schedules before release. Preserve every score and individual comment. Budget the three seven-minute ticket sorts inside named class time with independent work for everyone, or obtain an explicit change to the unit's marking allowance. Route the day 136 writing exception to the lead. Update the affected plan and day marking lines together. |
| `docs/courses/science-grade-8/u06-1.md:52,191-192` | FIRM | timing | Field 4 promises five minutes tracing parental contributions for error E. The first retrieval minute is for the returned comparison and reopening papers. The next two minutes cover both chromosome combinations **and** flower contacts, fertilization, checking and filing. Teach supplies two more minutes. Even assigning all two shared retrieval minutes to chromosomes gives 2 + 2 = 4 minutes at most. The 45-minute path drops Partners and leaves this shortage intact. | Keep the six-minute opening and eight-minute Teach. Use the first two minutes of Teach to finish the chromosome comparison, then devote three more to tracing the two pre-existing inherited bill and calling possibilities through the class record when E is widespread. Reserve the last three for the supported pairing and offspring claim. State the five-minute repair explicitly on the day too. |
| `docs/courses/science-grade-8/u06-1.md:22,30,39` | SOFT | content | The quoted P3, R1 and X135 prompts differ from `items.csv:939,928,907`. X135 is the most consequential difference. The quoted question asks for a comparison, while the actual slip explicitly requires changing one trait and holding the other fixed. The printed slip and its key agree. | Replace each quoted prompt with its current `stem` text, including the practice label and R1's part letters. Keep the present evidence requirements. |
| `docs/courses/science-grade-8/u06-1.md:177-179,194-195` | SOFT | engine | The reason for switching to explicit instruction is clear. The separate reason for putting Partners before On your own is missing, as required by `ENGINES.md:72` and `LESSON-DAY.md:185-186`. | Add that partners critique the practice caption before the private assessment draft so that nobody shares or revises another student's assessment reasoning. |
| `docs/courses/science-grade-8/u06-1.md:96,147,221` | SOFT | other | Field 11 still describes the discovery source as awaiting verification. `sources.csv:66-67` records the checks, and the pieces already use the verified discovery alongside the invented model. | Record the completed discovery check. State that the two measurement models and their 33-million-year placement remain invented even though the separate discovery date is available. |
| `courses/science-grade-8/u06-1/opener.md:10-24` | SOFT | handoff | The opener explains the science but leaves the teacher without a compact account of the six anticipated errors and their repair destinations. `LESSON-DAY.md:32-33` assigns the plain-language error register to the opener. | Add a short list covering D, F, M, E, L and K, naming the receiving day and contrast for each. |

Counts: 2 FIRM, 4 SOFT

Data fixes for the lead:

- `materials.csv:251`, `Flower views`. Change `used_days` from `123 124 125 126` to `123 124 125 126 136 137`. The retained drawing is explicitly reopened on day 136 and promised again on day 137.
- Add a `materials.csv` row with `material=Day 124 flower argument`, `made_day=124`, `used_days=124 136 137`, `kept_in=private folder`, `per=student`, `note=Keep with the annotated Flower views drawing. Reopen for retrieval and close before P3 drafting and revision.`, `scored=no`.
- Keep the actual X135 and P3 stems. The section quotations need updating.

For the layer above:

- `docs/courses/science-grade-8/s06.md:172` and `s05.md:208-219`. Resolve the combined marking reservation. If the existing estimates are retained, explicitly authorize and publish 22 minutes after days 132, 134 and 135 and 25 after day 136, with the reasons given above. The section already reports those estimates honestly. The unit currently promises something different.
- `s06.md:106`. The P3 sample labeled as meeting the requirements gives the nest association without explaining how attendance helps young, and it omits the actual seed comparison. Add that attendance can protect or feed dependent young and that 15 of 20 visited flowers set seeds against 5 of 20 excluded flowers. Preserve the limitation. This brings the sample into agreement with `s06.md:93-95` and the actual scoring criteria.

For the layers below:

- Carry the five-minute error E repair into `d136.md:36-46` and reconcile the marking instructions on days 132, 134, 135 and 136.
- The day 136 to 137 flower-paper handoff is incomplete on the receiving page. See the days report.

Checked / not checked:

- Read all eleven section fields and `calls.md`, `family.md`, `nest.md`, `opener.md`, `outlines.md`, `readiness.md`, `recheck.md`, `record.md` and `strip.md` in full.
- Compared days, assessment parts, item stems and answers, wrong answers, error letters, handbacks, materials, ledger entries, hard-to-see rows and source allocations. The P3 evidence preserves 16/20 against 8/20, 18/20 against 6/20 and 15/20 against 5/20. The record's eight assessment columns match the assessment item order and point totals.
- Checked the Peruvian discovery age and the four preserved bones against [Clarke and colleagues, opening paragraph and Figure 1](https://static.squarespace.com/static/5440102fe4b06dfc38466967/t/54594d99e4b07304c9c7b87f/1415138713518/fossil-evidence-for-evolution-of-the-shape-and-color-of-penguin-feathers.pdf). The packed-feather and stiff-flipper comparison is supported by the [University of Texas discovery account](https://www.jsg.utexas.edu/news/?p=153).
- Checked the SVG coordinates and labels for content. The two grid spans are 9/18 and 3/9. The discovery and model dates use separate axes. The flower diagram supplies visitor paths without supplying a completed transfer argument. Visual finish was outside this read.
- Both requested day-shape reports completed with no finding naming section 6.1 or its days. The other findings concern days 99 to 102.
- The full filtered lesson check stopped because the sandbox had no writable temporary directory. The read-only scoped check with browser printing disabled reported zero failures for the five days and nine pieces. `frame.py check science-grade-8` reported zero failures.
- Printed pagination and classroom timings were not tested. The error forecasts are from memory as identified in the plan. The timing judgments use the written allocations and arithmetic.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-8:6.1": {"courses/science-grade-8/u06-1/calls.md": "71653addda0a67a0", "courses/science-grade-8/u06-1/family.md": "0c4b78fa7d734b28", "courses/science-grade-8/u06-1/nest.md": "a12c1304e3d9ecc3", "courses/science-grade-8/u06-1/opener.md": "0fa87fb1b899d200", "courses/science-grade-8/u06-1/outlines.md": "2301973342fa5328", "courses/science-grade-8/u06-1/readiness.md": "22163cdc1557568d", "courses/science-grade-8/u06-1/recheck.md": "dff65b07c9a11a5e", "courses/science-grade-8/u06-1/record.md": "e05aec0bd908e6fd", "courses/science-grade-8/u06-1/strip.md": "314bb9132fd271df", "docs/courses/science-grade-8/u06-1.md": "651e45fed553c316"}} -->
