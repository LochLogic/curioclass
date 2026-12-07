STATUS: PASS
Line: unit science-grade-4 01 (trusted final read)

I read docs/courses/science-grade-4/s01.md in full, cold. I checked it against the frame's unit 1 row, seams, safety and cross-subject lines, the scope's unit 1 section, course checks and budget, the days.csv rows for days 1 to 15, the progression rows s4-speed-energy, s4-collisions, s3-motion-patterns and s3-balanced-forces, and the 4-PS3-1 and 4-PS3-3 dimensions. The span, sections, kinds, codes, retrieval days (1, 7, and day 3 math), the day 15 readiness on sk-sun-warms, the day 14 split, the guarded-lane and eye-protection controls, and the $18 budget all agree with the layers above. Every U6 row totals 45 minutes. The exit keys are correct: E3 gives 11 and 13 cm, E9 gives slower 3 quiet and 0 loud, faster 1 quiet and 2 loud. The claim that grade 3 day 34 assesses both handoff rows matches the grade 3 days.csv. Verdict as found: no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:193 | SOFT | wording | U6 day 14 says "item 2, 5; item 3, 10" but field 5 calls these items 2a and 2b. | Write "item 2a, 5; item 2b, 10". |
| s01.md:68, 159 | SOFT | exit vs goal | Day 4's goal is to find the pattern, but E4 already asks the child to infer motion energy, and the term is only given at the end of day 4. | Ask E4 what the dent pattern shows about speed and effect, or give the term before the exit. |
| s01.md:163 | SOFT | label | E8 is a paper case but does not print "Invented for practice", which the U3 header requires. | Put "Invented for practice." in front of the E8 prompt. |
| s01.md:51 | SOFT | one ask | Item 2b asks for a prediction and also a before-and-after drawing. Both are scored, but it is two asks in one item. | Split it into 2b (predict) and 2c (drawing), or accept it as is. |
| s01.md:53 | SOFT | assessment design | The look-fors are recorded only from responses revised after written feedback and a 20-minute targeted repair, so day 14 independence is blurred. | Record the day 14 original beside the revised response. |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: days.csv day 12 `shows` lists s01-A4, which is a day 15 record item. Check that it belongs on day 12.

Checked:
- Day span, sections, kinds (7/2/4/1/1), codes and goals against days.csv; each U6 row adds to 45.
- Retrieval (days 1, 3 and 7), no unit 1 readiness, the day 15 readiness item (s02-R1) and the minutes for marking and response.
- Safety against the frame and progression notes: guarded lane, fitted impact eye protection, counting out and back, adult retrieval, no throwing.
- Storyline, the model revision points and the day 13 consensus. The day 14 transfer case (spool and flap) is unseen before day 14.
- Every exit and item key, and the error letters.
- Budget against the scope, and the sources: evidence statements and eye-protection guidance.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-4:1": {"docs/courses/science-grade-4/s01.md": "f8289d3dedcdd3e8"}} -->
