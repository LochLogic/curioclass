STATUS: FAIL
Line: unit career-pathways-grades-9-to-12 4

I read s04.md in full, both on disk and with its generated facts, against the course frame, scope, day ledger, progression and career education requirements. As found, the 13 day rows matched the ledger word for word, but the starter still had 40 writer-placeholder lines and could neither guide the teacher through the checks nor support a score. Eight faults were repairable in the unit. Two contradictions in the generated facts remain after the repairs, so the unit needs another contributor read before its final read. File locations below refer to the starter unless marked “rendered after fixes.”

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:15 (rendered after fixes) | FIRM | Standard ownership | The facts label 21 carried K/A indicators as begun here and owned later. For example, cte.csv:58 owns CD3.K2 and CD3.A2 in grade 8. Its grade 10 row at cte.csv:200 explicitly carries both. | In the shared facts output, use the progression ownership for each indicator. Label these 21 “owned in grade 8, used again here at higher demand.” |
| s04.md:102 (rendered after fixes) | FIRM | Readiness placement | The generated table labels all 15 grade 8 rows “readiness check, day 54.” Scope line 80 assigns only two of those rows to that check and names teaching days for the other 13. | Display “sampled day 54” for the routes and programs rows only. Display “taught again day N” for each of the other 13 using scope line 80 and the day 54 ledger note. |
| s04.md:52 | FIRM | Assessment and feedback | All 18 scoring rows were blank. The teacher had no evidence rules, sample responses or unseen data items for day 66. | Specify one revised plan with 18 evidence cells, look-fors and two samples each, attach both practice records as needed, reuse the private day 60 record, and supply the unseen items, keys, accommodations and marking schedule. |
| s04.md:32 | FIRM | Entry check | The day 54 note named the check, but there was no usable item, key, reteach or retrieval prompt. | Write four keyed items, the ten-minute day 56 repair and retrieval prompts for the day and optional-course rows. |
| s04.md:73 | FIRM | Daily evidence | Days 55 to 65 had no exit tasks against which a teacher could judge the day's goal or decide what to revisit. | Write 11 goal-map rows with distinct practice and exit tasks, fresh cases, look-fors and contrasting answers. |
| s04.md:11 | FIRM | Teaching sequence | A hook, modeling, withdrawal, unit 3 handoff and plan and portfolio revision were all instructions to a future writer. | Supply the invented worker's fallback, staged use of the cards and matrix, route comparison, independent plan, portfolio choice and later checks. |
| s04.md:79 | FIRM | Response | No error letters or response moves existed for the required day 67 groups. | Link each observed error to a repair and allocate 35 minutes for response followed by ten for unit 5 readiness. |
| s04.md:92 | FIRM | Individual evidence and access | The day list called for paired device turns. The unit gave no way to verify each partner's digital operation or run the private progress check alongside turns on the short path. | Give each partner an observed entry and chart operation, score paper reasoning separately, and interleave private checks with short observations in session 3. |
| s04.md:96 | FIRM | Family choice | The note due on day 54 was absent in both languages, including the private alternative and the choice for students 18 or older. | Supply English and Spanish notes with the optional work question, invented or public-profile path, take-home choice and advance same-cluster swap. |
| s04.md:100 | FIRM | Data and sources | The planned job study and comparisons lacked a sourced example or a way to distinguish real regional figures from practice numbers. | Supply a dated federal job profile, label the invented cases and mark the regional and program sources to check before printing. |

Counts: 10 FIRM, 0 SOFT.

For the layer above: The curriculum rows agree. The shared plan-facts output needs the two corrections in the first two rows of the table. Keep the progression ownership, the four-item day 54 check and the teaching dates in scope-and-sequence.md:80.
For the layers below: none.

Checked:

- Read the specified subject and unit fields. No course DEFAULTS.md was present. Compared all six displayed columns of every day-list row against days.csv, and checked section, skills, assessment and retrieval columns. Read all 15 placed progression rows and their 15 grade 8 predecessors.
- Checked both paths, the unit 3 and unit 5 seams, the optional library and SEL bridges, the return on day 95 and the four-item limit on day 54.
- Traced the rubric back to teaching, written feedback and revision, including the day 64 reflections. Solved the unseen comparison: Oak takes 9 months and costs $1,440, Elm takes 10 months and costs $1,300. The other keyed item yields 25%.
- Checked 30 students across 15 pairs, five device turns per day for three days. Day 66 totals 5 + 15 + 15 + 5 + 5 = 45 minutes. Day 67 reserves 35 + 10 = 45. The plan budgets separate after-class marking time.
- Verified the US pay, typical entry and projection against the Bureau of Labor Statistics profile. Regional figures and program catalogs vary by selection and are marked as sources to check. Checked private records, neutral route choices, the paper path and the family note.
- Initial unitplan.py output for s04.md reported writer placeholders at rendered lines 67, 68, 69, 70 and 73, with 35 more summarized at 74, missing Spanish at 197, and a missing goal map. Final output: PASS docs/courses/career-pathways-grades-9-to-12/s04.md. No u04 section file appeared in either result.

Not checked: section plans, days, items.

The read found 10 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2 and 3 now carry the hook, model withdrawal, handoffs and portfolio choice.
2. Field 4 supplies the four readiness items, reteach and retrieval prompts.
3. Field 5 supplies all scoring criteria, samples, transfer items, feedback and revision sequence, and assessment minutes.
4. Field 5 now maps and keys a fresh exit for each teaching day.
5. Fields 6 and 7 connect the error letters, repair groups and response minutes.
6. Field 8 specifies individual device evidence, the paper path and private-check timing.
7. Field 9 includes the bilingual family note.
8. Field 10 identifies the job-profile source, practice data, sensitivity questions and sources still to check.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:career-pathways-grades-9-to-12:4": {"docs/courses/career-pathways-grades-9-to-12/s04.md": "176afb46b7946e87"}} -->
