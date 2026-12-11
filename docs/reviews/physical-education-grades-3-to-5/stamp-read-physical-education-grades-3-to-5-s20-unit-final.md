STATUS: FAIL
Line: unit physical-education-grades-3-to-5 20

I read docs/courses/physical-education-grades-3-to-5/s20.md in full with its plan_facts view. I judged it against the frame (Units row 20, the readiness line for g2-foods-energy on day 196, the cross-subject health row, the food and sensitivity notes), the scope section for unit 20 and its shorter path (day 200 folds into 201), days.csv days 197 to 202, and progression rows g5-food-drink, g2-foods-energy, g4-pulse-body and g3-warm-cool. The day list matches days.csv word for word. Span, school days 74 to 84 (band 394 to 404), weeks 15 to 17, kinds, codes, the baseline on 197, the readiness check given on 196 and the `~` S3.5.4 conduct review all match. The food flag is kept throughout. Verdict as found: FAIL on one FIRM. On the 64-session path, day 201's timing (1 + 7 + 21 + 3 + 2 + 1 = 35) drops the instant activity and warm-up, while groups not being watched keep moving at working pace. That breaks the lesson shape in STANDARD.md 4 and APPROACH section field 6. The FIRM is fixed, so it is now PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s20.md:83 | FIRM | layers above / safety | On the 64-session day 201, the timing has no instant activity or warm-up, yet other groups work at working pace. This contradicts the lesson shape in STANDARD.md 4. | Fixed: the seven-minute opener is now "2 minutes of instant activity and warm-up, then the card". The sum stays 35. |
| s20.md:19, 35 | SOFT | time | On day 197 the 5-minute warm-up must hold the hook, the retrieval prompts, the effort-face trace and demonstration, and a readiness recap of "up to five minutes". When the recap runs in full, the warm-up has no time left for the rest, unless the talk happens while children move. | Say the recap runs while children move in the warm-up and the first circuit round, or take 2 of its minutes from the circuit. |
| s20.md:33 | SOFT | item | The readiness sort uses a shoe as a distractor, which is trivially "other". Water is the only real discriminator. | Swap the shoe for a familiar non-energy item closer to the case (e.g. a cup of ice). |
| s20.md:51 | SOFT | item | The blank before/during/after spaces cue the three times the look-fors want. | Offer an unlabeled timeline with the break marked. |
| s20.md:81 | SOFT | time | In each 4-minute visit, five children give picture explanations in 90 s "on paper or aloud". Aloud, that is 18 s each. | Say that oral responders are heard during the next group's movement minutes. |
| s20.md:25 | SOFT | wording | "midyear" here, "mid-year" in the frame and scope. | Use "mid-year". |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none found (section plan and items not opened).

Checked:
- Day list against days.csv (exact match, 6 rows); span, school days, weeks; kinds and codes per day; assessed days 201 (end), 196 (readiness for this unit).
- Readiness: given on 196 as the frame and scope place it, key against g2-foods-energy; retrieval on 197 matches the days.csv retrieves column (g4-pulse-body, g3-warm-cool) and the health rows.
- Seams: mid-year 203 to 205 carries unit 20 unscored; year-end 224 samples S2.5.17; g7-eat-move-well hand-on.
- Cue card goes away on 200 (199 on the 64-session path); the first try is watched on 197; baseline 197 and check 201 use the same cue.
- Timings: teaching days 35; day 200 17 + 5; day 201 1 + 4 + 24 + 3 + 2 + 1 = 35 (6 x 4 min); day 202 35; short path 35.
- Food, allergy, body talk, water and shade, injury roles, EL words and frame, privacy of cards.
- APPROACH unit fields present; sources name what to check (federal dietary guidelines, Nova Scotia guide). unitplan.py check: PASS on s20.md.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s20.md section 7, the 64-session path for day 201: the seven-minute opener now holds 2 minutes of instant activity and warm-up before the family card (1 + 7 + 21 + 3 + 2 + 1 = 35 unchanged).
unitplan.py check: 0 failures on s20.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:20": {"docs/courses/physical-education-grades-3-to-5/s20.md": "c1397ac1e90220ed"}} -->
