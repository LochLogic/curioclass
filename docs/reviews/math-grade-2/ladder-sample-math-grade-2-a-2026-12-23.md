# Grade-close sample: math grade 2, set a

Days 4, 43, 72, 112 and 136, read cold on 2026-12-23 by a fresh reader (Claude).

Result: PASS

## Days read

- `courses/math-grade-2/u01-1/d004.md`: 9 + 5 + 14 + 20 + 7 + 5 = 60 minutes. The math is right and the exit uses a new fact. A new teacher can run it.
- `courses/math-grade-2/u03-1/d043.md`: 5 + 5 + 15 + 24 + 6 + 5 = 60 minutes. The tool choice and the exit are sound. One spoken line about the meter can be pointed at the wrong strip.
- `courses/math-grade-2/u04-3/d072.md`: 5 + 5 + 8 + 2 + 3 + 32 + 5 = 60 minutes. All keys are right and both printed arrows are drawn to scale. The 32 minutes of checks are full, about two minutes a riddle, and match the unit plan.
- `courses/math-grade-2/u07-1/d112.md`: 5 + 10 + 8 + 5 + 20 + 5 + 7 = 60 minutes. The nine grids a pair cover every sum on the day. The exit asks for a count the class has not heard.
- `courses/math-grade-2/u08-1/d136.md`: 5 + 15 + 30 + 5 + 5 = 60 minutes. The pictures hold 17, 18 and 10 marks as keyed. One panel the page names is not on the sheet, but the student page has a box for that work.

## Findings

| Day | Severity | What is wrong | The exact fix | Stage that made it |
|---|---|---|---|---|
| 136 | SOFT | "Give ten to start again with the same six on the last panel and add a complete pair." `equal-parts-practice.md` has two change panels, one for taking out a pair and one for adding one object. Both are used by then. It is not FIRM because the student page has an empty box labeled "One more pair". | In `courses/math-grade-2/u08-1/d136.md`, change "with the same six on the last panel and add a complete pair" to "with the same six in the One more pair box on the student page and add a complete pair". | Day page |
| 136 | SOFT | P has six cues in five minutes, and "Give parity-record.md once to every child" spends part of them handing out paper. | In `d136.md`, Application: change "Put all work away." to "Put all work away. In the last minute give each child parity-record.md face down." In P: change "Give parity-record.md once to every child." to "Turn over parity-record.md." No minutes change. | Day page |
| 43 | SOFT | "A meter is the length of this checked long strip." The strip on the tables at that moment is the four-meter demonstration strip, so a new teacher could point to 4 m and call it a meter. | In `courses/math-grade-2/u03-1/d043.md`, change it to "A meter is the length of this checked meter stick." | Day page |
| 43 | SOFT | The materials line leaves out the "four-meter demonstration strip" that Before class, Teach and Together use. | In the `d043.md` materials line, change "Per class: private exit ticket key" to "Per class: four-meter demonstration strip, meter stick, private exit ticket key". | Day page |
| 72 | SOFT | "Give each child the practice copy", but Before class says only "a separate practice arrow from 41 to 47". No sheet prints it and the materials line does not list it, so a teacher may make one, not thirty. | In `courses/math-grade-2/u04-3/d072.md`, change "a separate practice arrow from 41 to 47" to "a practice arrow from 41 to 47 for each child". In the materials line, add "practice arrow from 41 to 47" after "blank paper tapes". | Day page |
| 112 | SOFT | "Partners swap between building and drawing on squared paper." Squared paper is not in the materials line. Day 116 does list it. | In the `courses/math-grade-2/u07-1/d112.md` materials line, change "extra hundred grids. Per room: private folders" to "extra hundred grids, squared paper. Per room: private folders". | Day page |
| 4 | SOFT | The materials line lists "the puppet", which the day never uses, and leaves out the "day 1 fact cards" the warm-up calls for. | In the `courses/math-grade-2/u01-1/d004.md` materials line, change "the puppet, large paper squares" to "day 1 fact cards, large paper squares". | Day page |

## Scored questions

I looked for each answer in the stem, the sheet, what the teacher says that day and what the child still holds. None can be copied.

| Item | My answer | Matches key | Taught |
|---|---|---|---|
| s01-X4 | Take one off 20 (14 + 5 = 19) | Yes | Day 4, one less than a double. The exit fact is new. |
| s03-X43 | Short ruler flat in the tin, zero at one end of the groove, spaces running to the other end | Yes | Zero start day 41, tool choice day 43 |
| s04-R | 29 spaces | Yes | Days 68 to 70 |
| s04-R-equation | 58 + 29 = 87 | Yes | Days 68 to 70 |
| s04-R-story | One person has 58, gets 29 more, now has 87 | Yes | Day 35, again on day 69 |
| s04-R-jumps | 58 to 78 to 87, right 20 then 9 | Yes | Day 68 |
| s04-Q9 | 48 and 51, or 49 and 50 | Yes | Two unknown parts, days 11 and 15 |
| s04-Q10 | 31 + □ = 48, 17 | Yes | Comparing, days 14 to 16; tapes and lines, day 70 |
| s04-Q11 | 62 − 43 = □, 19 | Yes | Days 14 to 16 and 70 |
| s04-Q12 | 28 + 16 = □, 44 | Yes | Days 14 to 16 and 70 |
| s04-Q13 | □ − 12 = 58, 70 | Yes | "Fewer" with the larger amount unknown, days 14 and 15 |
| s04-Q14 | □ + 17 = 82, 65 | Yes | "More" with the smaller amount unknown, days 14 and 16 |
| s04-Q15 | 54 − 21 = □, 33 | Yes | Days 14 to 16 |
| s04-Q16 | 55 + 12 − 21 = □, 46 | Yes | Two linked changes, days 34 and 35 |
| s04-X72 | A story that starts at 70, adds 25 to reach 95, then loses 9 to leave 86 | Yes | Two-change stories day 35, stories for a line day 69 |
| s07-X112 | 890 − 350 = 540 sheets, 54 packs | Yes | Day 112. The class hears 56 tens for 870 − 310, a different question. |
| s08-P | 17 dots: eight pairs and one left. 18 dots: nine pairs | Yes | Days 133 and 134 |
| s08-P-spare | One dot on A, none on B | Yes | Days 133 and 134 |
| s08-P-label | A odd, B even | Yes | Day 134 |
| s08-P-twos | 2, 4, 6, 8, 10, 12, 14, 16, 18 | Yes | Day 134 |
| s08-P-equation | 9 + 9 = 18 | Yes | Day 135 |
| s08-P-reason | The new pair puts one on each side, so the sides still match and none is left | Yes | Day 135, practiced on day 136. That work is put away before P. |
| s08-X136 | 10 + 10 = 20 | Yes | Day 135 |
| s08-X136b | Each stamp has a match on the other strip, so none is left, at any matching length | Yes | Days 135 and 136 |

I also worked every practice question on the five days. All match their keys.
