STATUS: PASS
Line: unit physical-education-grades-9-to-12 2

I read docs/courses/physical-education-grades-9-to-12/s02.md in full, with its facts from plan_facts.py. I judged it against the unit 2 row and every frame line naming unit 2 (Seams, models carried, Space and Required access, safety read, cross-subject with SEL unit 6, course-level checks), the unit 2 section, the shorter-path tables and the course-level checks of the scope and sequence, days.csv days 14 to 24, the progression rows g9-strength-form and g9-encourage-feedback with one hop along assumes and hands_on, and the subject's APPROACH, DEFAULTS, lens and UNIT-PLAN. The plan agrees with the layers above on its day span, kinds (3 understanding, 3 fluency, 2 application, 2 check, 1 respond), the codes per day, the retrieval-only opening on day 15, the day 24 respond with unit 3's readiness in minutes 36 to 45, the returns (days 25, 38, 39, 66, 78, 79, 82, 108), and the 64-session drops (16, 18, 19) and short-year folds (16, 18). The cues match the frame word for word. First tries are watched (days 14, 15, 17). Every station is body weight or bands with mats or wall versions; damaged bands are removed, gear is latex-free, there are no loaded or maximal lifts, and spotting is left to the weight room. The card goes away on day 21, before the check. The minutes add to 45 on every day: check days 4+4+6+25+3+3, with 10 brisk + 3 groups x 5 minutes in focus; day 24 4+4+6+16+3+2+10. The 35-minute versions add to 35. No FIRM found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:58 | SOFT | thin evidence | The skill task gives each student one 8-second turn per exercise, so one repetition or a very brief plank hold must show control "throughout". It fits the minutes (20 s + 5 x 8 s = 60 s an exercise), but the sample is small. | Use the respond day or the day 21 record to confirm any "partly" mark, or allow two repetitions where a group finishes early. |
| s02.md:14, 100-101 | SOFT | equipment | The band row needs a fixed waist-height anchor at every row station; many rooms have none, and the fallback then only mimes the row. | Add an anchor-free version, for example a seated row with the band looped around the feet on a mat, as the first fallback. |
| s02.md:34 | SOFT | one ask | The day 15 retrieval prompt bundles leading a circuit, describing FITT and showing an adjustment. | Split it into two prompts: lead and switch; then FITT and adjustment. |
| s02.md:42 | SOFT | wording | Item 2 asks only for "the coaching line" that fixes the fault, while the frame's knowledge task is "name the cue a pictured exercise misses and its fix". Look-for 2 covers both, but the student prompt does not ask for the cue. | "Which cue does this picture miss, and what coaching line would fix it?" |
| s02.md:58 | SOFT | conduct evidence | Conduct is scored from the day 19 and 20 record with no written feedback step before it, unlike unit 1. This is allowed (conduct is observed, not a product), but it is uneven across the year. | Optional: give a one-line written note on day 19 and score from day 20. |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none

For the layers below:
- Section plan and days: day 15 needs anchor checks for every row station, or the anchor-free row named above.
- plan_facts.py prints the field 5 "Time" skel line twice and says "3 rows below" when there are 8 item rows. This comes from the generator, not from s02.md.

Checked:
- Header, kinds and day span against days.csv; the day list against days.csv (unitplan.py PASS).
- Codes and own-words actions against shape-pe-2024.txt; no indicator wording quoted.
- Field 4: retrieval only (no readiness row before unit 2 in the frame or days.csv); the day 15 retrieves column matches.
- Returns and handoffs against days.csv days 25, 38, 39, 66, 78, 79, 82 and 108, and against the frame's cross-subject line (PE first for SEL unit 6).
- Skill arc: squat and plank, then press and row, then lunge and feedback, then partner FITT session, then partner card, then unaided rehearsal; the card withdrawn on day 21; baseline squat on day 14, repeated as the item 1 squat compared only with day 14.
- Items: one ask each; new cases (wall plank with sagging hips, knee push-up with high hips; the practice drawing was a squat); look-fors and meeting and miss samples for all four; taught before assessed.
- Minutes for every day, the check rotation, the respond day, the readiness slot, the 64-session day 20 (5 + 15 + 5), and the shorter-period pair watch (15 x 45 s = 11 min 15 s); marking time.
- Safety and sensitivity: bands, anchors, mats or wall versions, latex-free gear, nurse's alternative for back, shoulder or joint concerns, injury roles, no body, weight or diet talk, private grouping, no gender split, changing policy, disclosure steps and counselor.
- APPROACH fields: standards, cues, settings, grade outcome claim, baseline and check, conduct, low-equipment and wet-weather version, EL words with a sentence frame, family note in English and Spanish, sources and safety read named.
- Facts: repetition and set, health-related versus skill-related parts, the cue wording; sources named or "from memory".
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:2": {"docs/courses/physical-education-grades-9-to-12/s02.md": "0b0aaa8329d2b4cb"}} -->
