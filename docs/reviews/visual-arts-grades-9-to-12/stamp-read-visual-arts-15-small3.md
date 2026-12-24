STATUS: PASS
Line: unit visual-arts-grades-9-to-12 15

**This is a small-change read of the second reader's 11 swaps only.** Read: my own diff of the live s15.md against `tmp/r2-read2-va15/before-fix2.md`, each changed line, and every line it touches. This reader also wrote the 24 swaps before these, so this is a check of the 11, not a fresh read of the plan. All 11 are right. One rare case is left, with an optional swap.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s15.md:219 | SOFT | owed work | A student who misses day 475 and then sits on day 478, or is away through day 478, could meet the late self-score on day 479 or 480, the year-end check. | "that is not the student's sitting, nor day 479 or 480, before the student sees a mark;" (`tmp/r2-read-va15/fix3.py`, 1 swap, tried on a copy; the check passes) |

Counts: 0 FIRM, 1 SOFT.

For the layer above: none
For the layers below: none

Checked:
- **Late self-score (219):** 8 + 37 = 45. The unfinished part of the step goes on the next day present, as the line under the table says. It never falls on the day of the sitting.
- **Day 465 (193):** 4 + 30 + 4 + 3 + 4 = 45. The plans are no longer collected that day, so none has to come back: students still have them for the test hang on day 468. On the shorter path the page collected on the day that joins 465 to 467 is the comparison, back on the day that joins 468 to 470. The evening table has no row for plans until day 469, which agrees. The teacher sees every change in class, so sensitive wording can still go to the second adult (210).
- **Labels of day 462 (268):** F is the register's letter for a label with no choice line, and "the part left out" covers title, name, material and idea. E, a wall that differs from the plan, no longer appears there.
- **Sheet C (128):** the foundation's page, from the copy saved for the first read, says a city-wide network of 20 sites managed by the utility, and calls it the municipal water utility. "Run by the water company, which belongs to the city" rests on that word "municipal". The key agrees with the card. Both links are now in field 10 (377), "field 10" points there, and Medellín is on the sensitivity read (380).
- **Cuts (81, 233, 257):** nothing a teacher needs is lost. Day 478 is still named as the last try, with marks closed by day 480, and the evening table still gives every return day.
- **Clocks:** only day 465's line changed, in a label and not a number. Every other clock is as it was when each was added to 45 in the first read.

Not checked: anything the 11 swaps do not touch; no page was opened again.

unitplan.py check: 0 failures on s15.md, as it stands and with the optional swap.

<!-- read-hashes {"unit:visual-arts-grades-9-to-12:15": {"docs/courses/visual-arts-grades-9-to-12/s15.md": "c81830cb4e60ab0d"}} -->
