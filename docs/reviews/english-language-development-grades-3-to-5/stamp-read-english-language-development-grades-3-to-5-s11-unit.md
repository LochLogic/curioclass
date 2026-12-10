STATUS: PASS
Line: unit english-language-development-grades-3-to-5 11

Read unit 11 in its merged facts view against the grade 4 frame, scope and sequence, days 196 to 213, the two progression rows and immediate handoffs, and the three planning-only standards entries. The plan moves from grouping information in familiar writing to defining a term and writing a grouped section from a new animal-defense text. It samples both modes and checks the owned classroom-language goal with each student.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s11.md:58 | FIRM, fixed | Assessment key | The draft writing card said the tabs rubbed, while the reading and scoring sample said they struck a ridge. A student could follow the card and give a conflicting account. | Make the physical action consistent and supply fact notes for an independent definition and section. |
| s11.md:46 | FIRM, fixed | Kept evidence | The first practice example treated the link between jointed bands and bending as an inference, although the host diagram gives that link. | Ask the student to sort an explicit feature, an inference about what a partial drawing would leave out, and an open question about sideways bending. |

Counts: 0 FIRM remaining, 0 SOFT.

For the layer above:

- The starter and `days.csv` assign all 18 days to section 11.1. For the section-size review, consider 196 to 201 (*Read and map definitions*), 202 to 207 (*Report plans and write for readers*), and 208 to 213 (*Revise, assess and respond*). These are proposed breaks. The current section owns all assessment items.
- The unit plan header gives grade-year days 36 to 53 as the frame does. The generated Day list retains the band positions 196 to 213 in the `school_day` column exactly as the ledger stores them. If that column is intended as grade-year school day for multi-year band courses, reconcile its label or values at the course layer.

For the layers below:

- Print the interview prompt and picture separately from the writing card. Keep the new passage, word-card art without solution labels, and teacher samples separate. Preserve the day 209 feedback and the 211 to 213 time blocks when writing the lessons.

## Late leans

- `g4-la-inform` to `ela:e4-text-structure` (ELA unit 2, week 9) stands as written. ELD days 196 to 198 retrieve the earlier informative-writing model, and day 199 opens the host book and teaches the definition form directly. An earlier host structure lesson is unnecessary for the opener.
- `g4-si-inform` to `ela:e4-presenting` stands as written for unit 11. The pack dates ELA's first teaching to week 7, ahead of unit 11's week 8 start. The unit teaches and rehearses its own ordered-plan routine on day 198, so it does not depend on ELA presenting.

Checked:

- Compared all 18 Day list rows with the runner's generated starter. The rows match, the file is UTF-8 with LF, and there are no writer placeholders.
- Traced both grade 3 retrievals on 197, the unit 10 routine, the individual work before assessment, and the use of the same task at three entry points. The unit 10 handoff uses its carried list and day 195 ledger row because there was no day 195 lesson file to consult.
- Solved the new reading and checked the interview and poster tasks against the items, samples and error letters. Each assessment session and the response add to 30 minutes. Interview capacity is 15 students on each assessment day.
- Checked the actual host essay and selected book passages, the background references, the paper path, the no-disclosure language, and the English and Spanish family note. The anticipated errors in field 6 are from memory. No retained claim is marked browser check.
- `python -X utf8 scripts/check_safety.py` reported all tools clean. The runner handles the course gate.

Not checked: section plans, days, items, or the final print layouts.

The read found 2 FIRM. Fixed in the unit plan and re-checked: (1) matched the assessment notes and answer key, and (2) replaced the misleading inference example.

unitplan.py check: 0 failures on s11.md. Result after fixes: PASS. The course command exits 1 because the separate unit 12 starter is unfinished.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:11": {"docs/courses/english-language-development-grades-3-to-5/s11.md": "20d47428407fe3f7"}} -->
