STATUS: PASS
Line: unit health-grades-k-to-2 10

As found, “Keep telling” was a starter with a correct two-row day list, an ambiguous school-day span and no runnable instruction or assessment. I read the plan in full with its rendered facts, its grade 1 frame and scope placements, the two ledger rows, the body-safety progression and its kindergarten and grade 2 neighbors, and the applicable health and unit-plan guidance. The initial verdict was FAIL. All six hard faults could be repaired within the plan. Locations in the table refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:5 | FIRM | Unit identity and calendar | The title repeats the unit number. The header gives school days 113 to 118 without a year label, while the day list uses 253 and 258. | Name the unit “Keep telling” and label both the band-wide and grade 1 school-day numbers for days 51 and 52. |
| s10.md:69 | FIRM | Safeguards and family notice | The sensitive unit has no first-page leave-out note, usable bilingual notice or adult instructions for an actual disclosure. | Put the coverage and leave-out options first. Give both days the same disclosure procedure, restrict rehearsal to a written telling line, and give families the day 49 notice and day 51 home task in English and Spanish. |
| s10.md:10 | FIRM | Instruction and handoff | Placeholders leave the teacher without the help steps, a model, the objectives, supporting facts or a route from unit 7 through independent practice. | In fields 2, 3 and 10, identify the two practice indicators and behavior outcome, teach the two decision rules with Kit, model and withdraw the card on day 51, cite the source and name the optional handoff to day 79. |
| s10.md:35 | FIRM | Entry route | The day list requires retrieval or a bridge, but the retrieval prompt and repair are blank and the ten-minute bridge is unscripted. | Give the five-minute kindergarten retrieval a prompt, key and repair. Where earlier teaching was missed, use the first ten minutes to teach body ownership, permission to tell and a modeled request. |
| s10.md:42 | FIRM | Assessment and daily evidence | Day 52 has an empty item table. Day 51 has no exit or goal map. Neither the teacher nor the child can use the check as written. | Give day 51 a choice-and-reason exit. On day 52, rehearse the friend's line, collect the script and use unseen pictures for selecting a next helper, making a request and explaining a choice. Supply ownership, look-fors, samples and accessible response modes. |
| s10.md:53 | FIRM | Marking and response | The blank register and untimed marking and response placeholders leave no way to score about 30 children's work and act on it in the required final five minutes. | Add four anticipated errors, a matching repair for each, a timed first pass, after-class finishing time, the two private self-checks, a one-child path and the paper supplies for simultaneous individual work. |

Counts: 6 FIRM, 0 SOFT.

For the layer above: none

For the layers below: none

Checked:

- Retrieved the day 51 and 52 rows with a Python CSV reader. Verified both complete day-list rows verbatim, including the blank code cells, kinds, goals and notes. Section 10.1 owns all three day 52 items.
- Matched the practice actions to NHES.S3.2.2 and NHES.S4.2.3 (owned by unit 7) and the outcome to HECAT.V.HBO8. Checked the unit 5 bridge, unit 7 handoff, unit 9 extension, unit 16 return and exclusion from course-level checks. No separate readiness check or course defaults file applies.
- Traced both day 51 paths, the step card from model to withdrawal, the friend rehearsal, two self-checks and new pictured assessment scenes. Checked sample answers, scoring by skill step, valuing by reason, privacy, disclosure handling and the bilingual advance notice.
- Verified 30 minutes for either entry route on day 51. Day 52 uses 5 minutes for rehearsal, 12 for the check, 8 for the teacher's first marking pass and 5 for response. Finishing 30 records at 40 seconds each takes 20 minutes after class.
- Checked the written decision rules against the Council of Europe's caregiver guidance on body ownership, telling about touch and continuing to seek help. The plan cites the undated source with its consultation date. [Council of Europe caregiver guidance](https://www.coe.int/en/web/children/kiko-and-the-hand)
- The first unitplan.py check reported s10.md lines 23, 24, 25, 26 and 29 as writer placeholders, line 30 as 14 further placeholders, line 61 as missing day 52 items, and line 102 as missing the Spanish family note. Its summary was FAIL s10.md (8), plus FAIL exit-kind for the missing goal map. These are rendered line numbers. The final check printed PASS docs/courses/health-grades-k-to-2/s10.md and no u10 section diagnostic.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. The title and header now distinguish grade 1 school days 113 and 118 from band school days 253 and 258.
2. The first-page note and fields 2 and 9 now cover an individual or school leave-out, the advance notice, an alternative activity, safe rehearsal and what adults do after a disclosure.
3. Fields 2, 3 and 10 now give the modeled skill, objectives, instructional limits, dated source check and handoffs.
4. Field 4 now gives a five-minute retrieval or ten-minute teaching bridge with no personal disclosure.
5. Field 5 now includes the day 51 exit, goal map and three independently answered, teacher-judged day 52 items with keys and samples.
6. Fields 6 to 8 and the single-section notes now give the error repairs, class and home timing, marking, supports and paper materials.

unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.
<!-- read-hashes {"unit:health-grades-k-to-2:10": {"docs/courses/health-grades-k-to-2/s10.md": "0b59168a2cae643b"}} -->
