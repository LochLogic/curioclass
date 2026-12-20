STATUS: FAIL  
Line: section science-grade-7 1.2

I read the complete section plan for days 7 to 12, the unit plan, the relevant course records and the governing lesson and engine rules. The six planned days have coherent goals, appropriate investigation phases and feasible overall time allocations. The section is not ready for the final read. Its required pieces are absent, its equipment-free route substitutes invented observations for required real records, and its delayed exit response is missing from the hand-back data.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u01-2.md:71,84,102,115,117,134-139,147,182` | FIRM | lost | The entire `courses/science-grade-7/u01-2/` directory is absent. Field 11 explicitly leaves the evidence sheets unmade. There is no section opener, ingredient table, observation card, comparison checklist, product record, candidate grid or repeated-run record to inspect. The planned comparisons depend on those records. `LESSON-DAY.md:32-40,419-420` requires the section opener and science data sheets. | Supply the section opener and all named reusable pieces. Include the actual evidence, conditions, provenance, missing cells, blank response spaces and teacher guidance. Register the pieces in the applicable materials and source rows. Submit the complete section for rereading. |
| `u01-2.md:56,90-92,122` | FIRM | content | The plan uses an invented observation card even when safe trials cannot be conducted at all. `frame.md:57-60` requires a no-kit data sheet of real readings. The invented fallback allowed by `DEFAULTS.md` for a failed reading cannot supply that entire route. This affects both investigation days. | Supply an attributed record of actual separate and combined trials, including the water blank and measurement conditions, for rooms unable to conduct the investigation. Identify the limitations of supplied evidence. Retain the clearly labeled invented card for failed readings and practice. |
| `u01-2.md:153`; `handbacks.csv` | FIRM | handoff | E12 sends unresolved H errors and written feedback across the day 13 check to day 23. No hand-back row records either destination. The table contains six incoming routes for this section and no outgoing route from day 12. `LESSON-DAY.md:157-158` requires delayed hand-backs to follow that data. | Add the two day 12 to day 23 routes specified below. Use the existing feedback and identification-group time in `s01.md:158`. Preserve the day 13 check and day 14 response unchanged. |
| `u01-2.md:101-102,117,119` | SOFT | content | Day 9 asks students to separate the effects of stirring and combining. All four trials are stirred. They control stirring while testing combinations, but cannot estimate the effect of stirring itself without an unstirred comparison. | Replace the final instruction at line 102 with “Mark the stirred-water blank and the single-ingredient trials. Explain how these comparisons hold stirring constant while testing whether combining the ingredients matters.” |
| `u01-2.md:102-104,108` | SOFT | one-adult | Fifteen pairs produce drafts, ten trios reconcile them into ten plans, and then thirty students each annotate a copy. The plan does not explain how the ten newly written plans become thirty usable individual copies during class. | Give every student a four-row planning sheet at the outset. During reconciliation, have each member record the agreed procedure on their own sheet. Exchange one sheet per trio and return it before individual annotation. |
| `u01-2.md:92,117-118` | SOFT | timing | The wash calculation uses every available second. Six stations with five students each at 36 seconds take 180 seconds. Adding 60 seconds for trays and 60 for goggles gives exactly 300 seconds. There is no separate allowance for walking or changing places. The existing capacity check prevents this from being an unavoidable overrun. | Specify that each 36-second turn includes changing places and reaching the station. Verify that schedule beforehand. Use the supplied-record route if the whole cleanup cannot fit safely. |
| `u01-2.md:134-135` | SOFT | engine | Day 11's solo grid repeats the four candidates just classified publicly. Turning the shared grid over removes the visual answer but leaves students able to reproduce the classifications from memory. The required explanations and fresh E11 still provide individual evidence. | Change one record or introduce a different missing test on the individual grid. Require students to justify any classification that changes. Retain the 16-minute allocation. |
| `u01-2.md:176` | SOFT | safety | The one-child directions mention goggles for the child alone and prescribe a blank first on both wet days. The unit requires protection for everyone, and day 8 specifies two separate ingredient trials. | State that parent and child both wear fitted splash goggles throughout handling and cleanup. Specify two separate ingredient trials on day 8 and the blank followed by the three ingredient comparisons on day 10. |

Counts: 3 FIRM, 5 SOFT.

**Data fixes for the lead**

- Add to `data/plans/science-grade-7/handbacks.csv`, using the column order `from_day,to_day,what,where,minutes,error,note` and the receiving plan's exact equivalent role headings if they differ.

```csv
12,23,s01-X12,Groups,5,H,Use the existing identification group to repair the claim that one matching property proves identity
12,23,s01-X12,Return and sort,5,,Read individual written feedback on the candidate and proposed repeat during the existing feedback-reading allocation
```

- Use the established day 12 exit ID when its item row is created. `s01-X12` follows the existing `s01-X6` convention. The routes share the response time already allocated in unit field 7.
- Extend the existing `materials.csv` use lists for splash goggles, hand-washing supplies and goggle wipes to include days 8 and 10. Extend the notebook, exit ticket and record sheet through days 7 to 12, and the question board through days 10 and 12. Preserve the existing uses.
- Add material and source rows for the missing pieces when their actual contents, filenames and provenance are available. The checked 25 mL measuring-cup row already covers both wet days.

**For the layer above**

- `docs/courses/science-grade-7/s01.md:96,125` contains two different day 12 exit specifications. The fixed exit supplies a single density comparison and asks for a repeat measurement. The goal map requires students to interpret a new repeated record and explain its support for a claim. Section E12 reproduces the fixed item accurately. Reconcile the unit plan by supplying repeated observations in the fixed exit and asking students to interpret them and name a challenging repeat, preserving the day 12 goal in `days.csv:13`, “Use repeated gas-property evidence to challenge an identification claim.” Update the corresponding key and section copy together after the unit decision. The present section's individual writing already addresses repeated evidence.
- `DEFAULTS.md` permits invented fallback records, while `frame.md:57-60` requires real evidence for the no-kit route. Clarify the defaults by explicitly distinguishing an isolated failed reading from a room unable to conduct the investigation.

**For the layers below**

No day files were available for days 7 to 12. No individual day faults are asserted. The day writer will need to preserve the recorded readiness slots, name the missing materials and safety preparations, and implement the two-sided exit responses, including day 23's delayed pickup.

**Checked / not checked**

- Read the complete section and unit plans, relevant frame and scope provisions, `DEFAULTS.md`, the specified engine and lesson rules, and the applicable assessment, error, hand-back, material, source, standards and ledger records. No section 1.2 item rows or source rows currently exist.
- All six planned days total 50 minutes.

| Day | Planned minutes | On your own | Show |
|---|---|---:|---|
| 7 | 5 + 5 + 5 + 12 + 15 + 3 + 5 = 50 | 15 | mark the page |
| 8 | 5 + 5 + 17 + 5 + 10 + 3 + 5 = 50 | 10 | jot |
| 9 | 5 + 7 + 15 + 5 + 10 + 3 + 5 = 50 | 10 | jot |
| 10 | 5 + 5 + 3 + 12 + 5 + 15 + 5 = 50 | 15 | mark the page |
| 11 | 5 + 7 + 10 + 16 + 7 + 5 = 50 | 16 | boards |
| 12 | 5 + 5 + 13 + 12 + 5 + 5 + 5 = 50 | 12 | jot |

- Individual work totals 78 of 300 minutes, or 26%. The five investigation days alone provide 62 of 250 minutes, or 24.8%. Day 11's explicit engine has 17 minutes of Teach and Together, 16 independent minutes and seven partner minutes. All meet their applicable floors.
- The planned retrieval, teacher response to each Show, named previous-exit groups and individual exits are present. The day 7 repair divides five minutes into two for C and three for J. The day 10 trial sequence uses 5 + 2 + 5 = 12 minutes with ten parallel kits. Four 25 mL trials require exactly 100 mL per trio, with separate rinse water. A pair exchange uses 2 × 45 = 90 seconds of a three-minute Share. A trio round uses 3 × 45 = 135 seconds in parallel.
- Both requested `dayshape.py report` runs completed. Neither named section 1.2 or days 7 to 12. Other sections had findings.
- `lesson.py check` stopped with `FileNotFoundError: No usable temporary directory found` in the read-only sandbox. The filtered output showed no section-specific FAIL before termination. `frame.py check science-grade-7` completed with zero failures.
- Checked the six-property assessment boundary against [MS-PS1-2](https://www.nextgenscience.org/pe/ms-ps1-2-matter-and-its-interactions), the ingredient and gas investigation sequence against the [OpenSciEd 7.1 Teacher Edition](https://d16dnhlej6sizh.cloudfront.net/assets/portal/1670347273-7.1%20Teacher%20Edition.pdf), and protection and cleanup guidance against the [ACS secondary-school laboratory safety guidelines](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/publications/acs-secondary-safety-guidelines.pdf) and [ACS middle-school acid and base activity](https://www.acs.org/middleschoolchemistry/lessonplans/chapter6/lesson9.html).
- The error examples and the assertion about a stirred blank bubbling are marked from memory in the plan. Treat a bubbling blank as a possible observation or an invented case. No particular blank result was independently verified.
- No stock-specific safety data sheets, student pieces, figures, printed keys, classroom trials or day-level Tomorrow sections were available to verify. No blind key read was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:science-grade-7:1.2": {"docs/courses/science-grade-7/u01-2.md": "aa3418760e23ad11"}} -->
