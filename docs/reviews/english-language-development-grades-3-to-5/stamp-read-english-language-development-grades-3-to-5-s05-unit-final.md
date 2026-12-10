STATUS: PASS
Line: unit english-language-development-grades-3-to-5 5

Read cold: docs/courses/english-language-development-grades-3-to-5/s05.md in full with its facts view (scripts/plan_facts.py), against the frame's unit 5 row, seam rows, cross-subject rows and course-level checks, the scope's unit 5 section, mid-year and year-end checks, days.csv days 77 to 92 (and the later rows that retrieve g3-ma-explain), progression rows g2-ma-explain, g3-ma-explain and g4-ma-explain, the WIDA words for the three codes, docs/courses/eld/APPROACH.md, the ELD lens, UNIT-PLAN.md rules and the math grade 3 days and source map for the two host lessons. The day list matches days.csv word for word; kinds (4, 3, 6, 2, 1), span, weeks 16 to 19, codes, the day 78 retrieval (10 minutes: 2 + 4 + 4), the day 81 retrieval through use, the frame-withdrawal days (5 and 6 from day 82, 3 and 4 from day 88, 1 and 2 lose the cloze on day 89), the end test split (5-E1 interpretive and 5-E2 talk on day 90, 5-E3 writing on day 91), the respond day and the hand-ons (mid-year check carries the record unscored; year-end day 133; grade 4 band day 271) all agree with the layers above. Every item key and exit key is arithmetically right, every teacher-judged item has look-fors and a seen and not-yet sample per entry point, and the minutes add up (day 90: 5 + 5 + 2 + 15 + 3 = 30; day 91: 3 + 4 + 20 + 3 = 30, 15 talks at 1 minute; day 92: 4 + 16 + 3 + 5 + 2 = 30). Elena's 3 by 6 split (3 rows of 5 and 3 rows of 1) and Noah's diagram were confirmed on the host lesson page (base 3.4.10), and the 3 × 15 representations on base 3.4.14. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:68 | SOFT | assessment | Day 91 opens with 3 minutes to revise the day 90 gap response after feedback; the plan does not say the sheet keeps the first response as the 5-E1 evidence. | Add: "The sheet records the day 90 response; the revision is practice." |
| s05.md:55, 74 | SOFT | entry point | 5-E1 is answered on paper by the whole class, but the level 1 and 2 look-for says "point along the picture". | Say "mark or point on the printed picture, with words". |
| s05.md:60 | SOFT | item | 5-E2's array shows "nine dots in each" row, so the one-row answer is visible; the item still measures the explanation, but a reader may call it given away. | Show the six rows without the per-row count, keep the 6 × 9 = 54 fact card. |
| s05.md:36 | SOFT | wording | "There is no day file with a Tomorrow line." reads as an internal production note. | Delete the sentence. |

Counts: 0 FIRM, 4 SOFT.

For the layer above:
- scope-and-sequence.md, grade 3 year map, unit 5 row: "SI.K-3.Inform (owned)" contradicts the frame's unit 5 row ("SI Inform (review; WIDA.ELD-SI.K-3.Inform, owned in unit 1)"). Change to "SI.K-3.Inform (review; owned in unit 1)".
- scope-and-sequence.md, unit 5 Host line: "M.ath grade 3 unit 4" is a typo; change to "Math grade 3 unit 4" (the same slip is on units 6 and 7: "S.cience", "M.ath").
- days.csv day 86 note (and scope "Help withdrawn"): "For levels 5 and 6, remove the named sentence frame from the next practice onward. MA Explain after band day 81." sits on day 86 though the withdrawal it names starts on day 82; consider moving the note to day 82.
- Generator notes (scripts/unit_skeleton.py / plan_facts.py), not faults in s05.md: the "Time: 30 minutes a day" line prints twice (2 rows, then 1 row); "Owned codes on no assessment day ... frame Owned standards: WIDA.ELD-SI.K-3.Inform" calls a review id owned, though the frame's unit 5 Owned standards column lists only the two MA ids; the readiness table omits the same-year g3-si-inform retrieval through use on day 81.

For the layers below: none (no section plan file exists for unit 5).

Checked:
- Day list word for word against days.csv; kinds, span, weeks, codes, skills, assess and retrieves columns.
- Frame row, seams (g2-ma-explain to g3-ma-explain to g4-ma-explain), cross-subject rows, tight-unit note, course-level checks; scope unit 5 section.
- Progression rows g2/g3/g4-ma-explain: frames per entry point and withdrawal rules, forms, words, model.
- WIDA words for the three codes; every part of both MA ids assessed.
- All item and exit keys recomputed; no item reuses a worked example's numbers.
- Minutes on days 78, 84, 90, 91, 92 and marking time.
- APPROACH fields 2 to 10, sensitivity (school and market settings, no prices), home-language notes, family note in English and Spanish.
- Host sources: two web fetches of the base lessons.
- unitplan.py check.

Late leans: none of the listed leans fall in this unit.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:5": {"docs/courses/english-language-development-grades-3-to-5/s05.md": "3cfd6b2dd4b8f2f8"}} -->
