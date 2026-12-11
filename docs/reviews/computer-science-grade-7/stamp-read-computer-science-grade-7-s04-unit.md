STATUS: FAIL
Line: unit computer-science-grade-7 4

I read s04.md in full, including its rendered facts, against the grade 7 frame, scope and sequence, day rows, progression and subject guidance. As found, the ten-day list matched the ledger, but the starter supplied no assessments, keys or runnable route through the sorter. Eight of nine FIRM findings are fixed. Field 5 now uses original wording. The shared renderer still inserts three complete standards into field 2, contrary to the computer science quoting rule.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:8, as found and after repair | FIRM | Standards wording | The rendered field 2 reproduces all three CSTA statements word for word. The starter also stored them in field 5 at original lines 58 to 60. STANDARD.md lines 42 to 49 require the statements to stay in the standards file. | Replaced the three stored copies with task-based descriptions. The lead must change the shared computer science rendering as described below. Open. |
| s04.md:58, as found | FIRM | End-of-unit assessment | The three rows contain placeholders. There is no evidence to score against the three day 42 goals. | Write two fresh method choices, a data repair and a timed-signal judgment, each with a key, look-fors and contrasting samples. Reserve 12 minutes per code. |
| s04.md:31, as found | FIRM | Readiness | Day 33 names four prerequisites but supplies one blank row. Day 34 cannot group students for the worked example. | Supply four keyed slips and a ten-minute bridge. Give the retrieval prompts, including the grouping skill in day 38's retrieves cell. |
| s04.md:11, as found | FIRM | Teaching sequence | A teacher has no worked model to trace, change or withdraw before assigning the independent data repair and impact claim. | Place the four practices, models, boundaries, independent work and later handoffs on their scheduled days. |
| s04.md:64, as found | FIRM | Daily evidence | No teaching day has a planned exit. The one-section plan supplies no way to check the eight goals before day 42. | Map the eight goals to distinct practice and exit tasks. Give each exit evidence, look-fors, meeting and missing answers, and the error letter. |
| s04.md:70, as found | FIRM | Response | Error A and the day 43 response are both blank. A teacher cannot use check results to group students or collect fresh evidence. | Define the errors, pair them with repairs and fresh cases, and separate marking time from the 45-minute respond day. |
| s04.md:83, as found | FIRM | Device and paper work | The day list says to use paper while the trainer is pending, but supplies no way to generate a prediction or retest changed cards. | Define the initial set, held-out cards, paper decision rule, score and retest. Give device-room arrangements and the partial-credit condition for MS-ALG-ML-07. |
| s04.md:91, as found | FIRM | Case evidence | The daily and assessment cases lack usable evidence for two perspectives. The day 39 note names two studies but supplies no evidence for the other cases. | Add dated teacher sources and the evidence supporting each perspective, separate study results from invented traces, and specify the sensitivity read. |
| s04.md:87, as found | FIRM | Leave-out | The blank family note omits all three codes the scope requires the family to receive if the school leaves out unit 4. | Name all three codes in the note and place the replacement retrieval, check item and grade 8 readiness in field 3. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: In the shared computer science unit facts, change field 2 to render the standard IDs with the plan's task-based wording, or render just the IDs beside that wording. The current path is scripts/unit_skeleton.py lines 1784 and 1812 via std_line at line 736. Keep the verbatim text in data/standards/csta-2026-statements.txt. Regenerate the read view and confirm that none of the three full statements appears. No changes to the frame, scope, day rows or progression are needed.

For the layers below: none.

Checked:

- Section 4.1 spans days 34 to 43. All 60 displayed day-list cells match days.csv word for word. Checked the separate skills, assessment and retrieval cells, four incoming skills, three onward skills, unit 4's place in both course checks, and the leave-out path.
- Replayed the paper sorter's eight held-out tests. The starting set scored 5/8, the added counter can gave 6/8, and adding the mat bottle gave 7/8. The separate four-card exit scored 3/4. The assessment label reader scored 12/20. Checked who holds the worked model and when each student works alone.
- Checked assessment ownership, prompts, examples, error letters and supports. Day 42 uses 3 + 36 + 5 + 1 = 45 minutes. Day 43 uses 5 + 15 + 12 + 3 + 10 = 45. Marking is a separate estimated 60 teacher minutes for 30 students.
- Checked the five unplugged teaching days, the default paper path, privacy and cord controls, and the dated case evidence. Read the speech and face findings at the level of the tested systems. The paper path retains the device limitation. The sensitivity read and classroom trial are still pending.
- Compared the three named CSTA statements with both views of the plan. The original field 5 and the current rendered field 2 each had three exact matches. The repaired stored plan has zero.
- Initial unitplan.py output for s04.md reported placeholders at rendered lines 32, 33, 34, 35 and 38, then line 39 and 26 more, plus a missing goal map. Final output was `PASS docs/courses/computer-science-grade-7/s04.md`. No section-file lines were reported.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 supplies and times all three end-of-unit sets.
2. Field 4 supplies all four readiness slips, the bridge and retrievals.
3. Fields 2 and 3 establish the worked-to-independent sequence and handoffs.
4. Field 5 and U3 to U11 give the daily evidence and its place in section 4.1.
5. Fields 6 and 7 give error-based repairs, fresh evidence and the marking and response budgets.
6. Field 8 gives a reproducible sorter, the four room arrangements and the device evidence limit.
7. Field 10 gives case evidence, dated source lines and sensitivity controls.
8. Fields 3 and 9 give the leave-out arrangements and family notice.

The ninth finding is partly repaired in the stored plan and still present in the rendered plan.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:computer-science-grade-7:4": {"docs/courses/computer-science-grade-7/s04.md": "494f5d30fc187e75"}} -->
