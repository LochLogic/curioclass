STATUS: PASS
Line: section social-studies-grade-5 3.3 (trusted final read)

Read the section plan docs/courses/social-studies-grade-5/u03-3.md in full and its nine pieces (component-records.md, evidence-display.md, exit-masters.md, fresh-slips.md, key-u3.md pointer, opener.md, portrayal-notes.md, record.md, repair-guide.md) against s03.md, days.csv days 33 to 35, items.csv rows s03-X33 to s03-X35b, s03-P33 to s03-P35, s03-K33, s03-K34, s03-F33 to s03-F35 and the owned s03-Q1, s03-Q2a and s03-Q2b, and DEFAULTS.md. As found, the plan agrees with the unit plan and data on days, kinds, codes, minutes (10 + 10 + 12 + 8 = 40 each day; opens 10, check 8), exits, shapes, and sources and their sensitivity. Two FIRMs were found: the record added scored components to X35a and X35b that their stems and item steps do not ask for; and the three-level scale contradicted the unit plan's 0/1 component record. Both were fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-5/u03-3/record.md:21-22 | FIRM | steps score more than the stem | X35a carried "Bounded conclusion" and X35b carried "Limit". Neither stem nor the item steps ask for them, so a full answer would be marked not yet seen | The rows now match the item steps: "Agreement ; Different statements" and "Claim ; Two attributed details ; Reason for each" |
| docs/courses/social-studies-grade-5/u03-3.md:7 | FIRM | contradicts unit plan | s03.md section 7 records "each component as 0 or 1"; the section uses only the three-level scale | Added: "For the unit record, shown is 1; the other two are 0." |
| docs/courses/social-studies-grade-5/u03-3.md:39; exit-masters.md:60 | SOFT | print error | "our kingdoms commercial interests" is missing its possessive apostrophe | "our kingdoms' commercial interests" |
| courses/social-studies-grade-5/u03-3/component-records.md:36-38 | SOFT | credit | All six records are made up, yet the page credits the Stamp Act Congress resolutions | Replace with "Curio Class made-up records" |
| courses/social-studies-grade-5/u03-3/fresh-slips.md:15-17 | SOFT | repair aim | F33 (a request's method) does not test J (missing coercion); a child can answer "request" without separating threats | Add a threat line to a future version of the case |
| courses/social-studies-grade-5/u03-3/exit-masters.md:15-60 | SOFT | source use | s03.md says to print the exact original selections. The cards print only renderings, and no original line is given for the teacher to read aloud | Add the original quoted line under each card for teacher reading |
| scripts/plan.py output | SOFT | check | "shape-note" FAIL on days 33, 34 and 35. The line fires for every section in the course, so it is systemic | Needs a course-level "Shared shape" note convention |

Counts: 2 FIRM, 5 SOFT.

Items whose printed task or key changed: none (only the record's component columns changed; stems and keys are untouched)
For the layer above: s03.md section 7 says "Record each component as 0 or 1", while every unit 3 section and key uses shown / shown with help / not yet seen. Add "(shown = 1; shown with help and not yet seen = 0)". The same section's "100 for 25" should read "120 for 30".
For the layers below: none

Checked:
- Days 33 to 35 against days.csv and s03.md: kinds, codes, minutes, exits, shapes and repair routing (E32 on 33, E33 on 34, E34 on 35, E35 on 36)
- Every exit, practice, example and fix item, plus owned Q1, Q2a and Q2b: one ask, transfer, keys, record components against item steps
- Source cards against the s03.md reserved selections (Charleston 1769, Port Act and May 13, 1774 letter, Franklin 1766, repeal preamble)
- Sensitivity: violence named plainly, Attucks's intentions left uncertain, invented records labeled, no reenactment or disclosure
- Timing for 30 children; public-talk caps; per-child paper

Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. record.md: the X35a and X35b component lists now match the item steps.
2. u03-3.md line 7: the scale is mapped to the unit plan's 0/1 record.

Checks: unitplan.py PASS for u03-3.md. plan.py shows only the course-wide shape-note lines (unchanged). printday and keypages show no FAIL. gate.py: 0 failing findings, no new failing lines, no "changed upstream". Result after fixes: PASS.

Final message to the lead: 3.3 PASS. 2 FIRM found and fixed (the record's extra X35a/X35b components; the 0/1 scale mapping). 5 SOFT. No item changed. Layer above: the s03.md 0/1 scale wording and "120 for 30".

<!-- read-hashes {"section:social-studies-grade-5:3.3": {"courses/social-studies-grade-5/u03-3/component-records.md": "308e3b0bd3b4c954", "courses/social-studies-grade-5/u03-3/evidence-display.md": "1f1483a8287d46e4", "courses/social-studies-grade-5/u03-3/exit-masters.md": "5b9bb20316b47212", "courses/social-studies-grade-5/u03-3/fresh-slips.md": "0e7bdf1e27965280", "courses/social-studies-grade-5/u03-3/key-u3.md": "aca2ecb6d5f72c27", "courses/social-studies-grade-5/u03-3/opener.md": "3f1149b68c19e231", "courses/social-studies-grade-5/u03-3/portrayal-notes.md": "f28c106f88316f1d", "courses/social-studies-grade-5/u03-3/record.md": "f18ca5a4045d5b41", "courses/social-studies-grade-5/u03-3/repair-guide.md": "c1ddb1497a349d35", "docs/courses/social-studies-grade-5/u03-3.md": "14bec42fcae934ec"}} -->
