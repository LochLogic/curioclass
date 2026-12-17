STATUS: PASS
Line: section math-grade-1 1.1

I read the whole section plan docs/courses/math-grade-1/u01-1.md and all 23 pieces in courses/math-grade-1/u01-1/ (opener, record, family, retrieval-strip, ten-frame, collection-record, step-boxes, method-mats, partner-record, cards-counting and decks d01 to d06, exit-01 to exit-06, key-exits, key-practice). I judged them against s01.md, the days.csv rows for days 1 to 6, the items.csv, wrongs.csv, materials.csv and handbacks.csv rows the section uses, DEFAULTS.md, UNIT-PLAN.md, LESSON-DAY.md and the AGENTS.md read rules. The math is right throughout. Every exit picture matches its item: 5 covered plus 4, 4 and 5 dots, covered 8 plus 1, 9 dots with 2 crossed out, and the 8 - 1, 5 + 5, 6 + 3 and 7 - 2 cards. I decoded all six day 2 frame cards (5+1, 3+3, 7+3, 1+6, 4+2, 8+2) and they match items and key. No child page prints a key. As found, the plan had four FIRMs, all copies that contradicted data or the plan's own reserve rule, and the family piece failed a mechanical check. All five are fixed in the plan and the piece. The verdict after fixes is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u01-1.md:99 | FIRM | rule4 | The day 3 Model said 8 + 2: "eight (hold), nine, ten". Its first step says aloud the X3a/X3b answer (8 held, new word 9). That contradicts the plan's own Shape line 104 ("Withhold 8 + 1") and the day, which models 7 + 2. | Changed to `7 + 2: "seven (hold), eight, nine", two boxes.` (plan now matches d003). |
| docs/courses/math-grade-1/u01-1.md:165 | FIRM | content | Stale copy of data. The plan said day 4 retrieval is "continue 3 to 6", but items.csv s01-Ret4a is "Start at 2. Keep counting to 5." (3, 4, 5). | Changed to "Day 4, continue 2 to 5 and solve 3 + 2 (5)." |
| docs/courses/math-grade-1/u01-1.md:39 | FIRM | content | The error A repair named "after day 4, 9 - 1 gives 8". The data repair card is s01-P5-rep-1, 8 - 3, and 9 - 1 is also a practice card on days 4 and 6. | Changed to "(4 + 2 gives 6; after day 4, hold the start and count back on the day's repair card)." |
| docs/courses/math-grade-1/u01-1.md:75 | FIRM | other | The plan said to use the kindergarten Paper count-dot record and return it with E1. materials.csv names collection-record.md, and handbacks.csv returns s01-P1-collection in day 2 Match and record, not with the exit. | Changed to "Use collection-record.md, with the kindergarten Paper count-dot routine, for the collection and return it in day 2 Match and record." |
| courses/math-grade-1/u01-1/family.md:16 | FIRM | mechanical | daycheck: no "## Spanish" section. The Spanish note sat under "## Español", which lesson.py does not find. materials.csv says "English then Spanish". | Heading renamed to "## Spanish". Text unchanged. |
| courses/math-grade-1/u01-1/key-practice.md:36-46 | SOFT | other | A section 1.1 piece holds keys for days 10 to 11 (Two-group cards, Claim sort, Practice displays). The math is right, and d010, d011 and d013 lean on it. | Leave, or move these keys to a 1.2/1.3 key piece in those sections' own pass. |
| courses/math-grade-1/u01-1/exit-01.md:13 | SOFT | other | The added counters are r=14 in a 600-wide viewBox, about a quarter inch on a half sheet. That is too small for a six-year-old to write a numeral on. | Larger counters, or a box under each counter for the counting word. |
| docs/courses/math-grade-1/u01-1.md:66 | SOFT | timing | Day 1 Warm-up: 5 boxes x 45 s = 225 s, plus 75 s to hand out and collect = 300 s. That is the full 5 minutes, with nothing left for the "review + and -" the plan asks for first. | Fold the review into the 45 s of boxes 4 and 5, or cut set-up to 60 s. |
| docs/courses/math-grade-1/u01-1.md:41 | SOFT | other | The C repair names 5 + 2 for "next Warm-up". Data uses 5 + 2 on day 2, then 3 + 4 (day 3) and 4 + 6 (day 6). It reads as an example only. | Optional: "(for example 5 + 2 on day 2)". |

Counts: 5 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none required. Suggested (SOFT, rule 4 near miss): items.csv s01-P5-rep-1 (day 5 whole-class A repair) is "Hold 8. Count back for 8 - 3." Its first words "eight (hold), seven" are the X5a path for 8 - 1 on the same day. Change stem to "Hold 6. Count back for 6 - 3.", answer 3, compute 6 - 3, value 3, note "Six (hold), five, four, three: 3 left." (d005.md lines 16 and 41 would then need "six (hold), five, four, three", 3 left, and "6 - 3").
For the layer above:
- s01.md U10 says "At home, use a 35-minute path: hook or retrieval 5, model 5, paper practice 15, talk 5, exit 5". DEFAULTS.md sets At home to 15 to 30 minutes, and the section plan field 10 uses 30. Change U10 to a 30-minute path, with paper practice 10.
- DEFAULTS.md ("At home. 15 to 30 minutes") and LESSON-DAY.md ("Minutes. 30 to 40 on a teaching day", enforced by lesson.py) disagree. Only exactly 30 satisfies both. The owner should settle one range for grade 1 math.
For the layers below:
- Days 1, 2 and 3 At home blocks totaled 35 minutes, over DEFAULTS (fixed in the days, see days report).
- Day 4 cuts the back arrow from method-mats.md and also says to keep the mats for day 5 (SOFT; day 5 prints fresh mats).
Checked / not checked:
- Checked: every plan field against s01.md and the days.csv rows (days, kinds, goals, codes, exits, tools, supplies, safety); E1 to E6 keys and wrong letters against items.csv and wrongs.csv; field 4 repairs and field 8 retrieval against the Ret and rep rows; the materials.csv and handbacks.csv rows; every piece's content and pictures (SVGs decoded); the decks against plan field 6 and the reserved exit facts (5+4, 4+5/5+4, 8+1, 9-2, 8-1, 5+5, 6+3, 7-2: none in any deck); the 1-or-2 and up-to-3 limits; safety (large adult-cut squares, trays, no food or sharp edges).
- Not checked: the blind key solve of every item (keyread does that); IM base text (not reachable); later sections' pieces.
The read found 5 FIRM. Fixed and re-checked:
1. u01-1.md line 99: day 3 model 8 + 2 changed to 7 + 2 (seven, eight, nine).
2. u01-1.md line 165: day 4 retrieval "3 to 6" changed to "2 to 5".
3. u01-1.md line 39: "after day 4, 9 - 1 gives 8" replaced by the day's repair card.
4. u01-1.md line 75: the collection now uses collection-record.md and returns in day 2 Match and record.
5. family.md: "## Español" renamed "## Spanish".
daycheck.py after fixes: clean
