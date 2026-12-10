STATUS: FAIL
Line: unit library-and-research-skills-grades-6-to-8 2

I read the stored and rendered Unit 2 plan against the frame, scope and sequence, day ledger, library progression and five named standards. The file was a starter: its day list was accurate, but a teacher could not run the inquiry or its day 11 assessment from the empty fields. Six findings are fixed. The rendered standards still place a grade 5 competency after grade 6, so the unit is not ready for final read. Locations below refer to the file as found unless marked rendered.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:16 (rendered as found, now rendered line 14) | FIRM | Standards ownership | The renderer calls ~AASL.IV.B.3 “begun here” and owned later. Library progression row g5-first-lateral-check owns it in grade 5. The frame's Unit 2 row calls it review. | In the library facts generator, look up the unprefixed code's owning progression row before labeling a carried standard. Render IV.B.3 as review of grade 5 and II.B.2 as begun here for grade 7. The stored plan now names both owners correctly. The generated line remains wrong. |
| s02.md:40 | FIRM | Assessment | The plan stopped at the absence of a sitting within days 6 to 10. It supplied no items for the day 11 course check that serves as this unit's assessment. | Supply the three lateral judgments, a viewpoint line and a judgment using article references and history on unseen cases. Include scoring examples, the two unit 1 samples and the 35-minute allocation. |
| s02.md:64 | FIRM | Safe sources and family directions | Fields 8 to 10 supplied neither the closed print set nor instructions for the adult facing an upsetting result or disclosure. The weather question lacked a source record and family directions in either language. | Specify the print materials, device limits, stop and disclosure response, weather evidence and voices, and bilingual home and leave-out directions. Identify the health sources pending browser check. |
| s02.md:10 | FIRM | Inquiry and evidence | Fields 2 and 5 left the question, teaching moves and daily evidence as prompts to the writer. There was no sequence for teaching the three judgments and withdrawing support before independent use. | Connect the grade 6 forecasting host and the stand-alone inquiry to the day 6 model, day 7 lateral practice, day 8 edit history, day 9 judged list and day 10 share and reflection. Supply fresh exits and the day 9 strip exception. |
| s02.md:35 | FIRM | Retrieval and handoffs | Both retrieval rows stopped before the student prompt or response to a miss. A teacher had no tasks to elicit the three grade 5 skills. | Place separate lateral and agreement prompts after the day 7 repair, a source-choice prompt on day 8, and each earlier unit's reteach in the allotted time. Name the incoming and returning skills in field 3. |
| s02.md:52 | FIRM | Marking and response | The only error entry was a placeholder. There was no record or repair move to run day 12's required groups. | Give each missed step a letter and repair. Mark after class, use the class sheet and unit 1 sitting to group, and budget revision and a fresh try on day 12. |
| s02.md:5 | FIRM | Course identity and cadence | The header called the unit “Unit 2” and said the course meets about once a week. The scope names it “Leave the page” and places 18 meetings across 32 weeks. | Restore the frame title and one meeting about every two weeks. Retain section 2.1, days 6 to 10 and the three understanding and two application days. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: No curriculum row needs changing. The lead needs to correct the library carried-code label in scripts/unit_skeleton.py:1769 before a passing read. Test both a prior owner (IV.B.3, grade 5) and a later owner (II.B.2, grade 7), then render this same plan again.

For the layers below: none.

Late leans

- g6-lateral-reading to ela:e6-short-research: (d) stands as written. Library models the check in week 11 on its own sources. ELA starts in week 13, so students can use the move on the week 16 host list. Either course can supply the first example.

Checked:

- Compared every printed cell of all five day rows to days.csv, including full goals, codes and notes. Checked section, skills, kinds, school days and empty assessment cells against the ledger. Grade 5 retrieval is on days 7 and 8. Day 11 is the assessment, day 12 the response and day 17 the later sample.
- Followed the three owned skills and their incoming and outgoing library rows. Checked the five code phrases, host and stand-alone paths, card and strip withdrawal, who is represented, privacy, stop rule and disclosure steps. The subject lens is present. No course DEFAULTS.md was present.
- Solved the day 11 cases from the slips. Six of eight waits exceed ten minutes. The bridge closure limits the headline and what can be inferred about ordinary mornings. The flyer and group-written entry each require their own evidence. Read the keys, examples and daily evidence against the taught moves.
- Checked the 30-student timetable. Day 7 with the longer reteach uses 5 + 10 + 8 + 11 + 5 = 39 working minutes. Day 11 uses 11 + 5 + 7 + 7 + 5 = 35 minutes, with 4 minutes for directions and rereading and 6 for materials. Individual marking is budgeted after class at 30 × 3 = 90 minutes.
- Source status: invented records are identified; the online-reasoning lessons and licenses were not examined. For the health key, two indexed primary-study abstracts distinguish measured weather from reported cold and damp. Both records stopped at a browser check; verify before producing the slips. [Measured weather and worsening knee pain](https://pubmed.ncbi.nlm.nih.gov/27492467/) and [reported conditions and flares](https://pubmed.ncbi.nlm.nih.gov/33933585/).
- Initial unitplan.py check for s02.md: rendered lines 28, 29, 30, 31 and 34 reported writer placeholders, line 35 reported 16 more, and line 112 reported the missing Spanish family note. The file summary was FAIL (7), followed by FAIL exit-kind for the missing goal map. The final check printed PASS for s02.md and no Unit 2 section-file diagnostics.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now gives the day 11 sitting and both earlier-unit samples, with times, look-fors and contrasting sample answers.
2. Fields 8 to 10 now give the printable source set, adult and family directions, sensitivity scope and sources to check.
3. Fields 2 and 5 now connect the inquiry, card withdrawal and daily evidence to all five teaching days.
4. Fields 3 and 4 now distinguish the grade 5 handoffs, retrievals, reteaches and the earlier unit's correction.
5. Fields 6 and 7 now connect each missed step to a repair, marking time and day 12 response.
6. Field 1 now uses the frame's title and meeting cadence.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL. One generated ownership statement still contradicts the progression.

<!-- read-hashes {"unit:library-and-research-skills-grades-6-to-8:2": {"docs/courses/library-and-research-skills-grades-6-to-8/s02.md": "debbde47a1eadf6d"}} -->
