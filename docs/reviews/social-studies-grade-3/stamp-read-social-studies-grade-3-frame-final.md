STATUS: PASS
Line: frame social-studies-grade-3 (trusted final read)

Read docs/courses/social-studies-grade-3/frame.md in full against its frames.csv and course-list.csv rows (7 units, 160 days, 40 minutes, 5 a week, 32 weeks, year; rows grade:3), all 27 grade 3 rows of data/progressions/social-studies.csv, the one grade 3 exclusion (MA.3.T6.2), the grade 1 and 2 rows the course assumes and the grade 4 to 6 rows it hands on to (one hop), DEFAULTS.md and the MA codes named. Arithmetic, row placement, seams, handoffs, models and standards all agree with the layers above, and the facts named hold. As found, the read failed on one FIRM: the course brief said a readiness check sits "inside its days", while unit 2 itself places its readiness work on day 24 (unit 1's range) and the ss3-scarcity-choice row fixes unit 3's check on day 48 (unit 2's range). That FIRM is fixed; the read now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:15-16 | FIRM | self-contradiction / contradicts row above | "A unit that assumes an earlier grade's row opens with a readiness check inside its days", but unit 2's row (line 143) uses day 24 (unit 1's range, days 1 to 24) and ss3-scarcity-choice keeps "the day 48 readiness check" (unit 2's range, days 25 to 48) | Replace with "opens with a readiness check, in its first days or in the last ten minutes of the respond day just before it (day 24 for unit 2, day 48 for unit 3, day 124 for unit 6)." (done) |
| frame.md:143 | SOFT | wording | "ss3-state-constitution; ss3-rules-rights stays here (settled by the expert read)" is garbled, and readiness logistics sit in the "Why this unit, here" column | "ss3-rules-rights and ss3-state-constitution stay here (settled by the expert read)"; move the day 24 and day 26 sentence to the teacher notes column |
| frame.md:113-114 | SOFT | precision | "Grade 4 teaches no slavery-trade or money content" sits beside ss4-choice-and-force, which names people "brought by force and enslaved" | "Grade 4 does not teach the Atlantic trade routes or money" |
| frame.md:83 | SOFT | seam completeness | ss2-nation-of-immigrants is also assumed by ss3-community-history (unit 7), not listed | Add "unit 7, ss3-community-history" to that row |
| frame.md:127 | SOFT | model source | perspective is also model_out of ss1-community-problems, not named as a source | Add ss1-community-problems to "Where it comes from" |
| frame.md:146 (unit 6) | SOFT | wording | "Native nations governed themselves while individual state voting eligibility depended on state rules" is unclear; the row says Native nations stood outside the new government. "Freeman" lacks a first name | Follow the row: "Native nations stood outside the new government"; "Elizabeth Freeman" |
| frame.md:76 | SOFT | fit to row | Says elected leaders and citizens are "maintained in grade 2"; the ss3-levels-of-government and ss3-rules-rights rows call them dormant (a readiness check and a reteach). Grade 2 rows (ss2-countries, ss2-nation-of-immigrants) do partly carry them | Say "partly kept in use in grade 2 (ss2-countries, ss2-nation-of-immigrants)" |
| frame.md:155 | SOFT | clarity | Check 3 asks unit 6's founding idea "in the civics task on unit 2's town and state government", which reads oddly | "asked through unit 2's town and state government content" |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none required. One optional item: ss3-levels-of-government and ss3-rules-rights call their grade 1 handoffs "dormant across grade 2", but ss1-elected-leaders hands on to ss2-countries and ss1-citizens to ss2-nation-of-immigrants. Suggested change: in both rows, replace "is dormant knowledge" with "is partly kept in use by ss2-countries (or ss2-nation-of-immigrants)". The rows still open with the readiness check.
For the layers below: none. The S&S places readiness checks on days 1, 24, 48 and 124 and marks 20 compressible days. Both match the frame as fixed.

Checked:
- Units 24+24+20+18+32+12+20 = 150; checks 2+2+2 = 6 and respond days 1+1+2 = 4, so 10 at course level; 160 = 32 weeks x 5; 40 minutes; 7 units; year term. All match frames.csv.
- Day ranges: unit 1 is days 1-24, unit 2 is 25-48, unit 3 is 49-68, check 1 is 69-71, unit 4 is 72-89, unit 5 is 90-121, check 2 is 122-124, unit 6 is 125-136, check 3 is 137-140 (week 28), unit 7 is 141-160. These agree with the cross-subject day ranges, and day 106 falls in unit 5. Days 24 and 26 are now covered by the stated rule.
- All 27 owned rows are placed exactly once: 6, 5, 4, 2, 6, 1 and 3 by unit. Each unit's standard list matches its rows' codes, and the C3 owned and practiced lists fit. MA.3.T6.2 is excluded, as the excluded file says. No code is claimed that another grade owns.
- Every grade 1 and grade 2 assumes appears in the seams table. Every hands_on target appears in the grade 4 table or the "handed past grade 4" note. Intra-grade order holds: primary-secondary (unit 4) comes before the colonial sources (unit 5), and the timeline (unit 5) comes before units 6 and 7.
- Grade counts: grade 3 has 27 rows, against K 19, grade 1 21, grade 2 18, grade 4 17 and grade 5 21.
- Facts: New Jersey women and free Black men voting until 1807; Elizabeth Freeman, 1781; Barnette, 1943; the 1780 Massachusetts constitution and John Adams; colony founding order St. Augustine, Jamestown, Plymouth; the 1622 Powhatan war; Georgia allowing slavery by 1751, so all thirteen colonies by the 1750s; Samoset as Abenaki; the nation names (Wampanoag Tribe of Gay Head (Aquinnah), Mashpee Wampanoag, Pamunkey, Menominee Indian Tribe of Wisconsin, Makah, Cherokee Nation in Oklahoma).
- Sensitivity controls match the rows: no family money, immigration or status questions; no reenactment, role play or simulation; "enslaved people" wording; sacred knowledge not taught; patriotic acts are optional; the paper path holds.
- `frame.py check`: 0 failures for this course, before and after the fix.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. frame.md:15-17 (the course in brief, Days). The new text reads: "A unit that assumes an earlier grade's row opens with a readiness check, in its first days or in the last ten minutes of the respond day just before it (day 24 for unit 2, day 48 for unit 3, day 124 for unit 6)."
`frame.py check`: 0 failures. Status flipped to PASS.
<!-- read-hashes {"frame:social-studies-grade-3": {"docs/courses/social-studies-grade-3/frame.md": "f6ce6a7c1b86b785"}} -->
