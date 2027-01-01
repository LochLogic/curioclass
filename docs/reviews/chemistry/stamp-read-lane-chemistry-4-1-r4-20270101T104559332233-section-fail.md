STATUS: FAIL
Line: section chemistry 4.1

## Reader: clock (its own verdict: fail)

I read the section plan, all eight non-day pieces, the unit plan, the applicable course rules and the relevant ledger rows. I walked the 50- and 45-minute schedules for one adult and 30 students, including the live and paper versions of day 42. Two timing faults stand on day 44. The guided checks exceed their block, and the independent strips leave substantial time without assigned work. Both faults originate in the section plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u04-1.md:123` | FIRM | timing | Day 44 Together budgets two seconds per board, below the brief's three-second minimum for one mark. Even treating the last pair count and circled coefficient as one response, three rounds cost 3 × (25 + 30 × 3) = 345 seconds. Add 30 for Teach rechecks, 90 for raised jar outlines, 15 for transitions, 15 for fingers, 45 for rebuilding and 30 for final rechecks. That is **570 seconds against 480**, on both schedules. Even without either recheck, 510 seconds are needed. The teacher cannot inspect boards and jar outlines simultaneously. | Change Teach to six minutes and Together to ten on both schedules. In Teach use 150 seconds for the carbon model and balancing explanation, 90 for displayed directions and 120 for the initial repair. In Together retain eight minutes of coefficient work and give the jar check its own two minutes. Within those ten minutes use 345 seconds for the three rounds, 30 for Teach rechecks, 120 for the jar transition and inspection, 15 for fingers, 45 for rebuilding, 30 for final rechecks and 15 for remaining transitions. Keep the eight-minute instrument allocation. Carry the change into `d044.md:36–54`. |
| `docs/courses/chemistry/u04-1.md:124`, `courses/chemistry/u04-1/frames.md:25–33` | FIRM | one-adult | Day 44 assigns five minutes apiece to showing two HF groups and tracing four H atoms. Each strip has just that one task. Even allowing a quick student 30 seconds to read, 30 to copy the equation, 60 to draw or trace and 30 to check leaves **300 − 150 = 150 seconds** without assigned work per strip. The defense and saved lines have their own later minutes. This affects students without a retry immediately and students returning from a retry two minutes later. Dropping Partners leaves the same ten minutes. | Keep both five-minute strips. Give each an additional changed case on the same paper with a check revealed after the attempt. On strip one, double the supplied reactant groups and draw the resulting intact HF groups. On strip two, double the supplied water groups and trace the hydrogen again. Reserve two minutes for the original, two for the changed case and one for checking and correcting. Add the corresponding practice rows, update the frames and carry the directions into `d044.md:60,118`. |
| `docs/courses/chemistry/u04-1.md:62,78–84`, `courses/chemistry/u04-1/opener.md:11,15` | SOFT | timing | Day 42's ten-minute advance allowance includes equipment and safety checks, tray preparation and a timed trial through disposal. The classroom version uses 3 × 180 seconds for the states and 300 for cleanup, already 840 seconds before advance checks. An adult-only trial could be quicker because it omits class viewing and pupil washing, but the plan never shows that shorter sequence. | Give the adult trial its own timed breakdown. If it uses the classroom intervals, reserve 14 minutes for the trial plus the actual inspection and preparation time. Update `prep_min` and `prep_why` in both files to the resulting total. |
| `docs/courses/chemistry/u04-1.md:70` | SOFT | timing | The Launch retry and recheck share 30 seconds. Ten rechecks at three seconds consume all 30. This fits only if students have already made their corrections during the preceding model. | Say that students redraw their arrows during the model, or move ten seconds from the final 60-second rehearsal to writing the retry before the 30-second inspection. |
| `docs/courses/chemistry/u04-1.md:124–125`, `courses/chemistry/u04-1/frames.md:35–41` | SOFT | timing | On the short day a student with a repeat miss has 240 − 120 − 30 = **90 seconds** to write a defense and copy both day 45 prompts. The prompts alone contain 24 words plus their labels and blanks. At 16 words per minute, copying consumes the whole interval. | Have students retain the two printed prompts with their frames, or copy them during the earlier directions interval. Reserve the final 90 seconds for the written defense and filing the retained prompts. |

Counts: 2 FIRM, 3 SOFT

Data fixes for the lead: Add two practice rows to `data/plans/chemistry/items.csv` for stretch 4, unit 4.1, day 44, code `HS-PS1-7`, judged `teacher`, skill `chem-conservation-mole`, with the following stems and keys.

| item_id | n | stem | answer and required evidence |
|---|---:|---|---|
| `s04-P44-13` | 13 | Start with two H₂ groups and two F₂ groups. Draw the intact HF groups they can form. | Four HF groups, each containing one H and one F. |
| `s04-P44-14` | 14 | Four H₂O groups separate into four H₂ groups and two O₂ groups. Trace every hydrogen atom from left to right. | Eight hydrogen atoms traced from four water groups into four hydrogen pairs. |

Use the corresponding correct constructions as meeting samples and a single H₄F₄ group or four hydrogen atoms as nonmeeting samples. The proposed time redistribution retains the existing eight-minute instrument use and the separate initial and repeated repairs. No change to `days.csv` or `handbacks.csv` is needed.

For the layer above: none

For the layers below: Apply the two FIRM fixes to `courses/chemistry/u04-1/d044.md:36–60,118`. Apply the preparation and Launch clarifications to `d042.md:8–9,26,46` and the retained-prompt clarification to `d044.md:60,90`. These are the same findings counted above.

Checked / not checked:

- Checked all six classroom parts on each day, both schedules, paper substitution, repair and retry branches, equipment quantities, preparation, collection, marking and the one-child versions.
- Checked day 42's washing allocation. Ten student stations × three one-minute rounds serve 30 students in 180 seconds, with a separate adult sink. The plan protects the preceding two cleanup minutes on the short path.
- Consulted the [secondary-school laboratory safety guidelines](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/publications/acs-secondary-safety-guidelines.pdf) for the protection and washing provisions. Actual stock sheets, room layout and trial times remain unverified.
- Ran the read-only course shape lookup. No once-a-week schedule is specified. Mechanical gates and the separate question and handoff reviews were outside this assignment.
- Action-duration estimates are reader estimates, untested in class. No prior review or memory-derived finding was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all eight non-day pieces, the unit plan, the relevant course rules and ledger rows, and the three days for evidence of what students encounter before answering. The three exit cases are distinct from the worked examples, and their keyed conclusions are correct. One independent practice task repeats an explanation the teacher has already supplied for that same case. The section needs a fix before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u04-1.md:101-103`, `courses/chemistry/u04-1/opener.md:13` | FIRM | content | The teacher explains buoyancy using the two bag outlines and keeps both explanations visible. Independent practice then asks why that same closed bag could read lower and what opening could change. `d043.md:39` expressly supplies both answers, including the opposing effects after opening. These are two required conclusions in `s04-P43-4`, not merely a definition available during a new case. This breaks `lessons.txt` rules 1, 29 and 46. | Teach the upward push using a different example, such as a sealed flexible air pouch shown at two volumes. Explain how displaced air affects the apparent reading there. Return to the reaction bag for students to apply that reasoning independently, including the effect of opening. Hold back the bag-specific explanation until their revisions are complete. Change the opener and day 43 Teach directions together. |
| `courses/chemistry/u04-1/bag-a.md:13-19`, `procedure.md:15` | SOFT | content | Bag A directs students to predict before revealing every row. The procedure explicitly leaves the initial prediction blank. There is no previous reading against which to predict a change for the separate ingredients. | Replace the Bag A direction with “Uncover the first reading. Predict each change before uncovering the next reading.” Use the same order in the day 42 home instructions. |

Counts: 1 FIRM, 1 SOFT.

Data fixes for the lead: none for the section findings. The independent revision can retain its existing requirements while the modeling changes.

For the layer above: none. Unit plan `s04.md:185` requires qualitative teaching of buoyancy and a revision using the records. It allows the initial model to use a different case.

For the layers below: Day 42 practice keys and the day 43 flask retry need changes detailed in the days report. The day 43 repeated explanation is counted here only.

Checked / not checked:

- Checked E42, E43 and E44 against `s04.md:159-161`, the section's reserved cases, the printed pieces, and their corresponding item and wrong-answer rows.
- Checked the written diagrams, tables, staged equation frames, headings, family note, returned response strips and the directions governing what remains visible. No separate generated figure is attached to these 26 item rows.
- Checked the reaction products and conservation against [C4S2, the reaction account](https://www.acs.org/middleschoolchemistry/lessonplans/chapter6/lesson2.html), apparent weighing effects against [C4S4, air buoyancy corrections](https://www.nist.gov/system/files/documents/2019/05/13/sop-2-applying-air-buoyancy-20190506.pdf), equation conventions against [C4S8, writing and balancing chemical equations](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations), and general protection against [C4S5, secondary school laboratory safety](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/publications/acs-secondary-safety-guidelines.pdf).
- The numerical records are identified as invented examples. I independently checked their arithmetic. The anticipated misconceptions are marked from memory in the unit's error register. No factual finding here depends on memory alone.
- Mechanical gates, timing, staffing and handoffs were outside this reader's assignment. I did not inspect rendered output, conduct a live trial or verify local stock sheets.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: pass)

I read the complete section plan, all eight accompanying pieces, the unit plan, the relevant course rules and ledger rows, and the incoming and outgoing handoffs. The section preserves the unit's conservation and balancing sequence, assessment reservation, paper alternatives and distinct repair assignments. Its promises are sufficiently specified for the next read. Several are lost in the day pages, as listed below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u04-1/bag-a.md:13-19`; `procedure.md:15-21` | SOFT | handoff | Bag A requests a prediction before uncovering each row. The procedure tells students to leave the first prediction blank and predict the two changes. These can coexist, but the paper route does not distinguish an initial mass estimate from a predicted change. | Change Bag A's instruction to “Uncover the separate reading first. Predict the change before uncovering each later reading.” Use the same wording in the home directions. |

Counts: 0 FIRM, 1 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: Restore the day 42 Warm-up recheck, supply the promised personal outlines, carry the labeled-counter repair into day 43, and complete the day 44 retry handoff on day 45. See the days report.

Checked / not checked:

- Checked the section's day blocks, goals, questions, assessment ownership, carried models, repairs, preparation, marking, shorter routes, paper records and home arrangements against the named layers.
- Checked the three exit stems against `items.csv` and the supplied records against their repeated numerical values.
- Both `dayshape.py` reports had no fault naming section 4.1 or its days. The chemistry frame check returned zero failures.
- The full `lesson.py check` stopped because the sandbox had no usable temporary directory. The scoped check with browser printing disabled returned zero failures across the three days and eight pieces.
- Printed pagination was not checked. Independent timing and question-quality judgments belong to the other readers. No outside factual claim or memory-based judgment was needed for this handoff read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:4.1": {"courses/chemistry/u04-1/bag-a.md": "d9b33b34c7d5d3eb", "courses/chemistry/u04-1/catch.md": "507345dab2f6766e", "courses/chemistry/u04-1/family.md": "3e36c36c53face84", "courses/chemistry/u04-1/frames.md": "b45aeb3601839921", "courses/chemistry/u04-1/opener.md": "cad56ac36cb278c5", "courses/chemistry/u04-1/procedure.md": "6e94ea28b08b8db7", "courses/chemistry/u04-1/readiness.md": "6f79af5955ddee0d", "courses/chemistry/u04-1/record.md": "a701f207594d4bd7", "docs/courses/chemistry/u04-1.md": "2140823c4072f1d7"}} -->
