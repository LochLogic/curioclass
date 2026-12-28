STATUS: FAIL
Line: days math-grade-6 88-92

I read all five days in order, the section plan and its three pieces, the unit plan, the relevant course rules and data rows, and the receiving pages for the promised handoffs. The explicit engine runs on all five days, and the exit problems have taught prerequisites and fresh numbers. Two FIRM findings remain. Day 91 gives conflicting instructions for judging a calculation slip, and the home version of day 95 loses the promised return of day 92's exit. The days need a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-6/u05-3/d091.md:93` | FIRM | key | Tomorrow requires correct long division for “has it” and assigns a slip to “nearly.” The key in `items.csv:809` explicitly says “Follow own digits after a slip.” A student who makes one arithmetic slip but correctly interprets every resulting digit receives different judgments from the two instructions. The `days.csv:92` goal is to track each quotient digit's place value. | Replace the sorting direction with “Use ‘has it’ for long division with every quotient place correctly interpreted. Follow the student's own digits after an arithmetic slip. Mark that slip separately. Use ‘nearly’ for an incomplete place explanation and ‘not yet’ for a lost place-value idea.” Keep the H repair for students who actually lose the unit. |
| `courses/math-grade-6/u05-3/d092.md:81` and `courses/math-grade-6/u05-4/d095.md:85-90` | FIRM | handoff | Day 92 promises the home student the first minute of day 95's Return and repair to check both shifts. `u05-3.md:209` explicitly requires this handoff. Day 95's home block brings out only the two assessment papers and comments. Its question `s05-P95-6` concerns the measurement plan. The held exit never comes back on the receiving home page. The classroom route does receive it. | Fix the receiving home page. Add the held day 92 slip to Swap. In Return and repair give one minute to read its cue and circle unequal shifts or confirm both, then four minutes for the two assessment comments and `s05-P95-6`. Preserve the existing five-minute part and 40-minute home total. |
| `data/plans/math-grade-6/items.csv:896,898-899` | SOFT | content | Three day 89 practice rows have misleading standard-part labels on the generated key. `s05-P89-3` exchanges decimal units in a decimal dividend but carries the whole-number division code. `s05-P89-5` and `s05-P89-6` restore decimal division steps but carry part c, multiplication. `parts.csv:32-34` distinguishes these operations. The questions and numerical answers themselves work. | Code all three rows `6.NS.B.3`, part `d`, skill `m6-decimal-operations`. Retain the stems and answers. |
| `data/plans/math-grade-6/items.csv:901` | SOFT | content | `s05-P90-1` asks for the whole when 25% is 43. It carries part a, finding a percent of a quantity. `parts.csv:18-19` assigns recovering the whole to part b, as does the earlier day 54 retrieval source. | Change `s05-P90-1` from part `a` to `b` under `6.RP.A.3c`. Keep the answer 172. |
| `courses/math-grade-6/u05-3/d089.md:11` | SOFT | other | The `mark_why` header paraphrases `u05-3.md:101` and drops the per-slip allowance. The arithmetic survives in Tomorrow, so this does not cost marking time. | Copy the plan's header wording, “Allow thirty seconds per slip for the digit labels and repeated step.” |

**Counts: 2 FIRM, 3 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 88 | 0 | 0 |
| 89 | 0 | 2 |
| 90 | 0 | 1 |
| 91 | 1 | 0 |
| 92 | 1 | 0 |

The day 92 handoff is counted once against the promise being checked. Its correction belongs on the receiving page in section 5.4.

**Data fixes for the lead**

| CSV | Row ID | Exact changes |
|---|---|---|
| `items.csv` | `s05-P89-3` | `code=6.NS.B.3`, `part=d`, `skill=m6-decimal-operations` |
| `items.csv` | `s05-P89-5` | `part=d` |
| `items.csv` | `s05-P89-6` | `part=d` |
| `items.csv` | `s05-P90-1` | `part=b` |

Keep the current exit keys and handback rows. The day 91 correction belongs in Tomorrow. Apply the existing item-version rule when changing the practice rows.

**For the layer above**

- `docs/courses/math-grade-6/s05.md:195` gives home teaching days five opening, ten model, twenty practice, ten synthesis and five exit minutes. That totals 50 minutes. `DEFAULTS.md:8` and `LESSON-DAY.md:257` require 30 to 40 minutes. All five home blocks here total 40. Replace the unit's home timing sentence with “At home, use 30 to 40 minutes on a teaching day. Keep the opening, model, independent work and exit. Combine synthesis with an explanation to the adult.” Retain the separate assessment and revision timing instructions. This is an upstream inconsistency, not an additional failure of the five days.

**Checked / not checked**

- **Mechanical checks.** Both requested `dayshape.py report` commands completed. They reported zero days and zero plans off their engine, with no finding naming this section. The interleaving summary is report-only.
- **Lesson gate.** The filtered `lesson.py check` stopped with `FileNotFoundError` because the sandbox had no usable temporary directory. The required fallback `frame.py check math-grade-6` completed with zero failures.
- **Engine and timing.** All five days match the section's role order and part minutes. Days 88, 90, 91 and 92 total 5 + 10 + 5 + 20 + 5 + 5 = 50 minutes. Day 89 totals 5 + 10 + 8 + 17 + 5 + 5 = 50. Dropping Partners saves five minutes. Day 89's shorter independent sequence retains 8 + 2 + 2 + 5 = 17 minutes.
- **One adult.** Ordinary openings use 60 + 60 + 30 × 5 + 30 = 300 seconds. Ordinary Together blocks use 45 + 90 + 30 + 90 + 45 = 300 seconds. Day 89 uses 195 + 60 + 90 + 30 + 90 + 15 = 480 seconds. Partners work concurrently in fifteen pairs. The exit scan takes 30 × 3 = 90 seconds during independent writing, with 30 seconds reserved for collection. Marking takes 30 × 20 seconds = 10 minutes, or 30 × 30 seconds = 15 minutes on day 89. These are paper estimates, untested in a classroom.
- **Retrieval and response.** Each day has visible retrieval or a return-and-repair opening, a Together `Show: boards` check with a teacher response and rescan, and independent work with the previous exit group identified. Day 91 separates the two incoming repairs. Day 92 retains all four decimal division trials. The classroom handoffs from day 87 through day 95 are present.
- **Reading and materials.** Conservative counts using `lesson.words()` with the student frame, practice and exit stems, previous exit, relevant pieces and supports were 256, 250, 253, 255 and 191 words respectively. All are below 400. Checked the rectangle SVG labels, covered records, place chart, supplies and slip routes. No safety or personal-disclosure fault found. Printed page fit was not verified.

**Exit evidence and answer exposure**

| Item | Where the required work is taught | Where I looked for its answer |
|---|---|---|
| `s05-X88` | `d088.md:41-51,55-57` connects group counts, fixed sides, removed areas and alternative cuts. | Teacher model, student prompts, `rectangles.md:12-18` and earlier unit practice. The supplied rectangles use 851 and 23. The independent 936 ÷ 18 partition is reserved. |
| `s05-X89` | `d089.md:41-47,57-59` connects quotient positions to amounts removed, zero placeholders and exchanges. | Worked divisions, chart, `division.md:10-12` and student prompts. None supplies the 7,416 ÷ 24 algorithm and explanation. |
| `s05-X90a` | `d089.md:43-45` and `d090.md:46-54` teach empty places and multi-digit division with three-digit divisors. | `division.md:14-20`, practice records and teacher examples. The 28,014 ÷ 138 calculation is fresh. |
| `s05-X90b` | `d089.md:47` and `d090.md:40-42,60` teach sharing the remainder exactly and distinguishing loose objects from divisible quantities. | Counter and clay examples, partner prompt and covered records. The ribbon quantity and its exact share are reserved. |
| `s05-X91` | `d089.md:51-53,59` and `d091.md:40-48,54-60` teach decimal exchanges, quotient units and multiplication checks. | Completed comparisons, `division.md:22-26` and student proposals. No earlier problem supplies the 58.32-meter share. The sorting conflict is recorded above. |
| `s05-X92` | `d092.md:40-48,52-54` explains common scaling by multiplication and models division after rewriting. | Teacher equations, chart, `division.md:28-35` and all four practice cases. None supplies the scale, justification or quotient for 5.796 ÷ 0.28. |

- **Outside sources.** Checked the cited preparation pages for [lesson 9, partial quotients](https://im.kendallhunt.com/MS/teachers/1/5/9/preparation.html), [lesson 10, long division](https://im.kendallhunt.com/MS/teachers/1/5/10/preparation.html), [lesson 11, decimal quotients](https://im.kendallhunt.com/MS/teachers/1/5/11/preparation.html), [lesson 12, decimal dividends](https://im.kendallhunt.com/MS/teachers/1/5/12/preparation.html) and [lesson 13, decimal divisors](https://im.kendallhunt.com/MS/teachers/1/5/13/preparation.html). The sequence supports the adapted teaching progression. The source pages identify the [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/).
- **Limits.** The predicted misconceptions are marked from memory in the plans. I did not establish their frequency, conduct a classroom trial, perform a separate blind key read or inspect rendered output. The findings rely on the current files, arithmetic and linked sources. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:88": {"courses/math-grade-6/u05-3/d088.md": "6d8cd6ccfa1347a4"}, "day:math-grade-6:89": {"courses/math-grade-6/u05-3/d089.md": "a0a895c34e375245"}, "day:math-grade-6:90": {"courses/math-grade-6/u05-3/d090.md": "0833fde8d3b27115"}, "day:math-grade-6:91": {"courses/math-grade-6/u05-3/d091.md": "6c415abd4b720358"}, "day:math-grade-6:92": {"courses/math-grade-6/u05-3/d092.md": "2dc279a1b03adc55"}} -->
