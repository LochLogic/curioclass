STATUS: PASS
Line: delta unit:health-grades-k-to-2:11
RIPPLE: none

Read the diff of s11.md, then the whole unit plan, section 11.1, its pieces and the data rows. The new greetings and replies are kinder and closer together, so the wrong lines now test care rather than rudeness. Item 1 no longer says the aunt takes care of Imani, so item 2 is not answered by the scene. The errors, mark scale and day 53 exit match the section. The packet shows no parent diff.

| Where (file:line) | FIRM or SOFT | Finding | Exact fix |
|---|---|---|---|
| docs/courses/health-grades-k-to-2/s11.md:41 | SOFT | The stem names "her aunt", and the rule that repeating it is not enough lives only in items.csv. | Add "Repeating 'her aunt' alone is not enough." |
| docs/courses/health-grades-k-to-2/s11.md:42 | SOFT | "Which reply lets Jay join in now?" points at the answer, since the other line says "when it's done". | "Which reply fits what Jay asked?" |
| docs/courses/health-grades-k-to-2/s11.md:102 | SOFT | The day 53 times (5, 8, 7, 3, 5, 2) are not the section's and leave out the solo try. | "5 warm-up, 7 story and model, 8 pairs, 5 solo and self-check, 5 exit." |

**Counts.** FIRM 0, SOFT 3.

**For the layer above.** scope-and-sequence.md:45 still labels unit 11 "(sensitive)" while lines 127 and 288 call it an ordinary unit.

**For the lower layers.** wrongs.csv:400 misses the "her aunt" rule that items.csv:510 has. This is a data copy, not a result of this unit change.

**Checked.** Day 54: 3+12+7+6+2 = 30. Scan 30 x 6 seconds = 3 minutes. After class 30 x 40 seconds = 20 minutes. Response 2+4 = 6. Items 1 to 4 and the errors match items.csv and u11-1.md.

| Question touched | Taught at | Where I looked | Result |
|---|---|---|---|
| 53, sign and reason | s11.md:14 | s11.md:88, library.md | Clear; the card is withdrawn |
| 1 | s11.md:14 | s11.md:40, concert.md | Clear; a choice |
| 2 | s11.md:12 | s11.md:40 and 41, concert.md | Clear; the scene no longer gives the reason |
| 3 | s11.md:14 | s11.md:42, drawing.md | SOFT on "now" |
| 4 | s11.md:8, 14 | s11.md:43, drawing.md | Clear; the feeling is the child's own |

<!-- read-kind delta -->
<!-- read-hashes {"unit:health-grades-k-to-2:11": {"docs/courses/health-grades-k-to-2/s11.md": "e96ca92088653ba6"}} -->
