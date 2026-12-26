STATUS: FAIL
RIPPLE: none
Nodes read: day:english-language-arts-grade-3:125, day:english-language-arts-grade-3:127, day:english-language-arts-grade-3:132, day:english-language-arts-grade-3:136, day:english-language-arts-grade-3:137, day:english-language-arts-grade-3:138, day:english-language-arts-grade-3:139, day:english-language-arts-grade-3:140, day:english-language-arts-grade-3:143, day:english-language-arts-grade-3:154, day:english-language-arts-grade-3:155, section:english-language-arts-grade-3:4.1, section:english-language-arts-grade-3:4.2, section:english-language-arts-grade-3:4.3, section:english-language-arts-grade-3:4.5, section:english-language-arts-grade-3:4.6, section:english-language-arts-grade-3:4.7, section:english-language-arts-grade-3:4.8, section:english-language-arts-grade-3:4.9, unit:english-language-arts-grade-3:4
Nodes failed: section:english-language-arts-grade-3:4.4

| Place | Level | What | Exact fix |
|---|---|---|---|
| docs/courses/english-language-arts-grade-3/u04-4.md, line 24 | FIRM | Sends day 154 to the "day 138 story strip". The strip is now on day 139 in d139.md, u04-5.md and s04.md, so the plans disagree. | "day 138 story strip" to "day 139 story strip" (in the subs file) |
| courses/english-language-arts-grade-3/u04-5/d139.md, Before class | SOFT | Sorts only the day 137 answers, but recall also returns the day 138 word answers. | "Sort the day 137 card answers and the day 138 word answers, with feedback, for the second look." |
| courses/english-language-arts-grade-3/u04-5/d139.md, leans_on | SOFT | Omits the C137 text and d137.md, though the page uses both. | Add courses/english-language-arts-grade-3/texts/g3-u4-c137.md and courses/english-language-arts-grade-3/u04-5/d137.md |
| courses/english-language-arts-grade-3/u04-5/opener.md | SOFT | Says the short tasks were made on days 137 and 138; some are now on 139. | "made on 137 and 138" to "made on 137 to 139" |
| docs/courses/english-language-arts-grade-3/u04-5.md, line 181 | SOFT | "Still to make: the exit cards, the C137 card and story strip" looks stale; the card and strip are written. Not a changed line. | Drop the made pieces from the list |
| docs/courses/english-language-arts-grade-3/s04.md, line 97 | SOFT | Heading is "Channel checks"; the printed card says "Channel Checks". | "Channel Checks" |
| data ledger.csv, u04-5, day 138 strip row | SOFT | Still names the narrator strip on day 138. | Move the row to day 139 |

## Whole reads: days 137, 138, 139, 140 and 154

- Minutes add up. Day 137: 5+2+3+40+5+5 = 60. Day 138: 5+8+7+30+5+5 = 60. Day 139: 5+5+5+30+10+5 = 60. Day 140: 5+5+5+35+5+5 = 60. Skills on each: 3+9+8+7+3 = 30. Day 154: 10+20+5+15+10+10+15+5 = 90. Its last 5 minutes are tight but fit.
- Children work alone on the C137 asks. The glossary first prints on day 139, and day 138 tells the teacher to give no meanings.
- Card and small index agree with d137.md and s04.md. Materials name the card on 138 and 139, and day 154 holds the pages from 137 to 140.

## Carried from the key read, not a listed node

- s04-X135 (day 135) is a blocking key fault: the partly sample "Check it." fully answers the question, since the key accepts "check". Fix in the fixes file. s04-X141 has a small steps fix there too.

## Not checked

- Days 125, 127, 132, 136, 143 and 155 and the nine section plans were read at their changed lines, not whole.
- Outside sources, drawn figures and rendered pages were not checked.
- The diff also holds unit 3 plan rows and c2 items for days 157 to 160. These are outside the node list and were not judged.
- No dedicated search was run for em dashes; none was noticed in the changed lines.
- I had read these pages after the key read, so this is not a blind read.
