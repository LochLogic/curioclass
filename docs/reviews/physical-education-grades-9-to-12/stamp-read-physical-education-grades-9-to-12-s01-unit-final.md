STATUS: FAIL
Line: unit physical-education-grades-9-to-12 1

I read docs/courses/physical-education-grades-9-to-12/s01.md in full, with its facts from plan_facts.py. I judged it against the unit 1 row and every frame line naming unit 1 (Seams, models carried, cross-subject, course-level checks, safety and sensitivity), the unit 1 section and course-level checks of the scope and sequence, days.csv days 1 to 13, the progression rows g9-aerobic-form, g9-effort-heart-rate and g9-courtesy-aware with one hop along assumes and hands_on, and the subject's APPROACH, DEFAULTS, lens and UNIT-PLAN. The plan agrees with the layers above on its day span, kinds (5 understanding, 3 fluency, 2 application, 2 check, 1 respond), codes, assessed days, the start-of-year readiness check (g7-effort-aerobic, g7-fitt-principles) in day 1's last ten minutes, the day 2 retrieval, the returns (days 38, 39, 74, 78, 79) and the 64-session and short-year drops. Every exit, end-of-unit key and worked number recomputes correctly (Ari 100 to 140, 72/136/156/96; Nico 95 to 133, 68/124/126/88; exits on days 5 and 6; U7's 85 to 119). Every day's minutes add to 45, with at least 22.5 moderate minutes. The check days fit: 3 groups x 80 s x 3 = 12 minutes, plus a 1-minute reconcile, gives about five minutes a group. The card goes away on day 10, before the check. As found, one FIRM: the day 5 pulse site contradicted the days.csv note. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:210 | FIRM | contradicts the layer above | The day 5 focus said "Wrist only", but the days.csv day 5 note (above the unit plan) teaches the neck count "press gently with two fingers on one side only". A neck count done that way is sourced (MedlinePlus, already in field 10), so the plan's ban was not a safety need, only a contradiction. | Replaced "below the thumb. Wrist only." with "below the thumb, or, as the day's note allows, gently on one side of the neck only, never both sides." (done) |
| s01.md:211, 214, 19 | SOFT | narrows the layer above | Days.csv day 6 ("a working zone from an age-based estimate ... used in an interval session") and day 9 ("zone checked") read as the student's own zone. The plan uses the zone only on adult paper cases and trains by feel, with "no personal heart targets". That is defensible, because the 220-minus-age bands on the cited page are for adults, but it is a narrower reading. | Leave as is; see "For the layer above". |
| s01.md:209, 214, 133 | SOFT | supplies | The frame and days.csv name real ropes ("ropes from the closet"; day 4 "stations on rope"), but the plan uses only shadow rope, and field 8 does not list ropes. | Day 4: "Cycle among rope (or shadow rope where there are no ropes), ..." and add "ropes from the closet" to field 8. |
| s01.md:33 | SOFT | one ask | Readiness item R1 asks for a rating and an explanation of change over weeks: two asks. | Split into R1a and R1b, or keep it and mark the two parts separately. |
| s01.md:181, 186 | SOFT | one ask | The day 1 exit (courteous start plus a gait change) and the day 6 exit (a revised FITT line plus a recovery check) each carry two asks. | Keep one ask each: day 1 "Show a courteous start next to them"; day 6 "Give the revised FITT line". |
| s01.md:74 | SOFT | wording | "A fresh straightaway setting with steps in place" is unclear: a straightaway is travel, steps in place are not. | "Use a fresh straightaway at your own pace (steps in place indoors when wet)." |
| s01.md:52-62 | SOFT | weak discrimination | The H item gives the goal as "moderate" and then asks the student to choose between the 50 to 70 and 70 to 85 bands, so the band choice gives itself away. | State only the activity's purpose (for example "a long easy session he can keep up"), so the student must pick the band. |

Counts: 1 FIRM, 6 SOFT.

For the layer above:
- days.csv day 6 goal and day 9 goal (and frame unit 1 "What students learn", "a working zone found from an age-based estimate"): say whether a grade 9 student computes their own age-based zone, or uses it only on adult cases while training by felt effort and their own private counts. Suggested wording for day 6: "A working zone from an age-based estimate, worked on an adult case, beside felt effort used in an interval session with recovery counted." The 220-minus-age bands on the cited heart association page are written for adults.
- days.csv day 5 note: the pulse site is marked "from memory; the safety agent checks". MedlinePlus covers the wrist and the neck, so the note could cite it in place of "from memory".

For the layers below:
- Section plan and days for day 5 should teach the wrist count first, with the gentle one-sided neck count as the alternative, as the plan now says.
- plan_facts.py prints the field 5 "Time" skel line twice and says "5 rows below" when there are 10 item rows. This comes from the generator, not from s01.md.

Checked:
- Header, kinds and day span against days.csv; the day list against days.csv (unitplan.py PASS).
- Codes and own-words actions against shape-pe-2024.txt; no indicator wording quoted.
- Readiness: placement per the frame's Seams and UNIT-PLAN unit 1 rule; 10 minutes timed; reteach days 2 and 3 (one repair per warm-up, DEFAULTS); grade 6 to 8 days 25, 121 and 122 confirmed in that course's days.csv.
- Retrieval on day 2 against the retrieves column; returns on days 15, 38, 39, 74, 78 and 79 against days.csv and the scope's course-level checks.
- Skill arc: watched first tries, the alone, interval, circuit and partner sequence, and card withdrawal on day 10 before the check days 11 and 12.
- End-of-unit items: keys recomputed; look-fors and meeting and miss samples for every teacher-judged item; conduct closed once from the day 9 and 10 record, not from the first-teaching day 8.
- Minutes for every day, the check days, the respond day and the conduct watch (15 pairs x 40 s = 10 minutes inside 12); marking time.
- APPROACH fields: standards, cues, settings, grade outcomes, baseline and check, conduct, space, low-equipment and wet-weather versions, heat and water, injury and medical roles, privacy of heart records, no body talk, gender, changing, disclosure steps and counselor, family note in English and Spanish, EL words with a sentence frame.
- Facts: talk test, 0 to 10 effort bands, 220 minus age, 50 to 70 and 70 to 85 percent bands, scaling counts; all tied to the named federal, MedlinePlus and heart association pages.
- unitplan.py check before and after the fix.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md U6 day 5: "Wrist only" replaced so that the neck count, gentle and on one side only, is allowed as the days.csv day 5 note sets it.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:1": {"docs/courses/physical-education-grades-9-to-12/s01.md": "638f0c6f7a62a39f"}} -->
