STATUS: FAIL
Line: section math-grade-7 4.1

I read the complete section plan, all seven supporting pieces, the unit plan, the relevant course rules and ledger rows, and the receiving instructions for the promised repairs. The mathematical sequence is sound, and the four exits preserve the unit plan's intended evidence. Two hard faults remain. The private record cannot hold all the separate judgments it promises, and the continuing repairs depend on instructional time that the receiving pages do not provide.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `opener.md:25-37`, `u04-1.md:73` | FIRM | handoff | The opener assigns the runner to a second table scaling on day 51, the full two-strip comparison to its repair group, and another strip comparison to a second pass through 9/20 on day 52. `d051.md:48,52,114` schedules only the original table scaling and a single-rate retry. `d052.md:39-45` allocates five of eight Teach minutes to 9/4 and three to starting 1/3. That leaves 8 − 5 − 3 = 0 minutes for the 9/20 model, let alone its promised two-minute replacement. `handbacks.csv:145` explicitly requires both widths and three columns. | Coordinate the receiving pages with the opener. On day 51 reserve the last two Together minutes for `s04-P50-9` alongside independent table verification and use `s04-P50-10` for the complete five-minute repair. On day 52 place `s04-P50-11` in two explicitly released minutes of parallel practice, preserving the first division models. Name what peers do and when corrections are logged on both schedules. |
| `record.md:9,14-20` | FIRM | lost | Unit plan `s04.md:80` and the record itself require separate judgments for calculations and units. `M1b=2` and `S1=2` each provide two cells for two calculations and two corresponding units. `N1b=2` likewise cannot distinguish the width calculation, transferred area and their units. The generator uses these counts directly (`lesson.py:3810`). | Set `M1b=4`, `S1=4` and `N1b=4`. Identify the four cells in order for each. Give M1c three cells for rate, units and comparison. Reconcile the remaining assessment columns with the same separate-feature rule, including the rate and units in each N5 view. |
| `u04-1.md:7` | SOFT | other | The header omits the day range and counts by kind required by `UNIT-PLAN.md:238-239`. | Add days 47 to 50, two Understanding days, one Fluency day and one Application day. |
| `u04-1.md:67` | SOFT | other | The error table expresses the threshold as ten of thirty, although line 71 correctly gives the general rule. | Change the column heading to “If more than a third of the class miss.” |
| `u04-1.md:77` | SOFT | other | The instrument discussion explains the tape, aligned lines and table, but omits the coordinate plane used on day 50. | Add that the coordinate plane fits because the point at length one reveals the area rate. Name squared paper and a straightedge as the paper version. |
| `opener.md:18-21` | SOFT | handoff | The older corrections are to be checked during independent work, but the ink and tile attempts occur afterward, during synthesis. The day on which the teacher checks those corrections is implicit. | Specify that day 50 checks the day 49 ink corrections and day 51 checks the day 50 tile corrections, after logging the newer attempt. Thirty flags at five seconds each take 150 seconds of the reserved three minutes. |

Counts: 2 FIRM, 4 SOFT.

Data fixes for the lead: In `items.csv:558`, change `s04-N1b` from `code=7.RP.A.3`, `skill=m7-percent-problems` to `code=7.RP.A.1`, `skill=m7-unit-rate-fractions`, retaining part `a`. Unit plan `s04.md:72` assigns N1 to fractional rates. Preserve the existing question and answer. The record corrections belong in `record.md`.

For the layer above: none. The unit plan supplies the required mathematical evidence and permits replacement of parallel practice for repairs.

For the layers below: Day 49 releases students to independent reciprocal-rate work before its Together check. Days 51 and 52 need the receiving changes specified in the first finding. The latter handoff fault is counted once here.

Checked / not checked:

- Read the complete section and unit plans, all seven pieces, course defaults, relevant frame and scope lines, engine and lesson rules, and the linked CSV rows.
- Verified the banner SVG's partitions and dimensions. The areas, shaded shares and resizing relationships agree with the instructional examples.
- Verified the open preparation narratives and attribution for [Lots of Flags](https://im.kendallhunt.com/MS/teachers/2/4/1/preparation.html), [Ratios and Rates With Fractions](https://im.kendallhunt.com/MS/teachers/2/4/2/preparation.html) and [Revisiting Proportional Relationships](https://im.kendallhunt.com/MS/teachers/2/4/3/preparation.html). Day 48 is identified as original. The predicted reversal error is marked from memory in the plan and register.
- Both requested day-shape reports returned zero engine mismatches. The full filtered lesson check stopped because the sandbox had no usable temporary directory. The frame check returned zero failures, and the source-only course check returned zero failures across the four days and seven pieces.
- Printed pagination, physical writing space and classroom performance were not tested. No gated assessments or previous reviews were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:4.1": {"courses/math-grade-7/u04-1/banners.md": "dbe83fcf30a18648", "courses/math-grade-7/u04-1/family.md": "1b59720cc3d56a5f", "courses/math-grade-7/u04-1/key-quick.md": "a71f34bb0319d5a3", "courses/math-grade-7/u04-1/key-repair.md": "8940e462cf86ab68", "courses/math-grade-7/u04-1/opener.md": "af6026ee1dc82988", "courses/math-grade-7/u04-1/record.md": "f727cc4670b4a469", "courses/math-grade-7/u04-1/ticket-47.md": "33f4ca1ef6b3f193", "docs/courses/math-grade-7/u04-1.md": "1bc3ad9f6301e5d1"}} -->
