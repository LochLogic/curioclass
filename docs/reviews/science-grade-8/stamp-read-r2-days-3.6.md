STATUS: PASS
Line: days science-grade-8 73-74

## What I checked
All eleven pages in courses/science-grade-8/u03-6/, the section plan, s03.md, and the day 73 and 74 rows of items, wrongs, days, handbacks, materials, hard-to-see, errors, source-map and ledger. I solved T1 to T4, the practice and X74 from the printed words before I opened the scoring pages, the plan or the item rows. My answers match the keys. Days 53 to 72 were searched for where each scored part is taught.

- **Print.** Every page was printed and looked at. Day 73, day 74, sheet 2, the four cards, the answers and both scoring pages take two sides each. Nothing is cut off, and the writing room is enough. `print_check.py` gives 0 failures for days 73 and 74. `kit21.py check` gives 0 failures, and so does `chk.py` on this folder.
- **Drawings, measured.** Card A: 40 units to 1 centimeter, so the gap before is 3 and after is 2. Card F: the points stand at 10, 6, 4 and 3. Card C: force arrows point out for the same kind and in for different kinds, and each hand arrow is against the force. Scoring page, item 3: arrows out, in, and down with up; the bars are higher in pictures 2, 1 and 2; no loop holds a hand.
- **Physics and safety.** The stored energy is right for all three pairs and all cards, and it belongs to the pair. The latch numbers are called a model. No magnet, tape or cell is out, and nobody is asked about an implant.

## Scoring, the three places side by side
| Paper | Scoring page | Section plan | items.csv (`steps`, with wrongs.csv) | Same? |
|---|---|---|---|---|
| Item 1, blank | 0 new | 0 new | 0 new | yes |
| Item 1, (b) with one field, (d) with no result | 2 of 4 | 2 of 4 | 2 of 4 | yes |
| Item 1, true weakness that the table did not check | (c) earns, (d) for the real change | same | same | yes |
| Item 2, blank | 0 | 0 | 0 | yes |
| Item 2, nothing about what is kept the same | loses the first point of each such row | a filled third box is asked for; no line on an empty one | same as the scoring page | yes |
| Item 2, "everything else the same" in every row | one point off in all, k | same | same | yes |
| Item 2, "the same current" in rows 1 and 3 | counts as the k | "names nothing there" | names nothing, like "everything else" | yes |
| Item 2, two things changed in row 2 | 1 of 2 | 1 of 2 | 1 of 2 | yes |
| Item 2, row 1, "Why does the pull grow when the gap grows?" | 1 of 2 | 1 of 2 | 1 of 2, in wrongs.csv only | yes |
| Item 2, right | 12 | 12 | 12 | yes |
| Item 3, blank | 0 | 0 | 0 | yes |
| Item 3, loops in one picture of every pair | one point off in all | same | same | yes |
| Item 3, both arrows in one picture, one arrow in the other | one point off in all | same | same | yes |
| Item 3, one arrow alone in both pictures | no arrow point | same | same | yes |
| Item 3, arrows wrong, sentence follows | only the arrow point | same | same | yes |
| Item 4, "The spring stops it" with a right first stage | 2 of 4 | 2 of 4 | 2 of 4 | yes |
| Item 4, "The motion energy goes into the spring" | last two points | same | same | yes |

I found no paper that earns a different score in two places.

## Findings
| file:line | FIRM or SOFT | issue | exact words that mend it |
|---|---|---|---|
| scoring-sheet-1.md:13, part (a) | SOFT | The class learned "a magnet's field" (d053.md:46). No student page or teacher line of days 47 to 72 says "magnetic field" to students as the name of a kind. The likeliest right answer has no ruling. Nothing in the key marks it wrong, so this is not hard. | After "“Static electric” is right.": "“The field of the magnet” or “a magnet’s field” is right for the needles." The same words fit s03-T2 `steps`, part (a). |
| d074.md:14 | SOFT | The Warm-up (line 38) gives an answer sheet for item 1 to a student who wrote the day 66 items on day 72. The materials do not name it. | At the end of `materials`: "Only for a student who wrote the day 66 items on day 72: Answer sheets for item 1 and item 2." |
| materials.csv:132 | SOFT, a nicety | The same sheet has use days 67 and 68, and a note for days 69 to 72. Day 74 is missing. | Add to the note: "The item 1 sheet goes on day 74 to a student who did it on day 72." |
| materials.csv:151 | SOFT, a nicety | The repair card is used on days 74 and 75. A student absent on both days gets it on day 78 (opener.md:64, handbacks.csv:184). | Use days "74 75 78". |
| d074.md:81 | SOFT, a nicety | At home, side 2 of the answers is shown, but side 1 is not, so the fresh try is not checked. | After "alone.": "Show side 1 of the answers between the two." |
| scoring-sheet-2.md:25 | SOFT, a nicety | "Has its loop" does not say if a wrong loop in one picture (one that holds a hand) counts as a missing one. The three places use the same words, so they do not clash. | None needed. If wanted: "A wrong loop in one picture counts as a missing one." |

FIRM: 0. SOFT: 6, and four of them are only niceties.

## Exits and check: taught where, given away where
| Item | Taught | Given away? |
|---|---|---|
| T2 (a) | d053.md:46 a magnet's field; d064.md:59 electric field | no |
| T2 (b) | days 54 and 64, own readings across a gap | no |
| T2 (c), (d) | d055.md:45 and d065.md:46 to 63, own box 4 | no; the records are meant to be used |
| T1 | days 63, 64, 65, 69 and 70; X69 and X70 ask for the same kind of plan | no; no latch numbers before day 73 |
| T3 | days 60, 65, 71 and 72 | Item 2 says which charges pull. Sheet 1 is collected before sheet 2 is out. No |
| T4 | d060.md, d061.md, and d068.md:39; stretched band d048.md:38 | no |
| X74 (a) | days 55, 64 and 65; cards A and E | new case; cards are away |
| X74 (b) | d061.md:63, d068.md:39; card H | A student with letter H has the mended bumper answer on the same page. It is a new case, so a small point with no edit |

## The absent students, and every sheet's way back
- **Day 73 only.** Whole check on day 74 from the bell, in another room, or in the hall with the door reading at 0, 6, 24 and 42 minutes. The teacher can do this from the parts of day 74. Paper read that night, item 2 rows 1 to 3 the same night, card and day 72 exit ticket home on day 75.
- **Day 74 only.** Card and ticket home on day 75. The exit ticket is not made up.
- **Both.** Course check on day 75; items 2 and 3 on day 76 in 36 minutes, so the student is back for the readiness check at minute 40; items 1 and 4 on day 77 in 14. All six rows are scored on day 77, item 1 on day 78, item 4 on day 79, item 3 on days 80 and 81. Each paper exists before its night. Card home on day 78.
- **Records.** With the teacher until day 78, into the folder on day 79. Sheet 1 goes back on day 79, sheet 2 on day 82, the day 74 page on day 76. Plan, opener, handbacks.csv and materials.csv agree on all of these.

## Minutes, preparation and marking
| Day | Minutes | Preparation | Marking |
|---|---|---|---|
| 73 | 6 + 18 + 18 + 8 = 50 | 10 (2 + 2 + 5 + 1) | 15: one look at each paper, 30 seconds |
| 74 | 5 + 15 + 20 + 5 + 5 = 50 | 10 (5 + 4 + 1) | 15: item 2, rows 1 to 3, six ticks |

## Could a substitute teach this at 7 a.m. from this page?
- **Day 73: yes.** The four times, the paper on the desk for each, and "do not explain the science" are all there.
- **Day 74: yes.** Line 26 matches each letter and each item number to its card, and line 38 prints the right answer that is read.

## Browser checks
None. Both days are the course's own work.

## Not tested
The minutes have not been tried with students. Item 1 is the tightest: a long stem and four written parts in 6 minutes.

## For the layer above
Nothing hard. s03.md field 5 sets the 6 minutes of item 1.

<!-- read-hashes {"day:science-grade-8:73": {"courses/science-grade-8/u03-6/d073.md": "fcefe0d10cd5b250"}, "day:science-grade-8:74": {"courses/science-grade-8/u03-6/d074.md": "a6fd319649a807cc"}} -->
