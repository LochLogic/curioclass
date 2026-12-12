STATUS: FAIL
Line: unit health-grades-9-to-12 5

Read cold: docs/courses/health-grades-9-to-12/s05.md in full, with its data facts (plan_facts.py), against the frame's unit 5 row, readiness and safety lines, the scope's unit 5 section, course-level checks and shorter path, days.csv rows 15 to 23, progression rows g9-phw-evaluate-habits, g8-phw-habits-personal-community and g7-phw-living-with-conditions, APPROACH.md, the health lens, UNIT-PLAN.md, DEFAULTS.md, and the codes NHES.S1.12.3, S1.12.4 and HECAT.PHW.HBO5, HBO6, HBO9. As found, the plan matched the layers above (days, kinds, codes, outcomes, retrieval days, card withdrawal on day 17's last task, slot 3 on day 16, response and return on day 20) and every part fit its minutes. One FIRM: field 5 printed its own pair of readiness prompts for unit 6 in the grades 10 to 12 path on day 18, while s06.md field 4 sets a different pair for the same ten minutes, so the two unit plans contradicted each other. Fixed by pointing to s06 field 4, where the readiness check for the unit it serves belongs (as s04 does for unit 5).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:72 | FIRM | contradiction (same layer) | The day 18 "older grades only" block gave its own earplug prompts for g8-phw-handle-false-messages and e8-delineate-argument; s06.md:43 gives unit 6's readiness check on day 18 with two different prompts (the clinic repost, the one-varsity-player seller). A teacher had two item sets for one 10-minute slot. | Replaced with: "Give unit 6's readiness check as s06.md field 4 sets it: its two prompts (g8-phw-handle-false-messages, then e8-delineate-argument), five minutes each, with the packet slip." (done) |
| s05.md:61 | SOFT | item | Item 5 holds two asks (judge each of three credits, then what the exhibit can claim about the last). | Split into 5a (judge each credit) and 5b (the claim about routine clinician screening). |
| s05.md:64 | SOFT | item | Item 8 can be answered by comparing hours alone, without F8. | Ask what the trained backup can do that the usher cannot, then the gap. |
| s05.md:58 | SOFT | item | Item 2's ranking (wash before lunch vs after it ends) is close to self-evident. | Compare washing before eating with a different habit (for example a hand rinse with water only). |
| s05.md:12 | SOFT | wording | "Can the student count on the plan" can read as the real student's own condition plan. | "Can a teen count on the plan ...". |
| s05.md:70 | SOFT | time | Grades 10 to 12 in a 40-minute period is not set (30 + 5 + 10 = 45). | Add: at 40 minutes, 25 + 5 + 10 with paired prompts, per the scope's shorter path. |
| s05.md:140 | SOFT | exit | E17 (trained backup at the old site, none at the new) is close to day 17's practice (support that stays in the main studio when the show moves). | Change the gap to a time gap or a missing contact, not a room move. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (u05 section file not opened)

Checked:
- Header, days 16 to 18, one section, kinds (understanding 2, check 1) against days.csv and scope; day list matches days.csv (unitplan.py).
- Codes per day, HECAT.PHW.HBO5, HBO6 (days 16, 18) and HBO9 (days 17, 18) against frame and day notes.
- Retrieval only: day 16 (g8-phw-habits-personal-community, goal-plan look-back) and day 17 (g7-phw-living-with-conditions via g8 asthma case, unit 4 care map) as frame and scope place them; grades 10 to 12 path on day 15 agrees with s04.
- Skill: standard 1 evaluation with the goal-plan look-back, steps written, modeled day 16, pairs days 16 and 17, card withdrawn for day 17's last task, check without it.
- Facts F1 to F9 short, sourced and dated (CDC, NCI, USPSTF); F5's screening limit matches the USPSTF 2023 insufficient-evidence statement; no figures claimed.
- Check: 10 items, one facts-in-use item per fact (1 to 9) plus valuing (10) scored on fact use; look-fors and two samples each; taught before assessed; error letters fit.
- Time: day 16 2 + 8 + 5 + 10 + 13 + 7 = 45 (slot 10, unit 35); day 17 5 + 5 + 8 + 15 + 7 + 5 = 45; sitting 4 + 8 + 6 + 5 + 4 + 8 + 3 + 2 = 40, + 5 self-check; 40-minute and grades 10 to 12 variants add up.
- Response: self-checks days 17 and 18, marking 30 x 4 = 120 minutes, return with 5-minute retry on day 20 (next unit's second day).
- Safety: no blame, no vaccine debate, characters only, no disclosure, help named, 18+ line, family note in English and Spanish with a trusted-adult task.
- unitplan.py check: PASS on s05.md.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s05.md field 5, the grades 10 to 12 day 18 block now points to s06.md field 4's readiness prompts instead of printing a different pair.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-9-to-12:5": {"docs/courses/health-grades-9-to-12/s05.md": "eef3492fea640f37"}} -->
