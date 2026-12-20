STATUS: PASS
Line: delta unit:computer-science-grade-1:2
RIPPLE: none

s02.md changed in three places. (1) Item 4 (E1-ALG-ML-02, day 13) now prints two result strips per machine in shuffled order, each with the machine's icon. For the book chooser and the fish picture maker, the outputs on the second strip are reversed. For the lamp and the adder, the second strip shows another unchanged pair (both dark, or both one too high). The prompt is now "Circle machines where both results follow the examples", and the key requires the book icon on boat then train, the picture icon on stripes then spots, and neither fixed machine. A reversed link misses. (2) The day 13 minute plan now secures the sort and gives the reason prompt during minutes 3 to 8, gives 9a at minute 8, then secures choices and reads 9b within that minute, with solo work from 9 to 26. (3) The 25-minute path gives day 13 one minute for 9a and the 9b reveal, then hears four groups in 12 minutes. Day 14 runs: sound point and fresh ticket placement (1), the deferred table's item 7 (3), model (5), pairs (9), retries (4), pack (3), with ribbons reserved for retries.

What I checked:
- Item 4 still meets the days.csv day 13 goal and the scope: circle the two pattern-finders out of four machines, one that chooses and one that makes. The strip requirement tests the same idea more strictly, so it does not test less.
- The item 4 logic is sound. Each fixed machine has no strip whose results follow the examples, and each pattern-finder has exactly one.
- Minutes add up. Day 13 at 30 minutes: 3 + 5 + 1 + 17 + 4. Visits take 5 × 3 = 15 of the 17 solo minutes, and 6 children × 30 s = 3 minutes per table. Day 13 at 25 minutes: 3 + 5 + 1 + 12 + 4 = 25. Day 14 at 25 minutes: 1 + 3 + 5 + 9 + 4 + 3 = 25. The 13 work minutes hold 5 tables × 2.5 minutes, and the deferred table takes 6 × 30 s = 3 minutes.
- The day 13 phases still fit the days.csv minute plan: 0 to 3, 3 to 8, 8 to 26 alone, last four to collect.
- The layer below already matches. Section plan u02-1.md lines 67, 75, 87 and 115, items.csv s02-E4, s02-E9a and s02-E9b, d013.md (18-minute block opening with the shared drawing, then Our work), and machines.md (two strips, "circle the icon only on a matching strip").
- No em dashes, no product names, US spelling.
- `unitplan.py check computer-science-grade-1` passes.

Verdict: PASS, with two SOFT points on wording.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-1/s02.md:101 | SOFT | clarity | "Day 14: sound and fresh ticket placement (1)" leaves "sound" unexplained. It is the compressed device-parts retrieval that days.csv day 14 opens with (the section plan's "sound point", where the class points to the microphone), but the unit plan never says so. | Replace "sound and fresh ticket placement (1)" with "device-part retrieval (point to the part that takes in sound) and the deferred table's fresh ticket placement (1)". |
| docs/courses/computer-science-grade-1/s02.md:97 | SOFT | layer fit | 9b is now read aloud to everyone at minute 8. days.csv day 13 lists the rule scene among the "picture-only items done alone". Reading the prompt once is a direction for non-readers, not a shared answer, so the day still runs as the row describes. The wording just differs. | None needed. Optionally add "(the prompt only; children answer alone)" after "reading 9b aloud". |

Counts: 0 FIRM, 2 SOFT.
Fixed and re-checked: none
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:computer-science-grade-1:2": {"docs/courses/computer-science-grade-1/s02.md": "9b03cf9a14f76f33"}} -->
