STATUS: PASS
RIPPLE: none
Nodes read: day:english-language-arts-grade-3:25, day:english-language-arts-grade-3:48, day:english-language-arts-grade-3:51, day:english-language-arts-grade-3:52, day:english-language-arts-grade-3:53, day:english-language-arts-grade-3:65, day:english-language-arts-grade-3:71, day:english-language-arts-grade-3:76, section:english-language-arts-grade-3:1.5, section:english-language-arts-grade-3:2.2, section:english-language-arts-grade-3:2.3, section:english-language-arts-grade-3:2.4, section:english-language-arts-grade-3:2.5, section:english-language-arts-grade-3:2.6, section:english-language-arts-grade-3:2.7, section:english-language-arts-grade-3:2.8, section:english-language-arts-grade-3:2.9, unit:english-language-arts-grade-3:2

This status covers the page text only. The unit 2 key did not close clean: `close` printed "fail (39 of 41 items in this run marked read)". The two faults (rows 1 and 2) sit in items.csv scored steps and samples; no page or card changes when they are fixed. Unit 1 closed "pass (5 of 5 items in this run marked read)".

| # | Place | Severity | What | Exact fix |
|---|---|---|---|---|
| 1 | items.csv, s02-A55 (day 65) | FIRM, key row, for the lead | A scored step asks for "until the rains return". The question asks only what the frog does when the ponds disappear, so "It stays buried." loses credit. | Steps: `writes it stays buried underground (until the rains return is welcome, not required) \| the support used is recorded (shown, shown with help, not yet seen)`. Samples: `It stays buried underground until the rains return. \| It hides. \| Its burying makes the ponds dry.` Keep the question and answer. |
| 2 | items.csv, s02-A45v2 (day 60) | FIRM, key row, for the lead | Step 2, "young frogs return, young toads do not", marks short a right answer that u02-6.md gives as its own key (frogs stay near the pond, toads leave the water). | Step 2: `young frogs stay near the pond or return to it, young toads go to the woods or stay on land` |
| 3 | u02-3.md, day 48 exit | SOFT, fixed | Said "with more and a form that fits"; d048.md says "more or most". | Now "with more or most and a form that fits". |
| 4 | u02-3.md, day 48 draft step | SOFT, fixed | Lacked the line d048.md has on the comma after said. | Added "If the speaker comes first, the comma goes after said, before the opening speech marks." |
| 5 | u02-9.md and s02.md, day 75 L.3.1g rows | SOFT, fixed | "Meets" showed sentences without than; the item asks for than and scores such a sentence partial. | Now "This stick is longer than that one. One otter swims more slowly than the other." |
| 6 | items.csv, s02-A58, and item-sheet-day-65.md item 10 | SOFT, not changed | "Panel C: What does prey mean in Panel C?" names the panel twice. s02-A71 does the same with its panel. | "Panel C: What does prey mean?" in the row and on the sheet together. |
| 7 | items.csv, s02-A99 | SOFT, not changed | The question asks for than; the scored step does not name it. | Step 1: `more slowly, less slowly or slower, with than, in a correct form for two` |
| 8 | item-sheet-day-71.md, intro line | SOFT, not changed | "Items 1 to 4 are about your own day 71 paragraph" leaves out item 5, the sketch beside that paragraph. | "Items 1 to 5 are about your own day 71 paragraph; write them on your paragraph page." |

Files I changed: docs/courses/english-language-arts-grade-3/u02-3.md, u02-9.md and s02.md (rows 3 to 5). No CSV changed. Rows 3 to 5 change plan files inside the nodes above, so hash them as they stand now.

Checked and found in agreement: the changed exits and items against their cards, sheets, day pages and plans; part minutes on the listed days; the day 53 cold paragraph kept back at school and at home; the day 65 sheet numbers; the single day 76 audit sheet for the room; the day 71 panel on the student page. No fix gives an answer away or drops a question below its goal.

Not checked: pages of days outside the list (45, 46, 54 to 64, 66 to 70, 72 to 75) beyond the lines the diffs change; unit 3; standards wording against the published text; links and credits; no gate or lesson check was run.
