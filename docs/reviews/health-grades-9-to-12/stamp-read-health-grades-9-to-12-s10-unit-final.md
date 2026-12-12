STATUS: FAIL
Line: unit health-grades-9-to-12 10

Read cold: docs/courses/health-grades-9-to-12/s10.md in full, with its plan_facts render. Checked against the frame (unit 10 row, models carried, seams, readiness rule, sensitive-unit extension, end-of-course check, cross-subject with SEL), the scope and sequence (unit 10 section, card withdrawal rule, spoken units' record, earlier-grade rows, shorter paths), the days.csv rows for days 36 to 40 (and 42, 43, 69, 73, 79), and the progression rows g9-meh-boundaries-consent, g9-v-conflict-manage, g8-v-negotiate-compromise and g7-s-online-boundaries. As found, the plan agrees with the layers above on days, kinds, codes, HECAT outcomes by day, the day 36 readiness check, retrievals on days 37 and 39, goal slot 7, the Fluency day, card withdrawal, the spoken record across days 39 and 40, and self-checks. Every minute budget adds up. One FIRM: the title read "Unit 10: Unit 10", which does not match the frame's unit name. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:1 | FIRM | header vs frame | The title names the unit "Unit 10" where the frame names "Limits, consent and conflict". | Title now reads "# Unit 10: Limits, consent and conflict". Done. |
| s10.md:3 | SOFT | leftover marker | The skeleton writer instruction comment is still in the file. | Delete the comment line. |
| s10.md:44 | SOFT | leftover text | A generated lead-in ("Earlier rows this unit assumes ...:") has no table after it. | Delete the line, since the generated table above already holds it. |
| s10.md:14 | SOFT | time and feedback | On day 39 the teacher spends 12 minutes at record stations inside the 15-minute "paired scripts with feedback", so it is unclear who gives the feedback. | Say "partner feedback on one step; teacher at stations". |
| s10.md:110 | SOFT | wording vs frame | "Carry these observations separately, unscored" could read as not carrying the record the frame says is carried. | "Carried on the record sheet to the respond groups, not scored as items". |
| s10.md:183 | SOFT | source date | F1 and F2 give only an access date. The eSafety page itself shows "Last updated 12/04/2024", and it is a non-US agency page. | Add the page's own date, and a US agency page where one says the same. |
| s10.md:102,105 | SOFT | near-duplicate cases | Items 4 and 7 and the day 39 exit all ask for avoiding a fight site with very similar stories. | Change item 7's setting, for example a party where a fight is brewing. |
| s10.md:42 | SOFT | time tight | The grades 10 to 12 path gives the two readiness items 5 minutes, where the plan's own timing for them is 10. | Keep one item in that path, or name which item drops. |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none
For the layers below: none (section plan not opened).

Checked:
- Day list against days.csv, word for word: matches.
- Header counts (understanding 2, fluency 1, check 1); codes; owned rows; boundary and conflict cards first used here.
- Readiness "Given:" day 36, last ten minutes, two items on g7-s-online-boundaries with keys and a 10-minute repair (3 + 4 + 3).
- Retrievals on days 37 and 39 (g8-v-negotiate-compromise).
- Day 37 opens with the readiness results and keeps goal slot 7; the online harassment candidate scene is present.
- Self-check 1 on day 38, self-check 2 on day 40; boundary card withdrawn all of day 39, conflict card for its last task.
- Check items cover every part of S4.12.4 (state or limit, withdraw, set boundary) and S4.12.6 (prevent, manage, settle), one facts-in-use item per fact (F1 to F3) and a valuing item scored on its reason. Look-fors and two samples are given for each.
- Minutes: day 37 (10 + 5 + 8 + 7 + 5 + 10), 38 (5 + 30 + 5 + 5), 39 (5 + 10 + 15 + 10 + 5), 40 (4 + 16 + 8 + 3 + 9 + 5). The 40-minute, grade 10 to 12 and 70-day paths match scope (day 38 folded into 37 and 39, return moved to day 43).
- Spoken record: 8 turns x 90 seconds = 12 minutes, 15 students a day, 30 in all.
- Return on day 42; respond groups by letter; day 79 and 80; units 19 and 20 extension; SEL handoffs.
- The eSafety page was opened and supports F1 (everyone pictured) and F2 (consent can be reversed). F3 rests on HECAT V.HBO5 and HBO6.
- No sexual content, no aggressor roles, cards play pressure, disclosure steps, assumptions note (driving, jobs), family note in English and Spanish with the 18-or-older rule, help named.
- APPROACH fields: outcomes by day, three objectives, the skill with its steps, dated facts, scenarios, eight words with sentence frames.
- unitplan.py check before and after the fix.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s10.md line 1: title set to the frame's unit name, "Limits, consent and conflict".
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-9-to-12:10": {"docs/courses/health-grades-9-to-12/s10.md": "3c25a4fc8fde2c0e"}} -->
