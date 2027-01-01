STATUS: FAIL
Line: section math-grade-7 3.2

## Reader: clock (its own verdict: fail)

I read the section plan, all six supporting pieces, the unit plan, the applicable course rules and the relevant data rows. The full-day allocations total 50 minutes, but the day 38 grid check exceeds its allocation, two days leave students without enough work during repairs, and the shortened schedules need to be reconciled with the course's 45-minute allocation. The section needs revision before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-2.md:94`, `d038.md:47` | FIRM | timing | The last 120 seconds of Together must hold the disk definition, a drawn example, both bounds, the boundary-contact rule, a student count, inspection of every full and partial count and correction. Even treating the two numbers as one visible response, 30 × 3 = 90 seconds for the scan. Allow 30 seconds for the model and explanation, 20 for counting and writing and 20 for retracing on a miss. That totals 160 seconds. The day instead budgets two seconds per pair. Both schedules fail. | Give the grid introduction four minutes. In the 17-minute block use five for scale, five for the opening repair and workshop drawing, three for the prepared workshop split and four for the grid. Within the grid minutes allow 45 seconds to model, 30 to count, 150 to inspect the paired answers and 15 to retrace. |
| `u03-2.md:94-95,141`, `d038.md:43,51`, `d040.md:47,51` | FIRM | one-adult | The five-minute small-group slots leave substantial gaps for students outside the group. On day 38, copying six sides at 10 seconds each, labeling six lengths at five seconds each and finding two missing lengths at 15 seconds each takes 120 seconds, leaving 180. Later, outlining the two rectangles and confirming the supplied vertical split allows 30 seconds for drawing, 45 for calculating and 30 for checking, leaving 195. On day 40 students repeat the comparison they just completed. Even four edge comparisons at 20 seconds and four gap marks at 10 seconds leave 180 seconds. These exceed the two-minute gap threshold. | On day 38 have the first group also reconstruct the enclosing rectangle and calculate the removed area. During the border repair have secure students produce both partitions, match their addends to labeled regions and reconcile both sums with subtraction. On day 40 have them trace and count both arc chains on both strips, mark the gaps, compare the end angles and record what changes and what stays fixed. Give each task a visible check and let returning students omit this extra work. |
| `u03-2.md:86,107,131,140`, `scope-and-sequence.md:148` | FIRM | timing | The course's short path requires 3 minutes of mixed retrieval, 32 of main work, 5 of synthesis and 5 of exit evidence. The section's cuts retain five-minute openings. Day 38 drops the comparison and leaves 17 + 18 = 35 minutes of main work without a separate five-minute synthesis. Day 40's stated first cut removes only three comparison minutes from a 4 + 3 + 3 block. That leaves seven minutes, producing 47 minutes unless tracing is also shortened. | Specify the short path for each day. Allocate one minute of main work to the folder return, then three minutes to retrieval. For days 38 and 39 use 13 minutes Together, 18 On your own, five synthesis and five exit. On day 38 combine the opening repair with preparation of the printed workshop split. On day 39 shorten the square demonstration and move the concluding comparison into synthesis. On day 40 use five Teach, six Together, 20 On your own, five synthesis and five exit. Retain the first tracing and scan, omitting the second tracing and repeated comparison. |
| `u03-2.md:37-41,118,120` | SOFT | timing | The day 39 paper exit is tight if students pursue both decimal quotients by long division. The kit's lesson 64 allows eight minutes for two substantial long divisions. The five-minute exit also asks for a rounding argument. Exact fractional rates and comparisons by multiplication make the task feasible without completing both decimal expansions. | Explicitly allow the two exact fractional rates with a doubling comparison and a rounding bound on the paper path. Keep decimal approximations as an optional method. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead: none. The proposed changes preserve the standard 50-minute day rows.

For the layer above: none. The unit's goals, five-minute repair allocation and original exit evidence can be retained.

For the layers below: Apply the section timing changes to days 38 and 40, and print the revised short schedule on all three days. The days report lists the additional faults originating in the day instructions.

Checked / not checked:
- Checked the 30-student schedule, 15 simultaneous pairs, five-minute repair branches, individual work, paper quantities, tray handling, preparation and marking.
- Checked the inherited two-minute retries in `u03-1/opener.md:20-25` and `u03-1/record.md:16`. They can fit within the scale and second-disk activities if explicitly scheduled.
- Checked the course shape with `python -B -X utf8 scripts/dayshape.py shape --course math-grade-7`. No once-a-week schedule applies.
- Timing estimates are desk estimates using the brief's inspection rates, not observed classroom measurements. No outside source or memory-derived claim was needed.
- Mechanical reports, independent key solving and general handoff review were left to the other readers as assigned.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all six pieces, the unit plan and the relevant course records. The three exit questions use fresh cases, and their mathematical answers agree with the supplied figures and data. Two independent practice assignments repeat work students have already completed. Both need fresh cases before the section goes forward.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-2.md:94-95 | FIRM | content | Students split the 13 by 9 workshop during Together and receive its area of 81 square units. Students outside the repair group then confirm that same workshop independently. A student who already chose the vertical partition can reproduce both the calculation and the result. This breaks lessons.txt rule 46. | Give those students a 13 by 9 workshop with a **5 by 5** corner removed. Require a vertical partition and a subtraction check. Expect 8 × 9 + 5 × 4 = 92 square units and 117 − 25 = 92. Replace the corresponding direction in d038.md:51. |
| u03-2.md:140-141 | FIRM | content | Together already compares the gaps in the eight-sector and sixteen-sector strips. Independent work outside the repair group repeats that comparison on the same tracings. d040.md:51 explicitly says to repeat it. Marking the gaps does not change the comparison students just answered. This breaks lessons.txt rule 46. | Give a new prediction for a matching circle cut into 32 equal sectors. Ask students to sketch one end of the proposed strip, predict how its gaps compare with the sixteen-sector strip and explain why. Expect shallower gaps because each arc spans a smaller part of the rim. Retain both original tracings as evidence. |

Counts: 2 FIRM, 0 SOFT

Data fixes for the lead:

- Add `items.csv` row `s03-P38-8`, day 38, practice, On your own, using the revised workshop question above. Set `compute` to `8*9+5*4|13*9-5*5` and `value` to `92|92`. Add the corresponding wrong answer of 92 linear units under C.
- Add `items.csv` row `s03-P40-9`, day 40, practice, On your own, using the 32-sector prediction above. Accept equivalent explanations of why the gaps become shallower. Add the wrong answer that the 32-sector strip is already an exact rectangle under F.
- Add the two new practice cases to `ledger.csv`. Reference their item IDs in the corresponding day pages.

For the layer above: none

For the layers below: Replace the repeated independent cases on days 38 and 40 as specified above. The separate question and key faults are in the days report.

Checked / not checked:

- Checked all six pieces, including the SVG paths, dimensions, grid spacing, sector divisions, hatching and answer labels. The drawings support the intended mathematical questions.
- Independently verified the grid counts, area calculations, rounding comparisons and sector relationships.
- Checked `sources.csv` rows 33-35 and `source-map.csv` rows 35-37 against [Estimating Areas](https://im.kendallhunt.com/MS/teachers/2/3/6/preparation.html), [Exploring the Area of a Circle](https://im.kendallhunt.com/MS/teachers/2/3/7/preparation.html) and [Relating Area to Circumference](https://im.kendallhunt.com/MS/teachers/2/3/8/preparation.html). The adaptations preserve the mathematical purposes of those lessons.
- Checked the [Geometry Progression, page 8](https://mathematicalmusings.org/wp-content/uploads/2016/03/ccss_progression_g_7_hs_2016_03_27.pdf#page=8) and [Ratio and Proportional Relationships Progression](https://commoncoretools.files.wordpress.com/2012/02/ccss_progression_rp_67_2011_11_12_corrected.pdf). The dissection and proportionality arguments are supported.
- The error predictions marked “From memory” in the unit register remain predictions. No finding depends on an unverified recollection.
- Mechanical checks, minutes and handoffs were outside this reader's assigned scope. No unsafe question was found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all six pieces, the unit plan, the relevant course rules and ledger rows, and the surrounding hand-offs. The three exits and their first returns are accounted for. The section loses the second repair for persistent errors and does not preserve the unit plan's full day 40 generalization allocation. Both need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-2.md:54-63,75`, `opener.md:16` | FIRM | handoff | The repair instructions end after one fresh try. `lessons.txt` rule 44 requires another named place for a student who misses that repair. Exit 38 can show C, exit 39 can show C, and exit 40 can show A, E or F (`wrongs.csv:328-332`). The first repairs exist on days 39, 40 and 41 respectively. Neither this opener nor the shared record gives those students a subsequent attempt. The record's existing retries cover earlier exits only. Day 44 prioritizes assessment errors and cannot guarantee these children a place. | Add a persistent-error schedule to field 4 and the opener. Flag continuing errors during each repair scan. Reserve two minutes on day 40 for continuing X38-C, day 41 for X39-C and day 42 for X40-A/E/F. Give one fresh problem by letter, 90 seconds alone and 30 seconds to check. Name the parallel practice replaced, preserve the previous exit's five-minute repair and carry the schedule on both calendars. Record the new prompts and receiving-day instructions. |
| `u03-2.md:139-143` | FIRM | lost | `s03.md:184` reserves 20 minutes comparing arrangements, 10 labeling dimensions and 10 generalizing and writing exact expressions. The section gives 5 Teach + 10 Together + 5 independent comparison = 20, then 10 labeling, 3 preservation, 2 returning pieces and only 5 Partners for generalization and exact expressions. Even counting the three preservation minutes toward generalization gives 8 of the promised 10. | Preserve the 20/10/10 division. Have students account for and return pieces during the comparison and labeling work. Give the last five independent minutes to a written explanation of preservation and why the dimensions generalize, followed by five Partners minutes connecting the argument to the formula and exact example. Retain the exit and the repair. Update day 40 to match. |

Counts: 2 FIRM, 0 SOFT.

Data fixes for the lead: Add distinct follow-up practice rows to `items.csv` and corresponding `wrongs.csv` rows for persistent X38-C, X39-C and X40-A/E/F. Record their destinations in the existing repair notes of `handbacks.csv:104,106,108`. Keep the existing one-minute return and five-minute first repair rows. Add the fresh cases to the course ledger.

For the layer above: `days.csv:39` and its generated copy in `s03.md:138` describe day 38's five major-work minutes as proportional tables and equations in the opening, while `s03.md:46,182` explicitly reserves the first five minutes for unmarked polygon-area retrieval and the following five for proportional retrieval. Change the allocation note to identify the five minutes immediately following polygon retrieval and specify the proportional reasoning expected there. Regenerate the table. The two retrieval tasks should both remain.

For the layers below: Days 38 to 40 need the corrections listed in the days report. Coordinate the persistent-error destinations with the writers of days 41 and 42. The first day 41 repair itself is present at `d041.md:48`.

Checked / not checked:

- Checked the complete plan, opener, Floor and grid, Three disks, Wedge sets, Two patches and Alternating strip, including the diagram source and the named dimensions.
- Checked the unit's assessment ownership, returning practice, error letters, model withdrawal, materials, source assignments and exit records against the specified CSV rows.
- Both requested `dayshape.py report` commands passed with zero days or plans off their engine. `frame.py check math-grade-7` reported zero failures.
- The full filtered lesson check stopped because the sandbox had no usable temporary directory. The scoped `lesson_course.py math-grade-7 38 40` check with Chrome disabled reported zero failures across the three days and their pieces.
- Read the mapped credits for [lesson 6](https://im.kendallhunt.com/MS/teachers/2/3/6/preparation.html), [lesson 7](https://im.kendallhunt.com/MS/teachers/2/3/7/preparation.html) and [lesson 8](https://im.kendallhunt.com/MS/teachers/2/3/8/preparation.html) against the local source records. No outside source verification was required for this promises read. No finding rests on memory.
- Independent timing feasibility, blind question solving and printed layout were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:3.2": {"courses/math-grade-7/u03-2/disks.md": "16056b333b9b1b2b", "courses/math-grade-7/u03-2/floor.md": "da5b72c1a36bfa43", "courses/math-grade-7/u03-2/opener.md": "4761600f7e3828f5", "courses/math-grade-7/u03-2/ticket-38.md": "dd20e94d33dfec45", "courses/math-grade-7/u03-2/ticket-40.md": "856e6e08ee87ca53", "courses/math-grade-7/u03-2/wedges.md": "4698f346eaa34cec", "docs/courses/math-grade-7/u03-2.md": "6433554abafb4251"}} -->
