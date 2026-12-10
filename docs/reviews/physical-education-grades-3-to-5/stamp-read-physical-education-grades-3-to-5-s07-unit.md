STATUS: PASS
Line: unit physical-education-grades-3-to-5 7

I read “Rope and moving outside class” with its rendered facts, the frame, scope and sequence, seven day rows, linked progression rows, three indicator entries and physical education guidance. I found one gap in the baseline marking instructions and verified the fix. The authored unit has no remaining firm fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:37 | FIRM | Growth evidence | The first-count directions left the teacher without a baseline cue rating to compare with the assessment rating. | Field 5 now requires the count and cue rating at the baseline watch, using item 1's scale, and feedback before the later assessment. |

Counts: 1 FIRM, 0 SOFT. Remaining: 0 FIRM, 0 SOFT.

For the layer above:

- The generated field 2 and assessment skeleton describe `~SHAPE.S3.5.4` as begun here and owned later. The frame's unit 1 row owns it and the day 71 ledger note calls it review. Render this entry as “Reviewed here. Unit 1 owns this indicator.” The authored plan and day list already reflect the ownership and review.
- The frame's Cross-subject entry for `g3-active-outside` says Unit 7 opens with the Health retrieval. The day 67 row places both Health prompts and `g2-goals` at closure. Clarify the frame's timing to “day 67 closure, before children pick the week's activity.” The authored retrieval follows the day row.

For the layers below: none.

Checked:

- All seven printed day rows, including their six columns, match days.csv. The unit starts after the grade 3 year-end response. Both grade 2 prerequisites call for retrieval, with the prompts on their respective days. The grade 4 goal and grade 5 rope handoffs agree with the progression.
- Five taught rope settings, first tries watched, the picture card withdrawn on day 70 and the original recess rhyme folded into that day when day 69 drops. Day 71 pairs each assessed task with its own baseline and includes the activity, occasion, outcome of the try and one conduct observation. Home access is accounted for in the knowledge mark. The 5 teaching days have distinct practice and exit shapes.
- The day 71 rotation has 10 trios at 108 seconds each, or 18 minutes. Six 14-second runs leave 24 seconds per trio for handoffs, coiling and marks. The day 71 and 72 schedules each add to 35 or 25 minutes and include setup and cleanup. The two counts are capped at 10 for like-for-like comparison. Rope-free work fits small rooms as adapted practice, with an observation kept open if a safe bay and fitted rope are unavailable.
- Safety covers days 66 through 72, including partner and long-rope starts, dry footing, clear sweep, stopping before transitions, medical access and weather. The family note offers a free activity and a short home break in both languages. The safety and daily-activity facts used have accessible sources. Error cases A to F are marked “from memory” and are teaching examples. [Nova Scotia rope safety guidance](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=209) and [Federal child activity guidance](https://www.cdc.gov/physical-activity-basics/guidelines/children.html)
- `check_safety.py` passed. `unitplan.py check physical-education-grades-3-to-5` reports `PASS` for s07.md. Its overall exit is 1 because of the existing unit 8 starter. The runner handles the full gate.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:

1. The field 5 baseline directions record a cue rating as well as a count for each task and call for cue feedback before the assessment.

unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-3-to-5:7": {"docs/courses/physical-education-grades-3-to-5/s07.md": "68a735dc726c9e8a"}} -->
