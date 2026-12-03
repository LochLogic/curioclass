STATUS: PASS
Line: prog career-and-technical-education 10
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/cte.csv, the grade 10 Pathways rows, with the grade 8 rows they assume; `progression.py check cte` (0 failures); the latest Codex read v82 (FAIL, 16 FIRM under the old rubric), the fix run x83 (applied 28; its PR 429 was closed) and PR 441, which kept its row fix.

Verdict: All 122 owned and 106 carried grade 10 codes resolve to one owner, every prerequisite has its grade 8 handoff, and every incoming model has a grade 8 source (v82 agrees). The row faults v82 found are fixed in the rows: the accounting task now supplies the previous quarter's statement, so the largest change can be found; the digital-data practice requires each student's spreadsheet entry and chart operation, with paper-only recorded as not met; the effects practice keeps or changes the decision on the evidence (PR 441). Sensitive sub-clusters keep their swap and teacher steps, and no route is the default. No hard fault remains in the rows.

Earlier findings: v82 listed 16 FIRM. Under this rubric: the accounting, digital-data and effects items are row faults and are fixed. The leave-out scope (rows 146, 153, 163 to 166), the Water Systems day, the Education lesson load, the short-path items, the three-option project, the grade 8 plan reopenings, the cluster-map check, the hours-and-conditions comparison, the ballot order and the goal revisits are course-page items, below. The construction takeoff, the out-of-class fallback and the credential cell are SOFT, below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/cte.csv:135 | g10-sub-construction-construction-planning | SOFT | task inputs | a takeoff from a price sheet alone gives prices, not quantities | "from a dimensioned shed drawing and a unit-price sheet" | grade 10 construction field task |
| data/progressions/cte.csv:229 | g10-all2-in-and-out-of-class | SOFT | standard part | the "use a class project" fallback leaves ALL2.A7 and R7 with no outside-class learning | offer a free school-supported activity outside the class (a club session, a tutoring hour) as the fallback | grade 10 portfolio entry |
| data/progressions/cte.csv:182, 228 | g10-prac-10-plan-path, g10-all2-full-plan | SOFT | career route | the plan must reach a "first credential", but some routes the course itself shows (self-taught, a first paid commission) have none | "to the first credential or first entry step of the chosen job" | grade 10 plan template |

For the lower layers:
- Career pathways 9 to 12 frame: the leave-out for the six sensitive sub-clusters is a section swap inside unit 2, not "this unit"; Water Systems stays outside the leave-outs on day 37 (v82 sensitive-ground items; closed PR 429 log).
- Frame and scope: the Education lesson does not fit its one slot; the 64-session path needs its own route for the rows that compare three clusters or weigh three options (closed PR 429 "At 64 sessions" notes, log on file).
- Frame and days: a student who starts at grade 10 has no grade 8 plan to reopen; the cluster-map check sorts by field, not training level; days 29 and 39 compare hours and conditions; the ballot comes after its prerequisite; each block closes with the goal revisit.

For the layer above: none.

For the owner: no row fix is needed for this slice to pass.

Counts: FIRM 0. SOFT 3. Lower-layer items 3.

<!-- read-hashes {"prog:career-and-technical-education:10": {"data/progressions/cte.csv#10": "c0270cef73af8153"}} -->
