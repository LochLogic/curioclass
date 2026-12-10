STATUS: PASS
Line: unit career-exploration-grades-6-to-8 2

Read Unit 2 with its rendered facts against the course frame, scope and sequence, day rows, grade 8 progression and career education approach. The plan covers the three surveys and field tasks, and it gathers and revises evidence before the assessment. No FIRM findings remain.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:95 | FIRM | Assessment key | Q1's sample for error F combined a claim about causation with an unsupported generalization. Error F describes the generalization. | Use a wrong answer that extends the pattern to every school without claiming causation. |

Counts: 1 FIRM, 0 SOFT.

For the layer above: Day 19 in `days.csv` (line 20) is Application and explicitly first-teaches the chart and claim steps to some learners. The glossary puts first teaching with drafting under Understanding. Reconcile the day kind with that rule in the scope layer. The unit plan follows the scheduled field task and budgets time for the bridge. The scope and sequence, lines 68 to 72, also explicitly schedules a subject-specific readiness check on day 16 although the grade 7 leans all return through retrieval. Clarify in the shared readiness wording that the career education check is a separate subject requirement. The unit keeps both inside the scheduled minutes.

For the layers below: none identified.

Checked:

- Compared all 14 day-list rows with days.csv and verified UTF-8 with LF endings. Traced the seven days with retrieval entries.
- Checked all 11 assessment codes. Recalculated the cost, wage, sales and timing keys. The plan, assessment and respond sessions each fit 45 minutes. The teacher can observe eight teams in 16 minutes of the day 23 paper run.
- Checked national pay and projections on federal pages and matched job tasks to the named profiles. The federal accommodation primer and the publisher's career ready practices page supplied the checks when the previously cited disability FAQ and state practices PDF were unavailable. Expected errors without a source are marked “From memory.”
- Used a registered spreadsheet for the read-only pay table. The printed table supplies the same evidence. Verified `check_safety.py` passed.

Not checked: section plans, days, items. The reporter used Unit 1's plan and its day 16 ledger entry for the handoff. No day 16 lesson file was available. The runner owns the course gate.

The read found 1 FIRM. Fixed in the unit plan and re-checked:

1. Q1's sample now shows only the unsupported generalization described by F. The example for A isolates a national figure read as local.

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS. The course command still flags the untouched Unit 3 starter.

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:2":{"docs/courses/career-exploration-grades-6-to-8/s02.md":"888045e7c9c67ebf"}} -->
