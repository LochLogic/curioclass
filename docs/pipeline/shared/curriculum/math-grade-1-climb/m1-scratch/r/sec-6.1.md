STATUS: PASS
Line: section math-grade-1 6.1

I read the section plan docs/courses/math-grade-1/u06-1.md in full and all fourteen pieces in courses/math-grade-1/u06-1/ (opener, exit-111 to exit-114, key-exits, key-practice, trace-record, comparison-strips, record, feedback-slip, family, tens-and-ones-record, addition-cards, equality-card). I judged them against s06.md, the days.csv rows for days 111 to 114 (and 110 and 115 for the hand-offs), and the items.csv, wrongs.csv, materials.csv and errors.csv rows the section uses. Minutes (60 a day), kinds, goals, codes, exits, error letters and the L items agree with the data, and every number on the plan and the pieces is right: the E111 tips at 7 and 6, the E112 frames (9, 5 and 12 units, offset 10), the L strips (tips at 7, 10, 8; key Y, Z, X; A answer X, Z, Y), 47 + 6 = 53, 8 + 5 = 14 − 1, and every repair retry. One FIRM was found: the exit-111 picture's text description gave away the answer. I fixed it. Six SOFT remain.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-grade-1/u06-1/exit-111.md:13 | FIRM | key | The child's slip picture has the description "P is shorter and starts farther right". A screen reader reads it aloud, which gives away the answer to s06-X111. | Fixed: the description now reads "Two plain strips. P starts three units in from the left edge, and its tip reaches farther right. R starts at the left edge." The picture itself is unchanged. |
| docs/courses/math-grade-1/u06-1.md:17, 61; opener.md:14; record.md:27-28 | SOFT | other | The unit 5 return is placed "in Centers". The plan's own day 111 and 112 blocks and the day shape put it in the small group during On your own. | Say "during On your own" instead of "in Centers". |
| docs/courses/math-grade-1/u06-1.md:28, 45-49 | SOFT | other | The repair routing names the old parts: "the next day's Retrieval and the first five Practice minutes". | Say "the next day's Warm-up (one repair, five minutes at most) or the small group during On your own". |
| docs/courses/math-grade-1/u06-1.md:36-37 | SOFT | rule4 | The E114a shape line says "Practice checks supplied captions". The practice rows s06-P114-3 and s06-P114-4 ask "What is 24 + 13?" and "What is 26 + 8?", which is the exit's make-a-record shape. The line copies the s06-X114a row word for word, so the data contradicts itself. | Data fix below. The plan line stays a word-for-word copy. |
| docs/courses/math-grade-1/u06-1.md:84 | SOFT | other | Day 112 On your own says children find "objects longer than a desk edge". The marked strip is shorter than a book, so it cannot test that. The day (correctly) finds objects longer and shorter than the strip. | "...find classroom objects longer and shorter than the strip, and compare a desk edge with a chair seat". |
| exit-111.md:13, exit-112.md:13 | SOFT | other | Both exits draw the strips and cards to scale, so a child can answer by eye without the skill (R is wider than P; card Q is 288 px and card P is 120 px). | Next revision of the items: draw the cards (E112) unscaled, or tell the teacher to watch for the method. |
| docs/courses/math-grade-1/u06-1.md:67 | SOFT | other | The day 111 readiness runs in the Warm-up, before the hook. s06.md field 4 says "After the hook". The plan follows the newer day shape. | Layer above (below). |

Counts: 1 FIRM, 6 SOFT.
Items whose printed task or key changed: none (only the text description of the exit-111 picture changed; the drawing, stem and key are unchanged).
Data fixes for the lead:
- items.csv s06-P114-3 and s06-P114-4: make them caption checks, as the plan (day 113: "so day 114 opens on a known routine") and the s06-X114a shape note intend. Stems become "24 + 13 = 37. Check or cross?" and "26 + 8 = 34. Check or cross?", with answers "Check. ..." and the steps unchanged. Or change the s06-X114a samples column "Practice checks supplied captions" to "Practice adds 24 + 13 and 26 + 8 with drawn blocks and checks each".
- items.csv s06-P113-o1 note "each child's own stick, desk edge and chair seat" becomes "each child's own stick, the tub's paintbrush on the desk and its crayon on the chair seat". s06-P113-o4 note "desk edge and chair seat" becomes "the tub's paintbrush on the desk and its crayon on the chair seat". This matches the day 113 fix; the reason is in the days report.
For the layer above:
- s06.md field 4, row 111: "After the hook, align two differently wide strips" becomes "In the warm-up, align two differently wide strips". The day shape (LESSON-DAY.md, 2026-12-14) puts retrieval in the Warm-up, and the section plan and day 111 follow it.
- s06.md U3 exit table, row 113, still asks children to "choose a movable paper strip or a hand gesture ... and name the longer card" (cards of six and ten). The data row s06-X113 and the plan pick from three pictures (stiff strip, hands, yarn) and do not name a card. Align the U3 row to s06-X113.
- s06.md field 5 names "section 6.1" as owner of the Length record L, but items.csv gives s06-AL-order and s06-AL-compare unit 6.4. Settle which one is meant.
For the layers below: day faults are in /tmp/m1/r/days-6.1.md (days 112 and 113: the puppet's wrong examples ran backwards; day 113: the practice places were both longer than a craft stick; days 111 to 114: wrong review day references).
Checked / not checked:
- Checked: plan fields 1 to 11 against s06.md and days.csv; every piece's text and SVG geometry by pixel; key copies against items.csv and wrongs.csv; materials rows; the family note (no disclosure asked); safety lines.
- Not checked: unit 5 pieces beyond the 109 hand-off; the base text (not reachable); kindergarten unit 3 wording.
The read found 1 FIRM. Fixed and re-checked:
1. exit-111.md: the picture's text description no longer states that P is shorter.
daycheck.py after fixes: clean (one NOTE: day 110 is not written; its days.csv row and d109's Tomorrow were read instead).
