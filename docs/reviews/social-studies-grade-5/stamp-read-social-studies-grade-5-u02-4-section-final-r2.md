STATUS: PASS
Line: section social-studies-grade-5 2.4 (trusted final read)

Read the section plan docs/courses/social-studies-grade-5/u02-4.md in full and its eight pieces (assessment-25.md with map-assessment25.svg, assessment-sources-25.md, claim-display-24.md, context-25.md, exit-24.md, fresh-checks.md, opener.md, repair-cues-26.md) against s02.md, days.csv days 24 to 26, items.csv rows s02-X24, s02-P24-1, s02-Q1a to s02-Q9, s02-R24, s02-R26a to s02-R26i, and DEFAULTS.md. As found, the section was close: days, kinds, codes, minutes (40 each day; Q allocations sum to 30), data contracts, E24 and Q8 ownership, sources and sensitivity controls agree with the unit plan. Four FIRMs were found: a source sheet line that gave away part of Q3a and departed from the plan's print master; a self-contradiction on whether panels supply Georgia's year; the day 26 retry bank disagreeing with its item rows; and the scoring scale contradicting the unit plan's 1/0 component record. All four were fixed in the section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-5/u02-4/assessment-sources-25.md:17-19 | FIRM | answer given away; contradicts plan | B printed "These statements concern denied legal security, not the absence of family bonds," which hands students the Q3a family/security contrast (error D) and is not in the plan's student master, which the plan says is printed word for word | B body replaced with the plan's master wording: "Our children's lives remain under others' control. We cannot securely possess property. / We ask the province's government for relief from slavery." |
| docs/courses/social-studies-grade-5/u02-4.md:130; courses/social-studies-grade-5/u02-4/opener.md:38 | FIRM | section contradicts itself | M2 (plan line 52, unit plan M2, context-25 M2) gives Georgia's dates, yet line 130 and the opener said panels do not supply "Georgia permission year" | Now: students retrieve "Georgia's place as the last colony to permit slavery" (plan) / "Georgia's place as last colony" (opener) |
| docs/courses/social-studies-grade-5/u02-4.md:65,73 | FIRM | contradicts data | R26-H case is "a bridge" but s02-R26h is a clock tower; the quoted R26 prompts differ from the item stems, and no row mapping is given | "bridge" changed to "clock tower"; added "Rows s02-R26a to s02-R26i, in this order, hold the operative wording." |
| docs/courses/social-studies-grade-5/u02-4.md:86,122 | FIRM | contradicts unit plan | s02.md section 7 records "1 meets, 0 needs repair"; the section said "no numerical marks" and "no points" | Line 122: "for the unit record, shown is 1 (meets), the other two 0 (needs repair). No points on student papers." Line 86: "no numerical marks on papers." |
| courses/social-studies-grade-5/u02-4/context-25.md:26-27 | SOFT | answer support | The M5 panel says the wages went to enslavers, which is Q5's payment-control component. This aligns up to s02.md M5 | See For the layer above |
| docs/courses/social-studies-grade-5/u02-4.md:55,57 | SOFT | error letters | Q1's wrongs omit S (unit plan d), and Q3's omit N (unit plan b) | Add "no leader enslaved anyone (S)" to Q1 and "court order (N)" to Q3 |
| courses/social-studies-grade-5/u02-4/repair-cues-26.md:23 | SOFT | repair aim | The R cue (source dates help a researcher) does not repair importance to an audience | "Name who learns what from the inquiry and why it changes their view." |
| courses/social-studies-grade-5/u02-4/assessment-sources-25.md:22-23 | SOFT | copy drift | The Mara record says "Her enslaver" and "threatens punishment"; the plan master says "An enslaver" and "threatens further punishment" | Align on the next edit; no scoring effect |
| docs/courses/social-studies-grade-5/u02-4.md:167 | SOFT | source label | The handoff links "Smith chapter 3"; the section uses chapter 2 | Rename the link "Smith chapters 2 to 3" |
| scripts/plan.py output | SOFT | check | "shape-note: u02-4.md day 24" FAIL. The same line fires for every section in the course, so it is systemic, not this section | Needs a course-level "Shared shape" note convention |

Counts: 4 FIRM, 6 SOFT.

Items whose printed task or key changed: s02-Q3a, s02-Q3b, s02-Q8a (their printed source B text changed; stems and keys unchanged)
For the layer above: (1) s02.md M5: drop "to their enslavers" / "Hiring grants no freedom" (e.g. "he seeks to hire two enslaved tailors"), so that Q5's payment and status components are inferred, not heard. (2) s02.md error register H, day 24: "underline one relevant detail per source" conflicts with the section's no-paired-underlining rule before E24; change it to "label one relevant detail per source and draw its link". (3) s02-Q8b steps: "Two attributed details" overlaps s02-Q8a's selection; change it to "Each detail named with its source maker" so one choice is not scored twice.
For the layers below: none

Checked:
- Days 24 to 26 kinds, goals, codes, minutes (40/40/40), opens and check minutes, data contracts, against days.csv and s02.md
- Every Q, E24, P24-1, R24 and R26 item: one ask, transfer, keys and samples, the order of teaching before assessment
- Source facts: Falconbridge 1788, Felix January 1773 petition, Virginia 1662/1667, Georgia 1751, New York 1703 at 42 percent, Pennsylvania 1780 (age 28), Massachusetts by 1783, Portsmouth 1779
- Map M3 arrows and labels; print word caps; sensitivity (invented people labeled, no disclosure, no reenactment)
- Timing for 30 children; the repair group cap; collection of per-child paper

Not checked: day files.

The read found 4 FIRM. Fixed and re-checked:
1. assessment-sources-25.md B: the hint sentence was removed and the plan's master wording restored.
2. u02-4.md line 130 and opener.md line 38: the Georgia retrieval wording was reconciled with M2.
3. u02-4.md R26 bank: clock tower, plus the operative row mapping.
4. u02-4.md lines 86 and 122: the scale now maps to the unit plan's 1/0 record.

Checks: unitplan.py PASS for u02-4.md. plan.py shows only the course-wide shape-note line (unchanged). printday and keypages show no FAIL. gate.py: 0 failing findings, no new failing lines, no "changed upstream". Result after fixes: PASS.

Final message to the lead: 2.4 PASS. 4 FIRM found and fixed (a source B hint, the Georgia retrieval contradiction, the R26 bank versus its rows, the 1/0 scale). 6 SOFT. Printed source changed for Q3a, Q3b and Q8a. Layer above: the M5 wording, register H on day 24, and the s02-Q8b steps.

<!-- read-hashes {"section:social-studies-grade-5:2.4": {"courses/social-studies-grade-5/u02-4/assessment-25.md": "8e00ad943f6fc10e", "courses/social-studies-grade-5/u02-4/assessment-sources-25.md": "e6d92a93049d30b7", "courses/social-studies-grade-5/u02-4/claim-display-24.md": "53c803bc82286ef0", "courses/social-studies-grade-5/u02-4/context-25.md": "54a40b7e32a242c4", "courses/social-studies-grade-5/u02-4/exit-24.md": "28fee55833288473", "courses/social-studies-grade-5/u02-4/fresh-checks.md": "fedb0713001ea305", "courses/social-studies-grade-5/u02-4/opener.md": "c1476aa67abdf22b", "courses/social-studies-grade-5/u02-4/repair-cues-26.md": "b933a35a865d1dff", "docs/courses/social-studies-grade-5/u02-4.md": "1e502b938a346215"}} -->
