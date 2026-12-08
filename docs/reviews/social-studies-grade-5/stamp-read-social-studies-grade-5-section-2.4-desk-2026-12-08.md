STATUS: PASS
Line: section social-studies-grade-5 2.4 (trusted final read)

Read docs/courses/social-studies-grade-5/u02-4.md in full and every piece the node lists: assessment-25.md (with map-assessment25.svg), assessment-sources-25.md, claim-display-24.md, context-25.md, exit-24.md, fresh-checks.md, opener.md and repair-cues-26.md. I judged them against s02.md (the unit plan), days.csv days 24 to 26 (all columns), the items.csv rows for s02-X24, Q1a to Q9, R24, R26a to R26i and P24-1, the unit 2 lines of the frame and scope, DEFAULTS.md, UNIT-PLAN.md, the lens and AGENTS.md. Most of the section matches the layers above:
- Days, kinds, goals, codes and minutes match days.csv. Day 24 is 10+5+10+5+10. Day 25 is directions 1, read context 5, assessment 30, collect 4. Day 26 is 5+20+10+5.
- The pieces print the items.csv rows.
- Q8 ownership and E24's reserved sources match s02.
- Safety holds: no simulation, auction, reenactment, graphic image or slur, and no family disclosure.
- The facts check out: Georgia's ban from 1735 to 1750, the 1703 New York City count, Felix's January 1773 petition, Falconbridge in 1788, the Portsmouth petition of 1779, the Pennsylvania act of 1780 (service until 28), Massachusetts courts by 1783, and the Virginia laws of 1662 and 1667.

One FIRM was found and fixed: the section plan claimed to override the unit plan and printed its own prompts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/u02-4.md:26 and :32 | FIRM | contradicts layer above and itself | Line 26: "These operative directions supersede copied skeleton/unit-plan prompts where they conflict". Line 32 says everything inside the student-master markers is printed. Those prompts differ from s02.md and items.csv (for example, Q1 as one combined prompt with "Describe what the ownership record shows" instead of Q1c "Compare slavery in the two cities; name one thing M2 cannot show"). Line 26 also says items.csv holds the operative wording, and the pieces print the items.csv rows. The days.csv day 25 goal: "End-of-unit assessment, from two unseen sources and a map: how slavery began in the English colonies, that it was legal in every colony, and how common owning enslaved people was, early leaders among them; ...". | Removed the override sentence. Line 26 now reads "Item rows in items.csv hold the operative wording, as on the unit plan." Line 32's heading now reads "Planning draft of the student print, not printed. Children print the items.csv rows on d025.md, with assessment-sources-25.md; where a prompt below differs, the item row holds." Nothing tested changed. Fixed. |
| courses/social-studies-grade-5/u02-4/repair-cues-26.md:23 | SOFT | repair fit | The R cue ("how source dates help a researcher select relevant evidence") does not repair error R. s02 field 7 says "R: name who learns what and why". | "Name one audience, what it learns, and why that changes its understanding." |
| courses/social-studies-grade-5/u02-4/opener.md:38 | SOFT | pieces disagree | Says students retrieve "Georgia's place as last colony" from instruction. context-25.md:20 reads Georgia's 1735 to 1750 ban in the spoken lead-in for Q1b, and u02-4.md:130 has Q1b read from M2. | Drop "Georgia's place as last colony" from the opener line. |
| courses/social-studies-grade-5/u02-4/repair-cues-26.md:17 | SOFT | wording | "Locate Georgia's permission slip" is unclear. | "Locate the 1751 date when Georgia permitted slavery." |
| u02-4.md:55-58 | SOFT | key letters | The prose wrong-answer letters differ slightly from s02 (Q1 adds A and omits S; Q4 uses G for s02's x). The generated keys follow items.csv, so nothing is misprinted. | Align when next edited. |
| u02-4.md day 24 | SOFT | gate rule | The plan check flags shape-note on day 24 (no "Shared shape" note). This is baseline. | Add the note when next edited. |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above:
- s02.md Q1 and M2 (SOFT, owner's call): the spoken M2 lead-in gives Q1b (Georgia's ban to 1750) and Q1d (Washington's and Jefferson's records) almost directly, so those parts test reading a panel more than the day 18 content. Suggest that M2 give only the city counts, and that Q1b and Q1d be retrieved.
For the layers below:
- d026.md: R26a to R26i are judged but day 27 never hands them back (handbacks.csv). The last At home part is "Handoff" (lesson gate, baseline).

Checked:
- Day rows against days.csv: opens_min, check_min, part minutes.
- The assessment pieces against items.csv and s02 card A, card B and panels M1 to M8.
- E24, the day 24 claim display, the R24 and R26 retries and the repair cues.
- Sources and facts named above; reserved sources kept out of teaching.
- Safety and sensitivity; the paper path; 30-child timing; one scale.

Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. u02-4.md:26 and :32: the override sentence is removed, and the student-master block is marked as a planning draft subordinate to the items.csv rows.
Checks: unitplan.py 0 failures on u02-4.md. Plan lines on u02-4.md: shape-note day 24 only (baseline). gate.py --course social-studies-grade-5: 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:2.4": {"courses/social-studies-grade-5/u02-4/assessment-25.md": "51a466e816e54a0c", "courses/social-studies-grade-5/u02-4/assessment-sources-25.md": "e6d92a93049d30b7", "courses/social-studies-grade-5/u02-4/claim-display-24.md": "53c803bc82286ef0", "courses/social-studies-grade-5/u02-4/context-25.md": "ef3a08e9b96be73b", "courses/social-studies-grade-5/u02-4/exit-24.md": "28fee55833288473", "courses/social-studies-grade-5/u02-4/fresh-checks.md": "fedb0713001ea305", "courses/social-studies-grade-5/u02-4/opener.md": "c1476aa67abdf22b", "courses/social-studies-grade-5/u02-4/repair-cues-26.md": "b933a35a865d1dff", "docs/courses/social-studies-grade-5/u02-4.md": "3f55591af03ea875"}} -->
