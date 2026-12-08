STATUS: PASS
Line: section social-studies-grade-5 7.3 (trusted final read)

Read docs/courses/social-studies-grade-5/u07-3.md in full (days 105 to 107); the section has no pieces yet. As found it had two FIRM faults. (1) It gave the Purchased Lives estimate as covering 1808 to 1865, but days.csv and s07 say "the half-century after 1808", which is also what the exhibit's page says (checked). The day 106 line also dropped "Upper to the Lower South". (2) Day 106 used Douglass's separation from his mother as an account on a day about domestic sales, without saying that this separation came from a custom, not a sale. Both are fixed. The state abolition dates and the 1808 ban are right, and the section's note 40 citation is right (s07 says 39).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-3.md:81 | FIRM | claim the source does not support / contradicts days.csv | "using its 1808 to 1865 span": the source and the days.csv goal say the half-century after 1808, from the Upper to the Lower South | Line now reads "about one million counts enslaved people forcibly moved from the Upper to the Lower South in the half-century after 1808, not sales" |
| u07-3.md:117 | FIRM | claim the source does not support | Source note "1808 to 1865" | Now "in the half-century after 1808" |
| u07-3.md:82 | FIRM | wrong content risk | Douglass ch. I separation was a Maryland custom, not a sale, but it stood as the account on the domestic-sales day | Added "Say plainly it was a Maryland custom, not a sale." |
| u07-3.md:92 | SOFT | time | Day 107's 12-minute teaching block holds four biographies, three distinctions and five modeled labels: tight | Move label modeling to 108's 8-minute block |
| u07-3.md:22 | SOFT | ownership | Claims Q3, against the placeholder Owner column | Fix upstream |

Counts: 3 FIRM, 2 SOFT.

Items whose printed task or key changed: none
For the layer above: Owner column (see 7.1). s07 field 10 has no reached first-person account of a domestic sale (Northup not reached). Supply one so that day 106's "enslaved people's own accounts" of sales can be met. s07 note 39 should be note 40.
For the layers below: Pieces still to make: status layers, captions, X105 to X107 cards.

Checked:
- Plan read in full against s07.md (all fields), days.csv rows, DEFAULTS.md, UNIT-PLAN.md section fields, rules and length, AGENTS.md read rules.
- Day minutes summed to 40 on every day; teacher holds and paper path for about 30 children.
- Exits: keys, wrong letters, transfer case, assessed only after teaching; unit assessment ownership against s07 daily evidence links.
- Facts and dates in the plan's exits and teaching lines; sensitivity and safety controls (no reenactment, no disclosure, non-graphic).
- No pieces exist for this section (stamp.py lists the plan only).
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked: 1. u07-3.md day 106 teaching: the estimate is now the half-century after 1808, Upper to Lower South.
2. u07-3.md section 11: the span is corrected.
3. u07-3.md day 106: Douglass I is now named as separation by custom, not sale.
Checks: unitplan.py check: PASS for this file; plan.py check: no lines naming this file; gate.py --course social-studies-grade-5: 0 failing findings, 0 new orphans, no "changed upstream" line; printday.py and keypages.py check: no FAIL. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:7.3": {"docs/courses/social-studies-grade-5/u07-3.md": "27f8bacf9cd0de06"}} -->
