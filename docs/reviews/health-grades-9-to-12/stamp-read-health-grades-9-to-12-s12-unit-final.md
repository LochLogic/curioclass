STATUS: PASS
Line: unit health-grades-9-to-12 12

Read docs/courses/health-grades-9-to-12/s12.md in full with its plan_facts render, against the frame's unit 12 row and every frame line naming unit 12 (norm day, spoken-record rule, medicine facts at the expert read, SEL seam, models carried), the scope's unit 12 section, earlier-grade table, shared refusal card, response-time and station rules, course-level checks, days.csv days 44 to 49, the progression rows g9-aod-say-no-across, g9-aod-weigh-options-plan, g8-aod-refusal-and-driving and g8-pa-decision-look-back, the NHES lines S4.12.5, S5.12.4, S5.12.6 and the HECAT AOD, S.HBO2 and MEH.HBO5 lines. The plan agrees with the layers above: days 45 to 48 (weeks 9 to 10), three Understanding days and a check, codes per day, goal slot 9 and unit 11's retry on day 46, retrievals on days 45, 46 and 47, the decision card modeled day 45, the refusal card with pairs day 46, all cards withdrawn day 47, the spoken refusal record split over days 47 and 48 at three pair stations, a check covering every code part with one facts-in-use item for each of F1 to F8 and a valuing item, look-fors and two samples on every item, self-checks on days 47 and 48, and the return on day 50. Every day sums to 45, with the station arithmetic shown. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:121 | SOFT | source | F5's over-the-counter date rests on a city health department report, not the federal approval notice. | Add the FDA approval notice (March 2023) as F5's source; keep the city report for the shelf date if wanted. |
| s12.md:19 | SOFT | fact completeness | F6 says only that cannabis laws vary by state; a grade 9 reader may take "varies" to mean legal for teens somewhere. | Add "No state allows recreational use under 21" (source to check). |
| s12.md:25 | SOFT | wording | "Core unit, sensitive topic" can be read as a sensitive (removable) unit, which units 19 to 21 are. | "Core unit with a substances sensitivity flag." |
| s12.md:50, s12.md:60, s12.md:132 | SOFT | item reuse | E46, item 1a and item F7 all turn on a ride from someone who used; the story is close across exit and check. | Move item 1a to another circumstance the row names (a party or a partner's request) and keep F7 for the ride. |
| s12.md:53, s12.md:61, s12.md:133 | SOFT | item reuse | E47, item 3 and F8 all resolve to the free national referral line, so recall can carry item 3. | Make item 3's backup a school or local route and leave the national line to F8. |
| s12.md:109 | SOFT | family note | The summary gives the home task but not where families can find help (APPROACH supports). | Add "Families can ask the school nurse or counselor privately for help." |
| s12.md:148 | SOFT | time | Day 45 puts the norm and five facts (F2 to F6) in 14 minutes before the grid; it fits but is tight for a teacher with no prep. | Print the five facts on one strip read aloud once, as field 8 already lists. |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none
For the layers below: none (one-section unit; no section file or day page opened). Day 50's 5-minute unit 12 retry is unit 13's plan to hold.

Checked:
- Header, day span, kinds and weeks against frame, scope and days.csv; day list identical to days.csv (unitplan.py check).
- Codes per day; HECAT outcomes; goal slot 9 (day 46); unit 11 retry on day 46 (scope's next-unit second day); self-check 1 (day 47) and 2 (day 48); return day 50; day 80 revisit.
- Field 4 retrieval only: days 45, 46 and 47 rows match days.csv `retrieves`; grade 10 to 12 path puts the two grade 8 prompts on day 44, as the scope says.
- Skill arc: decision card modeled day 45, refusal card in its 9 to 12 form modeled and rehearsed with scripts day 46 (a card plays the offer), cards withdrawn day 47, check unaided; frames and eight words.
- Check: 1a and 1b (two circumstances, second push), 2 (weigh), 3 (plan), F1 to F8 one each, valuing scored on the reason; record R on days 47 and 48 carried separately; look-fors and two samples each; minutes 3 + 6 + 5 + 5 + 12 + 3 + 6 + 5 = 45; stations 3 x 5 minutes hear 15 students a day (5 turns x 45 s + 75 s = 5 minutes).
- Day minutes: 45 = 4 + 5 + 7 + 10 + 14 + 5; 46 = 10 + 5 + 5 + 5 + 15 + 5; 47 = 3 + 7 + 10 + 15 + 5 + 5.
- Facts: prescriptions not shared; counterfeit pills can hold fentanyl; naloxone reverses opioid overdose, call 911 and stay; nasal spray over the counter since 2023; carry rules vary; 1-800-662-4357 is the free national treatment referral line; F1 2025 YRBS 20.3% (the days.csv note asked for a 2025 check at the unit plan; named source and date given). Every fact has a source and year.
- Safety and sensitivity: no real substances or devices, pictures only, no scare images, no personal or family use questions, card-only pressure, disclosure steps, private nurse or counselor route; family note with home task and 18+ rule.
- APPROACH fields present; no em dashes; unitplan.py check: PASS on s12.md.

Not checked: section plans, days, items. The CDC YRBS 2025 table itself (cdc.gov is not reachable from this session); the 20.3% figure is left to the expert read.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-9-to-12:12": {"docs/courses/health-grades-9-to-12/s12.md": "c7b21110ad5f0c0e"}} -->
