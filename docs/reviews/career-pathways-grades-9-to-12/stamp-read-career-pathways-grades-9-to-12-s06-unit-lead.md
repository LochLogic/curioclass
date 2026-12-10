STATUS: PASS
Line: unit career-pathways-grades-9-to-12 6

Lead read of Unit 6 (The applied project), after three contributor reads that each failed. I read s06.md in full with its rendered facts, the frame's unit 6 row and every line naming it, the scope's unit 6 section, the readiness table, the short, folded and early-leave paths and "For the lead", days.csv rows 79 to 96, the twelve owned progression rows and their g8 handoffs, APPROACH.md, the lens, UNIT-PLAN.md and AGENTS.md's read rules. Every FIRM the contributor reads fixed in s06.md still stands fixed (the cadence and short path, readiness items and keys, the grade 9 first teaching, the panel staffing for 30, the short-path minutes, the advance notice on day 79, item 3's sufficiency rule, item 4's register key, item 10's paper second try, written feedback on the attachments, and the fold days). One new FIRM was found and fixed. The source ratings (item 4, CD3.R3) and the annotated log entry (item 5, ALL1.A8) were scored from day 84 and day 87 work with no written-feedback step before revision. Two items the contributor reads held open do not make s06.md wrong. The frame's "link in data that is not a cause" readiness item breaks rule 2: a year-before row is retrieval, as the scope's "For the lead" item 1 says, and s06.md follows that rule along with the scope and days.csv. The rendered "begun here" ownership gloss is the renderer's output. s06.md:18 states the grade 8 ownership correctly. Both are listed for the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:61, 122 | FIRM | Feedback before scoring | Items 4 (source ratings) and 5 (annotated log entry) are read from the folder and scored. The day 84 ratings and the day 87 annotation were never collected for written feedback, and on either path the day 90 revision list leaves them out. UNIT-PLAN field 5: work scored from an earlier day counts only after written feedback and a chance to revise. | Collect the source log with its four ratings on day 84 and mark one next move on each. Students revise the weakest rating on day 87. The annotated entry is collected with the day 87 reflections. On the nine-session path, day 88's written comments cover the day 84 ratings. Fixed. |
| frame.md:145 (rendered "Why this unit, here") | Note, home outside s06.md | Readiness | The frame lists "a link in data that is not a cause" as a day 80 readiness item. The rule makes alg1-correlation-causation (the year before) retrieval. The scope (its readiness table and "For the lead" 1) and the day 80 note put it on day 88 and sample g8-cd2-3-facts-for-choices instead. s06.md follows them (R4 and the day 88 retrieval). | Frame change, listed for the layer above. |
| rendered field 2 (scripts/unit_skeleton.py:1772) | Note, home outside s06.md | Ownership | The gloss calls ~CD3.K3/A3, ~ALL1.K8, ~ALL2.K3/A3, ~CD2.K3/A3 and ~ALL1.K6/A6 "begun here; owned and assessed later". Grade 8 owns them, and this is the last career course. | Renderer change, listed for the layer above. |
| s06.md:158 | SOFT | Exit | The day 82 layout choice can be made by elimination: only A meets both limits. | Give two feasible layouts with a cost-time trade-off and ask for a recommendation that uses both figures. |
| s06.md:145 | SOFT | Panel days 2 and 3 | The desk work for non-panel students is named only for day 91. On days 92 and 93, 10 of 30 students hold no peer seat in a given slot, and their task is unstated. | Name one task, such as the year-end plan line or a rehearsal of the day 94 portfolio note. |
| s06.md:28 | SOFT | Placement | The short and early-leave calendars sit in field 3. They read more easily beside field 1's header. | Move them or cross-reference them. |
| s06.md:206 | SOFT | Wording | "The paper tabs serve the same purpose as browser tabs" is a little loose. | "Each paper sheet stands in for one tab in a live check." |

Counts: 1 FIRM, 4 SOFT (plus two notes whose home is outside s06.md).

For the layer above:
1. frame.md:145, in the "Why this unit, here" readiness sentence: replace "and a link in data that is not a cause" with "and enough facts for a choice (g8-cd2-3-facts-for-choices)". Keep the `alg1-correlation-causation` retrieval on the evidence day (88). This matches the scope's "For the lead" item 1 and days.csv day 80.
2. frame.md:145 and the library cross-subject row (frame.md:174): give the four lateral-reading steps days.csv day 84 uses (stop, investigate the source, look for better coverage, trace the claim to its original), not three.
3. Shared renderer (scripts/unit_skeleton.py:1772 to 1777): for the nine carried ~ learner-goal codes, print "owned in grade 8; carried at higher demand here", taken from the progression's owner row. For "four-minute slot ... 40 minutes", render the per-slot budget, not a total for the items.

For the layers below: none.

Checked:
- 14 days by kind (2 understanding, 8 application, 3 check, 1 respond) and section 6.1 against days.csv. unitplan.py checks the day list word for word, and it passes. Short path: days 81, 82, 84, 88, 90 and 91 to 94, as the scope folds 83, 85, 86, 87 and 89. Folds: 87 into 86, then 85 into 83. Early leave: days 80 to 88, readiness on day 79.
- Readiness: R1 to R4 (two APPROACH items plus the scope's two g8 rows) at 4 x 2 + 2 = 10 minutes. Keys recomputed (75%, 2023, 48 of 80, meeting nights). Reteach 5 + 3 + 2 = 10. The retrieval days match the retrieves column. The day 47 key matches the unit 1 card (a dated fact between listing and weighing).
- Panels: 10 x (3.5 + 0.5) = 40, then 2 to open and 3 to collect = 45. 20 peer seats for 20 non-presenters. 40 - 4 = 36 desk minutes for items 15 to 17 (keys 87.5%, 2024, 5 weeks). Short-path days total 45 each (82: 5+10+14+8+3+5; 84: 5+18+7+7+3+5; 88: 3+5+5+7+11+6+3+5). Day 94 totals 5 + 10 + 20 + 5 + 5 = 45.
- Fourteen rubric cells, each with look-fors and meets / not-yet samples. Ten goal-map exits on new cases, keys checked (the grid hold, nine arrivals over capacity, openings against hires).
- Safety on day 83 matches days.csv. Lateral packets: 15 for 30. The bilingual note goes home on unit 5's respond day, with the 18+ choice. Panel cards ask nothing private. Errors J to M come from APPROACH. Sources dated. No course DEFAULTS.md, and s06.md claims none. No web fetch was spent: the contributor reads confirmed the logistician figure.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s06.md field 5, "Feedback before scoring": day 84 source-log ratings collected and marked with one next move each, then revised on day 87. The annotated log entry is collected with the day 87 reflections. On the nine-session path, day 88's written comments include the day 84 ratings.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:career-pathways-grades-9-to-12:6": {"docs/courses/career-pathways-grades-9-to-12/s06.md": "a1a3df83cb6ec047"}} -->
