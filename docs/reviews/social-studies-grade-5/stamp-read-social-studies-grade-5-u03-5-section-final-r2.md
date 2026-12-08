STATUS: PASS
Line: section social-studies-grade-5 3.5 (trusted final read)

Read the section plan docs/courses/social-studies-grade-5/u03-5.md in full and its 13 pieces (closing-display.md, end-assessment.md, evidence-sort.md, exit-masters.md, fresh-slips.md, key-u3.md pointer, map-access.md, navigation-notes.md, opener.md, priority-retries.md, readiness.md, record.md, repair-guide.md), plus locator-exit.svg, locator-end.svg and navigation-teach.svg. I judged them against s03.md, days.csv days 39 to 43, and items.csv rows s03-X39a to s03-X41, s03-P39 to s03-P41, s03-P39-2, s03-K39-1, s03-F39 to s03-F41, s03-Q1 to s03-Q9b, s03-F43-* and s03-R43a/b. To confirm the Q1-before-Q2 sequencing, I opened d042.md only. As found, days, kinds, codes and minutes agree (39 to 41: 10 + 10 + 12 + 8; 42: 38 + 2 with Q allocations summing to 38; 43: 5 + 20 + 5 + 10). Sources, renderings and keys are historically sound (Parker, Barker, resolve 8, C's policy dates, Q5 outcomes). Three FIRMs were found and fixed: record components that score beyond their stems; plan text contradicting item rows (the E39 key, quoted retry and readiness prompts, and the claim that "No items.csv exists"); and the scale contradicting the unit plan's 0/1 record.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-5/u03-5/record.md:20,29,34 | FIRM | steps score more than the stem | X40 added "Evidence limits", Q4b added "Unequal participation" and Q7b added "Limit". None is in the stem or the item steps | The rows now match the item steps: X40 "Condition ; Two attributed details ; Two reasons"; Q4b "Earlier development ; Revolutionary significance"; Q7b "Constructed portrayal ; Public representation" |
| docs/courses/social-studies-grade-5/u03-5.md:31,33 | FIRM | contradicts data / itself | Line 31 said "No items.csv exists to correct" though line 48 copies stems from items.csv. The E39 key differed from s03-X39b's answer and required "private motives of Attucks remain unknown", which the stem does not ask. The quoted F43 and R43 prompts (lines 73-83) differ from their rows | Line 31: "Item rows in items.csv hold the operative wording; quoted prompts below that differ are planning paraphrases." The E39 key was replaced with the s03-X39b answer, word for word |
| docs/courses/social-studies-grade-5/u03-5.md:7,31 | FIRM | contradicts unit plan | s03.md section 7 says "Record each component as 0 or 1"; the section used only three levels and "no points" | Line 7 adds "For the unit record, shown is 1; the other two are 0." Line 31 now says "no points on student papers" |
| s03-Q8b steps (items.csv) | SOFT | steps vs stem | The "Historical scope" step is not asked by the printed stem; s03.md's "about the colonial conflict" was dropped | See For the layer above |
| s03-Q7a (aligned to s03.md M) | SOFT | given away | The printed reference names which street each site is on, beside a schematic labeled with those streets, so Q7a is copying, not locating | See For the layer above |
| courses/social-studies-grade-5/u03-5/priority-retries.md:14-94 | SOFT | labels | The branches are labeled by one letter (A, D, F, G, J, U), while the plan groups letters (A/B/H/T and so on), so a teacher must map them | Use the plan's grouped labels in the headings |
| courses/social-studies-grade-5/u03-5/exit-masters.md:43,61 | SOFT | layout | Each card runs the second source's caption onto the first source's line | Start each caption on its own line |
| courses/social-studies-grade-5/u03-5/closing-display.md, evidence-sort.md | SOFT | print | "Original summaries, not historical quotations" sits under link-only credits, and the Wheatley passage is not printed | Print the short teaching summaries on the sheet |
| scripts/plan.py output | SOFT | check | "shape-note" FAIL on days 39, 40 and 41. The line fires for every section in the course, so it is systemic | Needs a course-level "Shared shape" note convention |

Counts: 3 FIRM, 6 SOFT.

Items whose printed task or key changed: none (the record's component columns and the plan's key copy now match the items; no stem or key was changed)
For the layer above:
1. s03-Q8b: either drop the "Historical scope" step or add "about the colonial conflict" to the stem, as s03.md Q8 says.
2. s03.md Q7a/M: give the street reference apart from the outline, or unlabeled, so that placement is a transfer and not a copy. Otherwise keep it as named "schematic locating only".
3. s03.md section 7: map the 0/1 record to the three-level scale, and change "100 for 25" to "120 for 30".
For the layers below: none (d042.md already cuts the Q1 panel before Q2, as the plan requires)

Checked:
- Days 39 to 43 against days.csv and s03.md: minutes, exits, repair routing, readiness on 43 sent to day 45
- Every exit, practice, fix, retry, readiness and Q item: stems against items, keys, record components against steps, one ask, transfer
- The assessment packet against the student master; sources and facts (Lexington accounts, resolve 8, policy dates, Bunker Hill, Dorchester, March 1776, D cards, Revere 1768 print)
- Map pieces: schematic labels and day 39 versus day 42 targets kept distinct; the authentic map is recorded as not yet seen
- Sensitivity: no reenactment, Attucks's motives left unknown, invented cases labeled, no disclosure
- Timing for 30 children; at most four groups; one branch per child

Not checked: day files (d042.md opened only to confirm the Q1 sequencing).

The read found 3 FIRM. Fixed and re-checked:
1. record.md: the X40, Q4b and Q7b components now match the item steps.
2. u03-5.md line 31 and the E39 key: they now defer to and copy the item rows.
3. u03-5.md lines 7 and 31: the scale is mapped to the unit plan's 0/1 record.

Checks: unitplan.py PASS for u03-5.md. plan.py shows only the course-wide shape-note lines (unchanged). printday and keypages show no FAIL. gate.py: 0 failing findings, no new failing lines, no "changed upstream". Result after fixes: PASS.

Final message to the lead: 3.5 PASS. 3 FIRM found and fixed (the record's extra components on X40, Q4b and Q7b; plan copies of data; the 0/1 scale). 6 SOFT. No item changed. Layer above: the s03-Q8b "Historical scope" step, the Q7a reference giving the answer away, and the s03.md scale and marking arithmetic.

<!-- read-hashes {"section:social-studies-grade-5:3.5": {"courses/social-studies-grade-5/u03-5/closing-display.md": "139f03ee47ed1bde", "courses/social-studies-grade-5/u03-5/end-assessment.md": "8c8f44e380e6fd14", "courses/social-studies-grade-5/u03-5/evidence-sort.md": "4598c7e516bc5331", "courses/social-studies-grade-5/u03-5/exit-masters.md": "322adf90f3a89cf8", "courses/social-studies-grade-5/u03-5/fresh-slips.md": "a1bcfdbb216f442c", "courses/social-studies-grade-5/u03-5/key-u3.md": "e3520a40f39a8894", "courses/social-studies-grade-5/u03-5/map-access.md": "3a6173d58c6d75ab", "courses/social-studies-grade-5/u03-5/navigation-notes.md": "4c56e9c393176766", "courses/social-studies-grade-5/u03-5/opener.md": "49635b026ee69e50", "courses/social-studies-grade-5/u03-5/priority-retries.md": "a4d56807794f09db", "courses/social-studies-grade-5/u03-5/readiness.md": "8f106c189dd515ae", "courses/social-studies-grade-5/u03-5/record.md": "6808613e11d80055", "courses/social-studies-grade-5/u03-5/repair-guide.md": "80d320c34fe17e83", "docs/courses/social-studies-grade-5/u03-5.md": "b59eb2195c806059"}} -->
