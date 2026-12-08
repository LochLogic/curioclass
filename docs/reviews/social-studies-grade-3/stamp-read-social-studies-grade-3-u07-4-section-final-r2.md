STATUS: PASS
Line: section social-studies-grade-3 7.4 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-3/u07-4.md in full and its seven pieces (cards-day153, cards-exits-153, cards-exits-154-157, key-exits-153, key-exits-154-157, opener, sheets-days154-157), against s07.md, days.csv rows 153 to 157 and 159, items.csv s07 rows, sources.csv U7W and U7U and the course rules. As found the read failed on one FIRM: field 3 lists E154 to E157 as exits (items.csv, the cards and days.csv agree), but the plan's day rows for 154 to 157 each sum to 40 with no exit part. Fixed in the plan by naming the exit inside each day's last part, as the days already run it. Otherwise the section holds: the class chooses the problem, the contribution is screened for safety and to finish in 40 minutes with no travel, fundraising, hazardous cleanup or required public contact, scissors are counted back, the vote is private with every plan heard first, and the Nell and Freedom Association strips say only what their park service pages support.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u07-4.md:82, 94, 104, 117 | FIRM | plan contradicts itself; exits with no minutes | Days 154 to 157 had no exit part though E154 to E157 are their exits | Fixed: 154 last 4 minutes of the comparison are E154; 155 record in 2 minutes then E155 in 3; 156 E156 at the 2-minute mark of the action record, finished in clean up; 157 "Exit and collect" with E157 |
| courses/social-studies-grade-3/u07-4/cards-day153.md:22 to 26 | SOFT | piece shorter than the plan | The Litter Card piece lacks the "plastic litter in waterways worldwide" caption the plan names and the A and B lines P153e asks children to circle (d153 prints both) | Add the caption line and lines A and B to the piece |
| cards-exits-153.md:10, cards-exits-154-157.md:10 | SOFT | label wording | "made up, for practice" vs the plan's "invented for practice" | Align |
| key-exits-153.md:23 (built) | SOFT | wrong row misfit | E153b wrong "The group will win because we want it" (L) does not name a group action | Layer above: wrongs.csv |
| u07-4.md:35 | SOFT | copy not word for word | Plan's E157 ask omits "and name the source", which the card and items.csv stem carry | Copy the stem in full |
| opener.md:28 | SOFT | unclear line | "the teacher screens options for forty minutes on day 156" reads as forty minutes of screening | "screens options so the contribution finishes in day 156's forty minutes" |
| u07-4.md days 153 to 157 | SOFT | plan.py shape-note FAIL | Course-wide baseline | Add when the course takes the rule |

Counts: 1 FIRM, 6 SOFT.

Items whose printed task or key changed: none.
For the layer above: (1) wrongs.csv s07-E153b: a wrong that names a non-group action, such as "I could stand in the shade by myself (one person alone, not a group)". (2) s07 field 5 rows 154 to 157 say "Retained evidence, not an exit" while the Goal map, days.csv shows and items.csv give exits: say "exit on a new card; the record is retained evidence". (3) Q5 is owned by 7.4: items s07-Q5c asks for a detail from card C (the transfer town's interview) to support a claim about our own community, while s07 field 5 and this plan say the class's own interview or the nation's account. Change the stem to "Our interview or the nation's page. Name one detail that supports your claim." with that answer; this is why section 7.5's read fails.
For the layers below: none (d154 to d157 already run the exits in the last part).

Checked:
- Day minutes (40 each) before and after the fix; the exit placements match d154 to d157.
- E153 to E157 and P153d against items.csv and the built keys; every right answer credited; new cases.
- Safety of day 156 (scissors, no water, no lifting, no public speaking required) and the screen card.
- Slavery named plainly on 153 with freedom seekers acting for themselves; no role play.
- printday.py and keypages.py check: no FAIL.

Not checked: day files (d153 to d157 opened only to confirm the exits and the Litter Card lines).

The read found 1 FIRM. Fixed and re-checked: (1) u07-4.md days 154 to 157 give E154 to E157 their minutes.
Checks: unitplan.py PASS for u07-4.md; plan.py lines for u07-4.md are baseline shape-note only; gate.py: 0 new failing lines. Result after fixes: PASS.

## Re-check after the layer-above changes (small-change read)

RIPPLE: none

Delta read of section 7.4 against the layer-above changes. s07 now gives 7.4 the D4.7.3-5, D4.8.3-5, D3.4.3-5 and D4.1.3-5 rows (Q4, P4 and Q5, same text as before; P3 revised on 158). Its exit rows 153 to 157 now say "exit on a new card; the record is retained evidence" and carry E153 and E153b (Shade Card), E154 (Sign Card), E155 (Vote Card), E156 (Display Card) and E157 (Claim Card). The changed rows are s07-Q5c, now "Our interview or the nation's page", and s07-Q5d, with the wrongs row s07-E153b. Also read the own-file change in key-exits-153.md. The plan's owned items, exits and keys agree with the new unit plan rows and items.csv. Q5c now matches the plan's day 157 sources (the nation's page and the interview), which settles the earlier layer-above note (3). The key change is right: the new E153b wrong names one person acting alone and so misses the group ask, and it clears the earlier SOFT. The L wrong stays on P153d, where it fits. No FIRM.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u07-4.md:31 | SOFT | E153's example alone-action "ask to play in a shady spot" differs from the s07 and items.csv example "asking the principal for a shady place to wait". Both are credited; nothing scored differs | Copy the s07 example at the plan's next edit |
| docs/courses/social-studies-grade-3/u07-4.md:35 | SOFT | E157 ask still omits "and name the source", which s07 row 157, the card and items.csv carry (carried from the full read) | Copy the stem in full |
| courses/social-studies-grade-3/u07-4/key-exits-153.md:23 | SOFT | The new E153b wrong "I could stand in the shade by myself" also clashes with the card ("No shade is near the stop"). It is still a fair wrong for the group ask | Layer above, optional: "I could ask for shade by myself" |

No fixes made; no edits, so the checks were not re-run for this section (the unit's runs after the 7.1 and 7.2 edits: unitplan.py PASS on every file; printday.py FAIL lines only s05-S1 to s05-S8, unit 5).

<!-- read-hashes {"section:social-studies-grade-3:7.4": {"courses/social-studies-grade-3/u07-4/cards-day153.md": "0db1c9c75b7daded", "courses/social-studies-grade-3/u07-4/cards-exits-153.md": "b90e32ca97f39c3d", "courses/social-studies-grade-3/u07-4/cards-exits-154-157.md": "b3ff6188ab468b81", "courses/social-studies-grade-3/u07-4/key-exits-153.md": "d6fae176c5e7e7ad", "courses/social-studies-grade-3/u07-4/key-exits-154-157.md": "2788e02471e7e6ba", "courses/social-studies-grade-3/u07-4/opener.md": "2a3f7ee748681b80", "courses/social-studies-grade-3/u07-4/sheets-days154-157.md": "a6c6f9d276a24c99", "docs/courses/social-studies-grade-3/u07-4.md": "5a41e717ff2bd7d8"}} -->
