STATUS: FAIL
Line: unit computer-science-grade-4 05

Read s05.md in full with its facts view (plan_facts.py), against the frame row and every line naming unit 5, the scope and sequence unit 5 section and check lines, days.csv days 26 to 32 (goal, kind, skills, codes, assess, retrieves, notes), the progression rows g4-ml-learning, g4-history-limits, g4-work-tools and one hop (g3-ml-new-data, g3-why-build, g3-benefits-risks, g3-computing-at-work, g4-resources, g5-train-model, g5-use-or-not, g5-who-included, g5-professionals), and the computer science APPROACH, UNIT-PLAN fields and AGENTS read rules. The day list matches days.csv word for word; spans, kinds, codes, retrieval days and prompts, practices, limits, safety and sensitivity controls match the layers above; every sorter key traces correctly under the stated color-majority rule; all minute budgets add up. As found, one FIRM: the end-test Hamilton card (31.3) states an overload fact that its cited source does not support, and says low-priority work "waited" where the accounts say the extra jobs were dropped. Fixed; verdict after fix PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:54, :118 | FIRM | claim the source does not support | 31.3 says "during a computer overload ... less urgent tasks waited"; the only cited flight source (NASA on Hamilton, 2003) describes her team and priority processing but not the overload, and the alarms account says the extra radar jobs were dropped on restart, not held | "waited" changed to "were set aside" in the card and Meets sample; field 10 line now cites [Apollo 11 program alarms, 1998] (nasa.gov ALSJ a11.1201-pa) and says what both accounts support |
| s05.md:50-56 | SOFT | field shape | Field 5 table has an Owner header but no Owner cell in any row (section 5.1 is named only in the field's first line) | add "5.1 \|" at the end of each of the five rows |
| s05.md:26 | SOFT | APPROACH field 2 | Unplugged days are counted only in field 8 ("All seven days run unplugged"), not in field 2 with the anchor | add "All seven days are unplugged." to the Carried paragraph |
| s05.md:54 | SOFT | exit quality | 31.3's "last clue" states the contribution, so explaining it is close to copying; same for the day 28 Bartik slip | ask what the team's software let the astronauts do, without restating it in the card |
| s05.md:55 | SOFT | exit quality | 31.4's stem names the stale schedule and the live update, giving most of the look-for | picture the two tools and the delayed bus only |
| s05.md:68 | SOFT | progression coverage | g4-ml-learning notes add "try a small set and a more varied set of the same size"; the day 26 variants cover too few and one color but not a same-size varied set | add one same-size varied variant to the practice keys (frame and days.csv omit it too) |
| s05.md:100 | SOFT | tool job | Tool line gives the not-yet-built sorter a "show why" job but speaks of "five practice minutes" | say "five minutes" |

Counts: 1 FIRM, 6 SOFT.

For the layer above:
- frame.md unit 5 row, "Why this unit, here" cell (also rendered in s05's facts view): "so it can follow the year-end check, which the core check weeks 27 and 30 to 32 hold at week 24" is garbled; suggest "so it can follow the year-end check, which the frame holds at week 24 because core checks take weeks 27 and 30 to 32".
- progression g4-ml-learning notes ("a small set and a more varied set of the same size") are not carried by the frame row or days.csv day 26; owner call whether to add it to the frame session 1 text or drop it from the row.

For the layers below: none (no section plans exist yet for unit 5).

Checked:
- Header, day span, section, kinds and the day list against days.csv (scripted, exact).
- Codes, practices, limits, carried models (training-set, timeline, benefit-risk-chart) against frame and scope.
- Retrieval rows against the days.csv retrieves column and frame seams; day 26 after the hook.
- Sorter keys traced: hook, four practice variants, violet exit, 31.1 (3 to 2), retry A (4 to 2).
- Facts: Ross 1952 (NPS), Bartik 1947 stored-program conversion (CHM profile), Hamilton team and landing alarms (two NASA pages); Easley 1955, ENIAC 1946, 1976 cartridge console, Lovelace 1843 from memory and consistent with the cited sources.
- Minutes: days 26, 27 to 30, 31 and 32 in 40 and 30 minutes; marking 30 x 3 = 90.
- Safety and sensitivity: device handling on day 26, no faces or named people in sets, no machine-thinks claim, invented workers, no family job stories, no company or product names in the body.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s05.md line 54 (31.3 card and Meets sample): "waited" to "were set aside"; line 118 (field 10, Other timeline cards): added the Apollo 11 program alarms source and stated what the flight accounts support.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-4:5": {"docs/courses/computer-science-grade-4/s05.md": "1f5f6335bb3536e6"}} -->
