STATUS: FAIL
Line: section math-grade-7 3.2

## Reader: clock (its own verdict: fail)

I read the section plan, all six supporting pieces, the unit plan, the relevant course rules and data rows, and days 38 through 40. The section needs two timing corrections before the final read. Day 39 exceeds its guided practice budget on both schedules. The section's common repair routine also assigns recording work to an already full scan. The day 40 tracing check is possible with a carefully staggered start.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u03-2.md:130,137` | FIRM | timing | Day 39 allows 90 seconds to read 30 pairs of written estimates and 30 seconds to scan 30 comparison signals. Even allowing five seconds for the entire pair, the checks require 30 × 5 + 30 × 3 = 240 seconds against 120 allocated. The first ten minutes require 180 + 270 + 150 + 20 + 90 + 10 = 720 seconds before uncovering the tallies. Together therefore needs at least 17 minutes on the full path and 15 on the short path, against 15 and 13. `d039.md:43-47,87` repeats the allocation. | Rebudget the first ten minutes on both paths. Allow 100 seconds for the quadrant model, 225 for counting, 150 to read the paired estimates, 5 to uncover the tallies, 20 to predict, 90 to scan comparison signs and 10 to correct. This totals 600 seconds. Start the second count after 90 seconds so its 135 seconds accommodate the 120-second retry and supplied counts. Retain the separate square comparison. |
| `docs/courses/math-grade-7/u03-2.md:63`, `courses/math-grade-7/u03-2/opener.md:18` | FIRM | one-adult | The common five-minute repair assigns private recording by folder number and letter during the scan. On the whole-class branch, 45 + 120 + 15 + 30 × 3 + 30 = 300 seconds. The scan already consumes all 90 seconds. Even ten continuing misses at one second per recording tick require another 10 seconds. Day 40 uses the final 30 seconds for the rim prompt, leaving no separate recording interval. This affects the repair routine on days 38, 39 and 40 on both schedules. | Use 45 seconds for the contrast, 90 for the fresh try, 15 for the reveal, 120 for the scan and recording, and 30 for closure or the rim prompt. Use the existing record in folder order with the target letter identified before class. Allow three seconds to inspect and one to tick for each student. Update the opener and all three day routines together. |
| `docs/courses/math-grade-7/u03-2.md:159,165` | SOFT | timing | Day 40 gives four minutes to build and trace, with the scan running during minutes four and five. Thirty glances require 90 seconds. If everyone uses all four building minutes, only 60 seconds remain. The overlapping scan can work when enough eight-sector outlines are ready early. | Specify that the eight-sector partners show first, beginning at minute four. Scan their 15 outlines in 45 seconds, then the 15 finer outlines in 45 seconds. Reserve the remaining 30 seconds for a common arc correction. Keep this sequence on the six-minute path. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead: none. The recommended changes retain the existing day totals and five-minute repair allocations.

For the layer above: none. The unit plan and course calendar permit these corrections.

For the layers below: Revise the matching day 39 scans and the shared repair timings. Address day 38's short recount task and day 39's individual correction time as detailed below.

Checked / not checked:

- Checked the section plan and all six pieces, including the physical grids, sector sets, exit masters and opener.
- Checked the unit plan, course timing rules, relevant ledger and materials rows, handbacks, practice tasks and the prior section's record and retry prompts.
- Checked both class schedules for 30 students, first-use preparation, paper alternatives, simultaneous partner work and one-adult repairs. The course has five meetings a week and specifies no once-a-week version.
- Ran `python -X utf8 scripts/dayshape.py shape --course math-grade-7`. Mechanical reports, question quality and broader handoff judgments were assigned to the other readers.
- Timing estimates use the brief's allowances and the written tasks. No outside source or memory-derived factual claim was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: pass)

I read the section plan, all six pieces, the unit plan, and the relevant course and assessment records. The three exit tickets use fresh cases, the drawings support the intended mathematics, and the section preserves the reserved assessment tasks. One clarification would protect the independence of the day 39 calculations. The section passes this question-focused read. The day findings below require correction before the combined submission goes forward.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u03-2.md:139` | SOFT | key | The fallback tally puts the raw counts, disk estimates and both sets of calculated quotients together after “give an invented practice tally.” The day directs the teacher to supply missing counts only. The plan could be read as authorizing disclosure of the answers to P39-2, P39-3 and P39-6. | End the fallback directions after the whole and inclusive cell counts. Introduce the remaining figures with “Teacher check only. Reveal each result after students attempt that calculation.” |

Counts: 0 FIRM, 1 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: Day 38 needs a defensible second-estimate key. Day 40 needs a repair prompt that explicitly requests area and a home sequence that elicits the generalization before explaining it. Details appear in the days report.

Checked / not checked:

- Read `u03-2.md`, `s03.md`, `DEFAULTS.md`, the relevant frame and scope lines, the lesson and section rules, and the applicable CSV records.
- Read the SVG code for both L figures, the quarter disk, all three full disks, the separate repair quadrant, both wedge sets and the ten-sector exit strip. Recalculated the grid counts independently.
- Checked the source records against [38A, Estimating Areas](https://im.kendallhunt.com/MS/teachers/2/3/6/preparation.html), [39A, Exploring the Area of a Circle](https://im.kendallhunt.com/MS/teachers/2/3/7/preparation.html) and [40A, Relating Area to Circumference](https://im.kendallhunt.com/MS/teachers/2/3/8/preparation.html). The invented numerical cases were checked by calculation. The error predictions marked “From memory” in the unit register remain predictions.
- Checked the section opener’s additional retry questions and their keys. No unsafe question or drawing found.
- Mechanical checks, timing and handoffs were outside this reader’s assignment. No rendered pages or earlier reviews were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: pass)

I read the complete section plan, opener, five student pieces, unit plan, relevant course rules and ledger rows. The section preserves the progression from decomposition through area estimation to sector rearrangement. Its exit masters match the recorded questions, and its opener provides distinct follow-up problems for the lettered errors. The section is ready for final read on the promises reviewed here. The receiving day pages still need corrections.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-2.md:105-107 | SOFT | other | `s03.md:182` allocates 15 minutes to exact decomposition and 20 to curved estimates. The allocation is recoverable if the two minutes outlining rectangular groups of whole cells count toward decomposition, but the section never makes that accounting explicit. | Identify those two minutes as exact rectangular decomposition. The ordinary path then gives 8 + 5 + 2 = 15 minutes for decomposition and 4 + 11 + 5 = 20 for estimation. |
| u03-2.md:115 | SOFT | other | The section’s student goal compares area growth with circumference growth. `d039.md:105` instead states the nonproportionality goal directly. Both ideas are taught, but the student statements differ. | Use “I can explain why area is not proportional to radius” in the section’s day 39 goal. Retain the circumference comparison in synthesis. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: Restore the cross-section retry instructions, the promised comparison of bound widths, the home preparation directions and the teacher’s sector demonstration described in the days report.

Checked / not checked:
- Checked all six pieces, including the diagram dimensions, grid counts, sector counts, marked lengths and correspondence with the exit rows.
- Checked the section’s assessment ownership against `s03.md:55-57`, `items.csv:361-369` and day 43’s administration instructions.
- Checked the error register, opener, record sheet, material quantities, `used_days`, handback rows and both calendars.
- Both verbose day-shape reports passed. The section’s six individual piece checks also returned no failures.
- The full filtered lesson check stopped because the sandbox had no usable temporary directory. `frame.py check math-grade-7` returned zero failures.
- Source attribution was compared with the repository’s source records. No independent outside-source investigation was required for this handoff assignment. No finding rests on memory.
- Visual quality, independent blind solving and full timing feasibility were outside this reader’s assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:3.2": {"courses/math-grade-7/u03-2/disks.md": "fdb212d230d124f4", "courses/math-grade-7/u03-2/floor.md": "da5b72c1a36bfa43", "courses/math-grade-7/u03-2/opener.md": "d299f794ea168582", "courses/math-grade-7/u03-2/ticket-38.md": "dd20e94d33dfec45", "courses/math-grade-7/u03-2/ticket-40.md": "856e6e08ee87ca53", "courses/math-grade-7/u03-2/wedges.md": "4698f346eaa34cec", "docs/courses/math-grade-7/u03-2.md": "395d86de8986f2ef"}} -->
