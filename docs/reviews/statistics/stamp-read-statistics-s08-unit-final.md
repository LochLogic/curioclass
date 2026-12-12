STATUS: PASS
Line: unit statistics 08

I read docs/courses/statistics/s08.md in full, rendered with its data facts (plan_facts.py), and checked it against the frame (the course bullets, the unit 8 row, Seams, Models carried, Source map rows 8.x, 9.6 and 10.x, Course-level checks), the scope's unit 8 section and course-level lines, days.csv days 117 to 135, the progression rows stat-one-mean, stat-paired-data and stat-two-means with alg2-experiments-significance one hop back, and CUR-ST.16 to CUR-ST.18. Sections, kinds (10, 3, 4, 1, 1), codes (including CUR-ST.13 returning on day 123), the day 130 retrieval task (10 minutes), practices (MP5 days 121 and 131, MP2 day 126), the coin and station data designs, and test and interval agreement with the endpoint convention all agree with the layers above. The day list matches days.csv word for word. I recomputed every number in the sitting and the retrieval prompt, and all of them are correct. Every part of the three outcomes is assessed. Day 134 and day 135 each add to 50, and the weighing logistics fit (15 pairs, 3 scales, 10 minutes). Verdict as found: PASS, with no FIRM and some SOFTs.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/statistics/s08.md:58 | SOFT | time | The sitting fits its minutes (5 + 12 + 10 + 16 + 5 + 2 = 50), but it is tight: item 1 has three parts (a dot plot, an interval and a test, and skew) in 12 minutes, and item 3 is a full Welch write-up plus the agreement argument plus a design claim in 16 minutes. | Watch this at the key read. Printing the dot plot axis would save about 2 minutes. |
| docs/courses/statistics/s08.md:136 | SOFT | tools | Field 8 names box-plot on days 128 and 129, as the frame's Models carried and stat-two-means' model_in call for, but the days.csv tools cells for those days omit it. | None in the plan; see For the layer above. |
| docs/courses/statistics/s08.md:140 | SOFT | wording | "three borrowed 0.01 gram scales (about $45 together)": a borrowed scale has no cost, while the frame counts $45 to buy them once. | Write "three 0.01 gram scales, bought once (about $45 together), or borrowed". |
| docs/courses/statistics/s08.md:134 | SOFT | field 8 | The course TOOL-ASKS.md does not exist, so field 8 has no link to it. | Add the link when the lead creates the file. |
| docs/courses/statistics/s08.md:52 | SOFT | sensitivity | The frame asks for a list of the people and places in the unit's problems. Colorado, Oregon, the US stations, the regions and Milwaukee's listing are named but not gathered in one list. | Add one line listing them. |
| docs/courses/statistics/s08.md:162 | SOFT | source | days.csv names "a published listing of home prices from the base's lab". The plan picks Milwaukee's 2026 city listing, a reasonable pick but not verified here. | Source to check: confirm that the listing exists and its date before printing. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: in data/plans/statistics/days.csv, add "box-plot" to the tools cell of day 128 (to read "dot-plot; box-plot; simulation applet (device per pair)") and of day 129 (to read "box-plot; number-line; scientific calculator"). The frame's Models carried (box-plot used again in unit 8) and stat-two-means' model_in already place it. This is a small, additive change, and the unit plan is not wrong without it.
For the layers below: the 8.x section plans should fix the practice tolerance (0.03 gram, labeled invented) for day 120, give the Welch degrees-of-freedom convention (round down, one row throughout), and give day 132's two-proportion reuse of the Colorado and Oregon counts from the 10.5 lab. Generator note for the lead: plan_facts.py renders "Standards files: ." empty, "code not found" for the CUR-ST codes, and "Illustrative Mathematics K-12" as this course's base text.

Checked:
- Header, sections, kinds and weeks.
- The day list compared with days.csv column by column (no drift).
- Retrieval only, on day 130, matching the scope and Seams, with 10 earlier-course minutes counted; no readiness check.
- Every key recomputed: timers mean 62, s 3, SE 1, t* 2.306, interval (59.694, 64.306), t = 2; drawers changes sum 18, mean 2, s 1.5, SE 0.5, interval (0.847, 3.153), t = 4; felt SE √2, Welch df 36.9 used as 36, t* 2.028, interval (1.13, 6.87), t 2.83; sampling fractions 1%, 2%, 2% and 3.1%; gliders 2.8% and 33%.
- The frame's agreement requirement (zero inside, outside and at an endpoint; compare unrounded values; reject only for p below 0.05).
- Out of scope respected: pooled t, known-spread two-mean test, analysis of variance.
- Coin stocks: 15 of 150 at 10%, 1982 excluded, the 2.50 gram specification.
- Cost 43 + 3 + 45 = $91, under $150. Devices with no accounts. The paper path.
- The home listing used for conditions only. The family note with the 18 and older line. Credit lines. Language frames by section.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:statistics:8": {"docs/courses/statistics/s08.md": "aec0fde0caaa0a22"}} -->
