STATUS: FAIL
Line: section chemistry 4.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all eight supporting pieces, the unit plan and the applicable course rules and data. I tested the schedule for one adult and 30 students, including the live demonstration, the Bag A alternative and the shorter periods. The section needs revisions to its cleanup arrangements and exit ticket distribution before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u04-1.md:72,82` | FIRM | one-adult | The live washing schedule leaves two groups without work for two minutes each. Ten sinks with three students each require three consecutive 60-second rounds. The last ten students have 120 seconds before their turn, and the first ten have 120 seconds after theirs. Neither the plan nor `d042.md:54` gives them a task. Both paths retain this block. | Assign the waiting students a seated verbal rehearsal using the posted readings. Before washing, identify the two changes and rehearse which boundary each reading includes. After washing, compare two possible gas paths and identify a reading that needs qualification. Keep clean materials separate and retain all five cleanup minutes. |
| `docs/courses/chemistry/u04-1.md:72,82` | FIRM | timing | The paper alternative retains a five-minute cleanup block with only “file the three conditions.” The three values have already been recorded during Together. Even allowing 60 seconds to check the headings and another 60 to file the record leaves 180 seconds without work. This affects both the 50- and 45-minute versions. | Give the paper route three minutes to annotate the three Bag A sketches, distinguish the resolvable change from the tie and file the record. Move the other two minutes into the paper exit block for collection and filing, as line 52 requires. |
| `docs/courses/chemistry/u04-1.md:52,75,103,124` | FIRM | timing | The common instruction withholds the folded ticket until individual work ends. Day 42 assigns all 480 exit seconds to answering. Days 43 and 44 assign 480 seconds to answering and 120 to collection. Even a 30-second distribution through six tables makes those blocks 510/480 and 630/600 seconds before separately covering displays or closing work. The shorter versions have the same problem. The day 42 paper route also lacks the two collection minutes specified at line 52. | Prepare folded tickets in advance and place them under opaque covers at clean desks before class. Keep them inaccessible until the release signal. Explicitly time closing and covering in the preceding transition, with the teacher covering displays while students file their work. Preserve eight answering minutes. Retain departure pickup on live day 42 and give paper day 42 the two collection minutes recovered above. Update all three day pages together. |
| `docs/courses/chemistry/u04-1.md:61-62,78-82` | SOFT | timing | The ten-minute advance preparation estimate is tight. Reproducing the three three-minute states consumes 540 of 600 seconds, leaving 60 for stock sheets, eyewash, equipment inspection and disposal. The adult trial may be quicker without student viewing, so an overrun is not established. | Specify the shorter adult-only trial sequence and its measured duration. If the checks and trial exceed ten minutes, increase `prep_min` and the advance preparation allowance on day 41 together. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead: In `data/plans/chemistry/materials.csv`, extend the `opaque covers` row at line 39 to include days 42, 43 and 44. Add the individual opaque covers to the `model folder` note at line 156. Include the station grids, ten student washing stations and separate adult sink in the `protection and cleanup` note at line 155 for day 42. No change to the course-day totals.

For the layer above: none. The unit's fifty-minute periods and five-minute cleanup requirement can be preserved.

For the layers below: Apply the cleanup and exit arrangements above to the affected day pages. The days report identifies additional problems with the timed scans and preparation of student materials.

Checked / not checked:

- Checked the section plan, opener, family note, procedure strip, Bag A, Catch record, coefficient frames, readiness insert and record sheet.
- Checked the corresponding unit plan, course rules, applicable CSV rows, carried papers and physical supplies.
- Checked the read-only `dayshape.py shape --course chemistry` output. Mechanical reports and lesson gates belong to the other readers under the narrowed assignment.
- Checked protection and washing expectations against the [American Chemical Society secondary laboratory conduct guidance](https://institute.acs.org/acs-center/lab-safety/education-training/high-school-labs/student-lab-code-of-conduct.html). Actual stock safety sheets, room layout, equipment availability and the local trial remain unverified.
- Timing estimates beyond the brief's prescribed rates are reader estimates, untested in class. No outside timing claim rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all eight supporting pieces, the unit plan and the relevant course and data rows. I solved the questions against the materials available to students. Two practice questions disclose answers before students produce them. The three exit tickets use distinct cases, and their chemistry and numerical answers are correct.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u04-1/catch.md:13–15`, `docs/courses/chemistry/u04-1.md:100`, `items.csv:400` | FIRM | key | `s04-P43-3` asks students to label the liquid change and combined change. The record already states the liquid change verbatim. Its key also requires a separate trap change the question never requests. A student labeling the two requested boundaries correctly with −0.4 g and 0.0 g has answered the question fully. This breaks lessons 1, 41 and 57. | Give initial and final readings instead. For example, liquid 24.8 g then 24.4 g, trap 18.2 g then 18.6 g. Ask students to calculate and label the liquid, trap and combined changes using the two boundaries. Retain −0.4 g, +0.4 g and 0.0 g in the key. Update the plan and corresponding classroom and home directions. |
| `docs/courses/chemistry/u04-1.md:120–121`, `courses/chemistry/u04-1/frames.md:15–19` | FIRM | key | Teach constructs two ammonia groups from three hydrogen pairs and reads the completed equation aloud. Together immediately asks for that same missing three in `s04-P44-2`. Covering the equation afterward cannot undo the disclosure. The hydrogen counts and multiplier are also already available from the demonstration. This breaks lessons 1 and 29. | Teach the coefficient principle with a different whole-group example. Reserve the ammonia counter arrangement and complete equation until students have submitted the successive ammonia counts and missing coefficient. Then build and read the correct equation as feedback. In the frames distinguish the coefficient students supply from the coefficient multiplying NH₃. |

Counts: 2 FIRM, 0 SOFT.

Data fixes for the lead:

- `data/plans/chemistry/items.csv:400`, `s04-P43-3`. Replace `stem` with “Calculate the change in mass of the liquid, the trap and both together. Label your two boundaries and show where each change belongs.” Make `steps` require the corresponding three signed changes and correct boundaries.
- `data/plans/chemistry/ledger.csv:648`. Record the four replacement invented readings and retain the two changes as derived results.
- `data/plans/chemistry/items.csv:403`, `s04-P44-2`. Clarify the requested marks in `stem` and `steps`. Require three H in one NH₃, six H in two NH₃, three H₂ pairs and identification of the coefficient multiplying NH₃.
- Retain the existing item IDs and exit keys.

For the layer above: none. The unit plan requires ammonia formation with counters before symbols and nested boundary comparisons. Both can be preserved while withholding the answers until the questions have been attempted.

For the layers below: Apply the Catch record correction to `d043.md:49,75–76` and the ammonia sequencing correction to `d044.md:38–46,71–73`. These are the same two findings counted above. Additional day-specific findings follow.

Checked / not checked:

- Checked all three exit questions against `s04.md:159–161`, the section's reserved practice cases and the assessment transfer case at `s04.md:56–60`. None discloses the reserved magnesium task.
- Checked the student pieces, including their headings, printed formulas, provided readings and response spaces. The section contains no separate SVG or generated item figures. I inspected the textual molecular frames and the earlier returned response-strip drawing.
- Verified `sources.csv:80` against the [American Chemical Society reaction account](https://www.acs.org/middleschoolchemistry/lessonplans/chapter6/lesson2.html), including the products, solvent and inventory of one Na, five H, three C and five O per side.
- Verified `sources.csv:82,83,86` against [NIST air buoyancy guidance](https://www.nist.gov/system/files/documents/2019/05/13/sop-2-applying-air-buoyancy-20190506.pdf), [secondary school laboratory safety guidance](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/publications/acs-secondary-safety-guidelines.pdf) and [Writing and Balancing Chemical Equations](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations). The qualitative buoyancy explanation and intact-formula rule are supported.
- Bag A and Catch are invented records. Their arithmetic was checked directly. The anticipated student errors are marked from memory in the plans. No finding depends on an unverified recollection.
- Mechanical checks, timing and hand-off review were excluded by the assigned division of work. No live trial, local stock-sheet inspection or rendered print check was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all eight pieces, the unit plan, the relevant course rules and ledger rows, and the receiving and sending pages through day 45. I also traced the retained records into section 4.3. The section needs correction before final read. Its primary ticket returns are accounted for, but the investigation order fails both mechanical reports, the repair threshold contradicts the unit rule, and the plan leaves repeated misses without a second assigned opportunity.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u04-1.md:71-75` | FIRM | mechanical | Both day-shape reports flag day 42. Clean-up and Share precede On your own, contrary to the investigation order in `ENGINES.md:98` and the course shape. `d042.md:46-66` repeats the fault. The unit also requires cleanup immediately after observation at `s04.md:184`, so moving washing past the exit would break another promise. | Make Together a 14-minute block with nine minutes of observation followed immediately by five minutes of teacher-directed cleanup. Put the ten-minute On your own next, then five-minute Share and eight-minute Exit ticket. Preserve the required counter repair in Launch on both calendars. Update the plan and day together and rerun both shape reports. |
| `docs/courses/chemistry/u04-1.md:35` | FIRM | handoff | The plan directs whole-class repair above ten misses. `UNIT-PLAN.md:114`, `s04.md:172` and `opener.md:17` require more than a third. In a class of 24, nine misses require whole-class repair under the unit rule but would receive group repair under this plan. | Replace “above ten misses” with “when more than a third of the class are nearly or not yet, counted together.” Retain the smaller-group branch. |
| `docs/courses/chemistry/u04-1.md:35-42,99-102,120-123` | FIRM | handoff | The first repairs are scheduled, but no named second opportunity follows a failed repair. `lessons.txt:40` requires a second try with its own minutes. The day 43 and 44 silent visits and day 45 visit check existing work without assigning a fresh attempt. This affects E42 A/D, E43 C/D and E44 B/C. The generic widespread retry does not cover an individual who misses again. | Reserve the first two minutes of the receiving day's independent work for one assigned fresh retry when needed. On day 43 use a changed boundary or gas contribution, on day 44 a changed element label or omitted gas group, and on day 45 an intact-copy or element-tracing case. Give distinct prompts for the two letters, check the new mark, and identify the practice that the returning student replaces. Carry this through the relevant plan blocks, Tomorrow lines, receiving pages and handback notes. |
| `docs/courses/chemistry/u04-1.md:46` | FIRM | lost | `s04.md:28` explicitly requires the written grade 7 day 20 atom account. The section calls for review, `opener.md:13` names the earlier account and `d042.md:44` asks for recall. No student piece supplies the promised written account. The earlier account is identifiable at `courses/science-grade-7/u01-4/d020.md:53`. | Supply a short written reminder on the Bag procedure strip or the day 42 student page, stating that the same atoms regroup, gas remains part of the account, and escaped atoms must still be located beyond the chosen boundary. Refer to that reminder in Launch and close it before the exit. |
| `docs/courses/chemistry/u04-1.md:35` | SOFT | handoff | “Opening and mole launch” is ambiguous because day 45's formally named Launch contains the two notation repairs. The actual E44 return is in Warm-up and Together, as `handbacks.csv:103` and `d045.md:35-49` specify. | Name five minutes in Warm-up and five in Together, with both ten-minute notation passes protected in Launch. |
| `docs/courses/chemistry/u04-1.md:46` | SOFT | handoff | The plan names the earlier graph, structure-function model and Earth drawings. The opener does not tell the teacher where to keep them. The structure-function idea does return on day 43, and the drawings are not needed for an immediate scored task. | Add one opener sentence directing students to retain the graph and structure-function sheets in their model folders and file the Earth drawings separately for later returns. |

Counts: 4 FIRM, 2 SOFT.

Data fixes for the lead: In `data/plans/chemistry/handbacks.csv:101-103`, retain the existing first repair days and minutes. Add the named two-minute second opportunity to each note and record its receiving part as a separate handback entry if the retry is routed separately. Add the corresponding fresh retry prompts and keys in `items.csv` and their letter-specific errors in `wrongs.csv`.

For the layer above: none. The required immediate cleanup can remain intact within the guided investigation block. The unit's readiness schedule and repair threshold are clear.

For the layers below: Correct the day 42 order and supply the written grade 7 account. Carry the second opportunities into days 43, 44 and 45. Additional day-level faults are listed in the days report.

Checked / not checked:

- Read `lessons.txt` first, then the named plans, pieces, course rules, applicable ledger rows and adjacent handoffs. Traced all three ticket returns, the two readiness responses and the retained records.
- Both requested `dayshape.py report` commands identified the day 42 order fault. The course shape command ran successfully.
- `lesson.py check` initially stopped because the sandbox had no writable temporary directory. With browser printing disabled, its filtered output reported zero failures on all eight pieces and all three days. `frame.py check chemistry` reported zero failures.
- Checked exit wording and identifiers against the supplied rows. Independent question solving and detailed timing arithmetic belonged to the other readers. Printed layouts were not checked.
- This was a repository-based handoff read. No external factual claim was needed for these findings. The unit's anticipated errors are identified in its own records as originating from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:4.1": {"courses/chemistry/u04-1/bag-a.md": "d9b33b34c7d5d3eb", "courses/chemistry/u04-1/catch.md": "03e111d6896290da", "courses/chemistry/u04-1/family.md": "3e36c36c53face84", "courses/chemistry/u04-1/frames.md": "7cb60b23fee177f3", "courses/chemistry/u04-1/opener.md": "cad56ac36cb278c5", "courses/chemistry/u04-1/procedure.md": "cbf6b88b222d26ea", "courses/chemistry/u04-1/readiness.md": "6f79af5955ddee0d", "courses/chemistry/u04-1/record.md": "a701f207594d4bd7", "docs/courses/chemistry/u04-1.md": "dd389a29640f96e0"}} -->
