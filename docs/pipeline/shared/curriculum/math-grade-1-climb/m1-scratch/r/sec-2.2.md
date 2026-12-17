STATUS: PASS
Line: section math-grade-1 2.2

I read the section plan docs/courses/math-grade-1/u02-2.md in full and all 16 pieces (opener, animal-cards, part-whole-mat, cover-cards, ticket-pockets, exit-22 to exit-26 with exit-25-b and exit-25-c, story-booklet-25a/b/c, key-exits). I judged them against s02.md, the days.csv rows for days 22 to 26, the items.csv, wrongs.csv, errors.csv and materials.csv rows the section uses, DEFAULTS.md, UNIT-PLAN.md and LESSON-DAY.md. The plan's day blocks match the days.csv minutes for all five days. The copied exit and S25 items match items.csv and wrongs.csv word for word in key and wrong answer. I counted every printed picture: 10 curled and 3 stretched cats; 12 and 2 tickets; 5 visible tabs under 17; 14 striped and 6 spotted fish; 4 circles under 13; on the three exit-25 masters, rows of 5+9, 9+5 and 5+19, with the matching mat first, second and third as the key says; 6 round and 5 square tiles; 7 circles under 12; 8 loose shapes; 1 counter showing under 10. All are right. As found, the section had 4 FIRM faults: a stale copy of an item in the plan, a plan line that its own day 26 breaks, an opener naming a part the day shape no longer has, and a cover-card note that checks 7 - 5 the wrong way. All four are fixed in place, so the section passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u02-2.md:109 | FIRM | content | Day 24 On your own says "sixteen with fifteen showing (one)". The day prints s02-P24b, which is "The whole is 16. 11 show." with key 5. The plan's copy of the data is stale. | Done: now reads "sixteen with eleven showing (five)". |
| docs/courses/math-grade-1/u02-2.md:169 | FIRM | other | "Keep practice below ten on day 26." Day 26 prints s02-P26r (11 shapes, 3 circles), the small-group retry on E25, which is a teen whole by design. The plan and its day contradict each other. The days.csv goal is "Strengthen related facts to 10 through missing-part practice." | Done: now reads "Keep the day 26 fact practice within ten; only the small-group retry on E25 keeps a teen whole." The fact practice still tests the same facts. |
| courses/math-grade-1/u02-2/opener.md:22 | FIRM | other | "Record one rotating group of six ... in Synthesis." The day shape has no Synthesis part. All five days hear the six in Partners, so the opener contradicts the days and LESSON-DAY "The day shape". | Done: "in Synthesis" is now "in Partners". |
| courses/math-grade-1/u02-2/cover-cards.md:7 | FIRM | content | "Day 26 check the taught seven-minus-five fact by restoring two pieces." To check 7 - 5 = 2 you put the five removed pieces back to make seven, as day 26 Teach and s02-T26a do. Restoring two pieces is wrong. | Done: now reads "by putting the five pieces back to make seven again." |
| docs/courses/math-grade-1/u02-2.md:29 (S25c) | SOFT | rule4 | Plan field 3 says to withhold check facts from teaching. Yet 5 + 3 = 8, one valid split of S25c's whole of eight, is taught on day 22 (s02-P22r), in the day 23 warm-up (s02-Ret23) and in the day 23 puppet. It is retrieved again (s02-Ret26a) in the same day 26 warm-up just before the S25c revision. S25c is open (any split), and its eight pictured shapes are a new case, so the small-sets rule covers it. | For the lead (data): change s02-Ret26a to a fact that does not total eight, for example 4 birds and 3 more (7, wrong 6, error H). |
| docs/courses/math-grade-1/u02-2.md:74, :119 | SOFT | other | Tool rows. Day 22 names the ten-frame for "Teach, show why, 9 min", but the day teaches on the animal card. Day 25 names the ten-frame for "Together, 12 min", but the day uses the ticket pockets. | Next version: name the frame where the day uses it (day 22 On your own; day 25 none, or the pocket picture). |
| docs/courses/math-grade-1/u02-2.md:34, :42 | SOFT | other | E22 is tagged (1.OA.A.1, 1.OA.D.7) and E26 (1.OA.A.1, 1.OA.B.4). items.csv holds one code each: s02-X22 1.OA.A.1 and s02-X26 1.OA.B.4. | Next version: tag each exit with its items.csv code. |
| docs/courses/math-grade-1/u02-2.md:169 | SOFT | other | "Make the original animal, cover and booklet pictures, practice cards and teacher keys" is stale. All of these pieces exist now. | Next version: drop it from "still to make". |
| courses/math-grade-1/u02-2/ticket-pockets.md:7 | SOFT | other | The note says "for the Launch ... Use as a guided launch only". Day 25 uses the picture in Teach, Together and Partners, and the day shape has no Launch. | Next version: "Use in day 25 Teach and Together; children sketch their own pockets for On your own." |
| courses/math-grade-1/u02-2/exit-25-b.md:7, exit-25-c.md:7 | SOFT | other | Each note says "Alternate this master with exit-25-b.md and exit-25-c.md", naming itself. | Next version: name the other two masters in each. |

Counts: 4 FIRM, 6 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- days.csv row 25, note: the sentence "S25 is retained. Read each stem separately; use picture marks. Revise day 26." appears three times. Keep one copy.
- days.csv row 23, supplies: add "two-side equation mat". The day 23 warm-up (s02-Ret23) uses it, and materials.csv already lists day 23 in its used_days.
- days.csv row 24, supplies: add "imagined animal picture cards". s02-T24c uses the day 22 cats, and materials.csv used_days already lists 22 and 24.
- items.csv s02-Ret26a (optional, SOFT): a fact that does not total eight, as in the table above; raise its version.
- items.csv s02-P26a samples: "Not yet seen: The paper marks do not establish the requested relationship." is generic. Suggest "Not yet seen: 12, the removed five added (I)".
For the layer above:
- s02.md field 6, error register rows D and G disagree with errors.csv. errors.csv (stretch 2) row D: "17 and 5: wrong 22, right 12". Row G: "Whole 7: wrong 5 and 3, right 5 and 2". The section plan and days 23 and 24 follow those. s02.md has D "Day 24: contrast wrong 12 - 5 = 17 with right 7" and G "for whole seven, contrast wrong 4 + 4 with right 4 + 3". Change s02.md's D and G day examples to the errors.csv cases (or the reverse, by owner call), so the unit plan and its data say one thing.
For the layers below:
- Days 22, 23, 24, 25 and 26 each said "take two groups" when more than a third showed an error. Plan field 4 says "Teach the class if more than a third miss". This was FIRM on each day and is fixed there (days report).
- Day 23 gave each pair 16 pieces, but each child alone needs 16. This was FIRM and is fixed (days report).
Checked / not checked:
- Checked: plan header, the day blocks and minutes against days.csv; every exit and S25 copy against items.csv and wrongs.csv; the error letters against errors.csv; field 6 practice cases against the P, T and Ret item rows; every count in every SVG on every piece; the key-exits answers; the rotation of the exit-25 versions; safety and pet-sensitivity lines; the handoffs E21 to day 22 and E26 to day 27.
- Not checked: the blind solve of every item (key read); kindergarten u05-1, u02-4, u04-1 and u08-3 day references in plan field 8; the base text (not reachable).
The read found 4 FIRM. Fixed and re-checked:
1. u02-2.md:109: the P24b copy now reads sixteen with eleven showing (five), matching items.csv.
2. u02-2.md:169: the day 26 practice line now limits only the fact practice to within ten, matching s02-P26r on day 26.
3. opener.md:22: the six are now heard in Partners, matching all five days.
4. cover-cards.md:7: the day 26 check now puts the five pieces back to make seven, matching d026.md Teach and s02-T26a.
daycheck.py after fixes: clean
