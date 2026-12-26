STATUS: PASS
Line: section english-language-arts-grade-4 2.5

Read in full, cold: the section plan docs/courses/english-language-arts-grade-4/u02-5.md and its four pieces (opener.md, fork-map.md, dictation.md, discussion-turn-record.md), against the unit plan s02.md, the days.csv rows for 62 to 69, and the items.csv, wrongs.csv, handbacks.csv and skills-sequence.csv rows for days 63 to 68. I also read the shared strip u02-1/analysis-strip.md and the texts the plan's keys rest on (g4-u2-04 At the Tide-Pool Fork in full; g4-u2-03 A, B, D and E; g4-u2-01's Poison, practice graph and More than one response sections; g4-u2-v). Verdict as found: the plan agrees with the unit plan and the data on days, kinds, goals, codes, exits, R8/R9 readiness, texts, hand-backs and the six exits (stems, keys and wrong rows copied word for word). The Skills practice lists, dictation words and exit words also match skills-sequence.csv. All six exit keys are supported by the named passages. The story's quotation from Fox Meyer ("it can also spray ink") matches the live Smithsonian Ocean page. The day 68 discussion arithmetic holds: 30 x 75 s = 37.5 min, plus 6 x 1.25 min = 45. No FIRM was found in the section's own files. One FIRM sits in a day (see "For the layers below") and was fixed there.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-4/u02-5.md:27 | SOFT | other | The "Prepare" list (D70d, D74a, D75c/d/f/l and others) does not match the days.csv `shows` column for 63 to 68, which names A70a, A70b, A74b, A75m to p and A76a, b, c, e, f. Six shown items (A70a, A70b, A76a, A76b, A76c, A76e) have no Shape line here. The days do not break any of those items' shapes. | Make the line read "Prepare D70a/b/d, D74a/b, D75c/d/f/l/m to p and D76a/b/c/e/f", and add one Shape line each for D70a, D70b, D76a, D76b, D76c and D76e, copied from their items.csv steps. |
| docs/courses/english-language-arts-grade-4/u02-5.md:236, 257 | SOFT | key | The Skills practice lists teach ejection on 64 and objection on 65. The analysis exits on the same days are ejections and objections: the same word plus s, with the same division and nearly the same meaning. This weakens the exit (a SOFT under AGENTS). The lists come from skills-sequence.csv, so the plan copies the data correctly. | Data change for the lead (below). The plan follows once the data changes. |
| docs/courses/english-language-arts-grade-4/u02-5.md:68 | SOFT | key | The X67 look-for asks for "an accurate contact defense". Climbing to refuge (article D) is also a researched porcupine defense. The clearing setting and "slow on the ground" make it less fitting, but the prompt says only "a researched defense". | Data change for the lead (below). |
| docs/courses/english-language-arts-grade-4/u02-5.md:299 (field 9) | SOFT | other | The English learner frame "This choice changes ___ because ___." and the five key words appear on no day's Words and supports or student page. | Add the frame and the words under Words and supports on 63, and the frame on the 64 and 67 student pages. |
| courses/english-language-arts-grade-4/u02-5/discussion-turn-record.md:2 | SOFT | other | A teacher record sheet is labeled `piece: opener`. | Label it as the course's record pieces are labeled, if lesson.py allows; otherwise leave it. |

Counts: 0 FIRM, 5 SOFT.

Items whose printed task or key changed: none.

Data fixes for the lead:
- skills-sequence.csv day 64, together_words: change `eject; ejected; ejecting; ejection; project` to `eject; ejected; ejecting; projection; project`. Day 65: change `object; objection; objects; project; transport` to `object; rejection; objects; project; transport`. Then make the same change on plan lines 236 and 257 and on d064 and d065. SOFT; it keeps each exit's word out of that day's practice.
- items.csv s02-X67, steps: change "uses an accurate contact defense" to "uses an accurate researched defense that fits the clearing (the released contact defense, or another located porcupine defense)". SOFT.
- Optional: skills-sequence.csv day 67 practises permission while s02-P67-sense keys admission as "permission to enter". The day writer had quietly changed permission to omission; I set the day back to the data. If the lead sees this as a giveaway, change together_words on 67 to `mission; omission; session; discussion; possession` and update plan line 297.

For the layer above:
- Exits X64, X65, X66 and X67 each use an article that one expert group (2.3) read whole. For that fifth of the class the exit passage is not unread, so it does not fully meet DEFAULTS "Exits ask a transfer ... an unread part of the unit's own texts". SOFT. This is the items.csv and s02 design, so I am noting it for the owner and not changing it.
- After-class marking load on day 64 is about 98 minutes (30 x 120 s for D62, 30 x 35 s, 24 x 20 s, 30 x 20 s, 5 x 30 s). This comes from the unit plan's scoring of D62 on 64. SOFT; noted for the R2 cost question.

For the layers below:
- FIRM, fixed: d067.md:56 practised "omission", which contradicts plan line 297 and skills-sequence.csv day 67 ("permission"). Full detail is in days-2.5.md.

Checked / not checked:
- Checked: every plan field against s02.md, days.csv 62 to 69, items, wrongs, handbacks and skills-sequence rows; every exit key against its passage; the Meyer quotation against its live source; the day 68 rotation arithmetic; the pieces' content and grade-4 fit; no answer printed on any student piece; spelling, em dashes and naming rules.
- Not checked: the text and sensitivity reads of g4-u2-04 (pending, per its notes); items owned by 2.6 and 2.7 beyond their Shape lines; the remaining Smithsonian and South Carolina Department of Natural Resources facts beyond the quotation.

The read found 0 FIRM in the section's files. Fixed and re-checked: none in this layer (the day fix is reported in days-2.5.md).

daycheck.py after fixes: clean.

<!-- read-hashes {"section:english-language-arts-grade-4:2.5": {"courses/english-language-arts-grade-4/u02-5/dictation.md": "6e7613b4d427581a", "courses/english-language-arts-grade-4/u02-5/discussion-turn-record.md": "4f956aafac38ec59", "courses/english-language-arts-grade-4/u02-5/fork-map.md": "7552b7ca8bf5a796", "courses/english-language-arts-grade-4/u02-5/opener.md": "84adad984bd45246", "docs/courses/english-language-arts-grade-4/u02-5.md": "7aa49d404e1b918e"}} -->
