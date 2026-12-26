STATUS: PASS
Line: days science-grade-8 47-52

FIRM 0, SOFT 10. No soft point blocks a day.

## What was checked
- Every page of days 47 to 52: teacher pages, student pages, exits, answers, drawings, repair box, opener, magnet notice, coil record. The day rows of days, items, wrongs, errors, handbacks, materials, hard-to-see and ledger were read against them.
- The right copy: the "Write the start date" line is in opener.md once. kit21.py check: 52 days, 0 failures. chk.py: 0 failures in the pieces.
- All six days built and printed, and every page looked at. Student pages are 2 sides, exits 1 side, readable, no overlap.
- Every key solved from the printed page. All agree.
- Printed record: rows for days 47, 49, 50, 51 and 52, agreeing with the notice, opener, plan and keys. Day 48 has no coil or magnet test.
- Coil rules on the home pages: days 47, 49 and 51 each carry the resistor, the two seconds and the stop for warmth. Day 52 uses no coil at home.
- Day 51 Groups: goggles 1, carts 7, three visits at 2.5 minutes 7.5, so 15.5 of 16 minutes. Tight, with a stated fallback (copy another group's result). Day 52 Groups: five releases in 9 minutes fits.
- Magnet safety, days 51 and 52: sponge on both ends of each block, only the cart is turned on day 52, goggles on. Holds.
- Compass claim calculated (not tested with equipment): about 24 microtesla from the coil at 3 cm against about 20 for Earth, so the needle turns about 50 degrees. Holds.
- Hand-backs: every row to days 47-52 has a place on its page. No page asks a student about an implant.

## Findings
| file:line | FIRM or SOFT | issue | exact words that mend it |
|---|---|---|---|
| d049.md:65 and the s03-P49-3 key in items.csv | SOFT | Winding and clip direction differ by table, so a true reading can be the reverse of the key. The key to P51-4 already allows this. | "At some tables the two directions are swapped, because the coil was wound or joined the other way. That is right too." |
| d050.md:81 | SOFT | The no-magnets route reads results from the answer key; the notice and plan promise the printed record. | "With no magnets, use the day 50 table on side 1 of the printed coil record, after everyone has guessed." |
| d050.md:18 | SOFT | leans_on omits the record that the print line names. | add `courses/science-grade-8/u03-1/coil-record.md` |
| d050.md:85 | SOFT | Kitchen things do not match the printed table, and question 5 needs the coil row. | "Write their names over the names in the table. For the coil, use the day 50 table on side 1 of the printed coil record." |
| d051.md:31 | SOFT | The safety line omits the stop rule that days.csv has. | add "Stop for warmth or a loose magnet." |
| d047.md:88, d051.md:84 | SOFT | At home lacks goggles; d049.md:85 and the opener have them. | "Everyone wears goggles." |
| d051.md:84 | SOFT | At home names two magnets but no cart, and question 2 asks what the cart did. Magnets near the compass would spoil it. | "Tape one bar magnet to a toy car, and put a sponge on the other. Move both magnets half a meter away before you use the compass." |
| d052.md:88 | SOFT | At home puts both magnets on cars; the page speaks of a fixed magnet. | "Tape one bar magnet to a toy car. Hold the other still, with a sponge on its front." |
| d052.md:25 | SOFT | Nothing says how the fixed magnet is held. | "Tape each block to the table at the start of its lane." |
| magnet-notice.md | SOFT | The footer alone prints on side 2. Test print without the sentence: 1 side. | cut "The unit ends on day 74." and "La unidad termina el día 74." |

The teacher pages sit at 766 to 800 words, at or just under 800, so added words may need a trim. The home lines have room (76 to 102 of 170).

## Exit table
| exit | taught where | given away where |
|---|---|---|
| X47 | d047 Launch and Teach (54-58) | nowhere |
| X48 | d048 Teach steps 1-3 (46-48) | not copyable; a new case of a line said that day (small point, no edit) |
| X49 | (a) d049 Groups; (b) Launch (45) and P49-5 | nowhere |
| X50 | d050 Launch (46) | nowhere |
| X51 | (a) d051 Teach and Groups (45, 49-51); (b) Teach (45) and P51-3 | nowhere |
| X52 | (a) d052 Teach steps 1-2 (45-46); (b) step 4 (51) | not copyable; a new case (small point, no edit) |

## Each day
| day | minutes | preparation | marking |
|---|---|---|---|
| 47 | 50 (6+10+9+12+5+5+3) | 15 | 15 (unit 2) |
| 48 | 50 (6+11+10+13+5+5) | 8 | 15 (unit 2) |
| 49 | 50 (6+5+15+10+5+5+4) | 15 | 15 (unit 2) |
| 50 | 50 (6+10+11+9+5+5+4) | 10 | 15 (unit 2) |
| 51 | 50 (6+5+16+9+5+5+4) | 15 | 15 (unit 2) |
| 52 | 50 (6+10+9+10+5+6+4) | 10 | 10 (30 exits at 20 seconds, three piles) |

## Could a substitute teach it?
| day | answer | what decides it |
|---|---|---|
| 47 | yes | "Set up the swing card, the magnet and the power clip as the opener shows, and try them" (d047.md:27); the opener gives the build and the fix if nothing moves. |
| 48 | yes | "Nobody handles a magnet today, and everything is drawn." |
| 49 | yes | "If no table is ready at minute six, take the day 47 swing card to the slowest table" (d049.md:55). |
| 50 | yes | "Anyone may use the printed coil record at a table two meters away, with no reason given." |
| 51 | yes | "If a test fails, the group copies another result." |
| 52 | yes | "If the cart does not move, start 1 centimeter closer. Then use side 2 of the printed coil record." (d052.md:62) |

## Browser checks
Read through a fetch tool that summarizes a page, not in a browser.
- https://openscied.org/instructional-materials/8-3-forces-at-a-distance/ : opens, and the title is Unit 8.3, Forces at a Distance. The tool found no licence stated on the page, so "CC BY 4.0" in opener.md:6 and coil-record.md:6 still needs a look in a browser.
- The American Heart Association page on devices that may interfere with ICDs and pacemakers (sources.csv 047A): gives 6 inches for magnets. The notice's 15 centimeters (6 inches) agrees.

## For the layer above
- No fault found in s03.md that needs a change.
- Day 53 must hand back s03-X52 and take the not-yet pile.
- The build prints "No exit question" for days 53-74. Those days are not written yet; it is not a fault here.

<!-- read-hashes {"day:science-grade-8:47": {"courses/science-grade-8/u03-1/d047.md": "5deffe68587a009e"}, "day:science-grade-8:48": {"courses/science-grade-8/u03-1/d048.md": "2aa2464dae915639"}, "day:science-grade-8:49": {"courses/science-grade-8/u03-1/d049.md": "ff764f70c53306bc"}, "day:science-grade-8:50": {"courses/science-grade-8/u03-1/d050.md": "81e9a0da3e2dadc3"}, "day:science-grade-8:51": {"courses/science-grade-8/u03-1/d051.md": "a324140fb1358a81"}, "day:science-grade-8:52": {"courses/science-grade-8/u03-1/d052.md": "ab32b55b367c21cb"}} -->
