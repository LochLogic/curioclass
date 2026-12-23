STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:6
RIPPLE: yes: section 6.1, days 60 to 67 and their items. All of these already carry the new rule. Days 68 and 69 need a look (see below).

The unit plan now uses the course scale words and one rule: shown for full evidence, shown with help for incomplete or prompted evidence including a late stop, not yet seen when none is shown, open when evidence was not collected. It matches frame.md:67 to 68, scope-and-sequence.md:51, DEFAULTS.md and the days.csv row for day 66. The day 66 paragraph now takes item 1 before any move is shown, and its minutes work. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s06.md:42 | SOFT | Item 2 offers a comparison to a child who felt no change but does not say the mark stays open. The record sheet and items.csv do. | Old: "If a child felt no change, offer a safe rest-to-movement comparison on the respond day." New: "If a child felt no change, leave the mark open and offer a safe rest-to-movement comparison on the respond day." |
| docs/courses/physical-education-grades-k-to-2/s06.md:73 | SOFT | The marking paragraph allows a fresh turn for missed evidence but does not say to leave it open. Lines 45 and 47 do. | Old: "Allow a fresh turn for evidence the teacher missed." New: "Leave evidence the teacher missed open and allow a fresh turn." |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: 
- courses/physical-education-grades-k-to-2/u06-1/d068.md:13 and courses/physical-education-grades-k-to-2/u06-1/d069.md:13 (year-end check pages kept in this folder) still print the old rule. Old: "Mark live as shown, shown with help after prompting or not yet seen." New: "Mark live as shown, shown with help for partial or prompted evidence, or not yet seen." Both pages reuse the day 66 stop, so a late stop would carry in under one rule and sit beside marks made under another.
- Outside unit 6: docs/courses/physical-education-grades-k-to-2/u07-1.md:21 ("Reserve help for actual prompting on a supported try") and line 13 or 14 or 15 of d071 to d080 ("shown with help after prompting") also disagree with frame.md:67 to 68 and with s07.md:45. For unit 7's own read.
Checked:
- Day 66: 2 + 4 + 18 + 4 + 2 is 30. A group visit is 50 + 60 + 50 + 20 seconds, 3 minutes. Each knowledge prompt is 45 + 5 seconds.
- One spoken item 1 reply per group is heard while four sign, so the teacher never listens to two speakers at once.
- Day 67: 3 + 4 + 17 + 4 + 2 is 30.
- Safety: field 8 did not change. The rewritten day 66 paragraph keeps a lane or spot for each child, short turns with one lane, and other groups moving in view of the teacher at no-equipment stations. Medical rest still leaves the freeze and body-change marks open.
- The error register and errors.csv rows A to D agree with the new sample answers.
- The changed lines on disk match the change file. unitplan.py check: PASS for s06.md.

Fixed and re-checked: none. This reader edits nothing.

<!-- read-kind delta -->
<!-- read-hashes {"unit:physical-education-grades-k-to-2:6": {"docs/courses/physical-education-grades-k-to-2/s06.md": "3ec6790a132b0502"}} -->
