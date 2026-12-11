STATUS: FAIL
Line: unit physical-education-grades-6-to-8 6

I read the full unit plan and its rendered facts against the frame, scope and sequence, day ledger, progression and PE guidance. As found, the day list matched the ledger, but 24 writer prompts left the teacher without a skill sequence, scorable checks or a response plan. Seven hard faults were fixed in the unit plan. One remains in the rendered field 4, which schedules three retrievals on a response-only day. Locations below refer to the file as found unless labeled “rendered.”

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:76 | FIRM | Space and access | The supplies prompt gives no way to keep 30 dancers apart through turns and partner changes, or to include a dancer with restricted movement. | Set an arm's-length clearance test, keep changes inside sets, and give stationary, seated, weather and prescribed-rest options. Supply the print path and family swap note in both languages. |
| s06.md:54 (rendered, as found) | FIRM | Retrieval date | The rendered table assigns g5-review-experiences, g4-reasons-strengths and g5-goal to day 79. Its retrieval cell is empty. Scope assigns the entire day to response. | Fix the retrieval facts as specified under “For the layer above.” The authored schedule is corrected. The regenerated table still makes the claim at lines 56 to 58. |
| s06.md:45 | FIRM | End-of-unit assessment | All four assessment cells are placeholders. There is no observed performance, knowledge prompt, conduct guide or basis for comparing growth. | Supply the individual four-phrase task, two separate knowledge prompts, participation evidence across three settings and a conduct observation on 76 carried to 78. Give each its section owner, look-fors and two samples. |
| s06.md:10 | FIRM | Skill sequence and handoffs | No watched first try, modeled cues, withdrawal date or closing performance connects the day goals. The plan also omits the conduct review in field 2 and leaves both seams blank. | Use the frame title and question. Model individual tries, then change partner or formation, remove the card on day 74 and show the routine unaided. Name the reviewed conduct code, incoming skills and later checks. |
| s06.md:84 | FIRM | Cultural source and swap | The source field supplies no teaching source or usable swap while the calendar's named dance still awaits its sensitivity read. | Document the Colombian sources, reserve the named form for confirmation and supply an original side-by-side phrase with its own source line for the same partner tasks. |
| s06.md:35 | FIRM | Before-teaching evidence | Neither of day 67's two prerequisites has a retrieval prompt or a response to a miss. The template asks for another prompt on day 79. | Give one day 67 prompt, look-for and repair per grade 5 row. Remove the day 79 prompt and identify the reference to unit 7, day 81. |
| s06.md:58 | FIRM | Teaching-day evidence | The eleven teaching goals have no exits or practice comparisons. A teacher cannot tell if students can use the skill in a new case before assessment. | Map days 66 to 76 to one production task apiece, with a different practice case, an observable criterion and two examples. |
| s06.md:64 | FIRM | Response and time | Error A is blank. Nothing tells the teacher which cue to repair or how to see all 30 children and use the results on day 79. | Link four error letters to the assessed responses. Budget six four-minute rotations, the five-minute knowledge sheet, teacher marking time and day 79 practice by cue. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: Correct the retrieval table supplied to `plan_facts.py` for field 4. Build this unit's scheduled retrievals from the day rows' `retrieves` cells. Emit only g5-gym-dance-sequence and g5-review-experiences, both on day 67. Day 79's note explains a future retrieval and its cell is empty (days.csv:80). Refresh the generated facts and rerun the read. The frame, scope and day ledger already give the intended dates.

For the layers below: none.

Checked:

- Compared all 14 displayed day rows, cell for cell. Section 6.1 covers days 66 to 79. The two end checks are days 77 and 78. Day 76 supplies the conduct mark. The short paths retain the baseline, conduct, skill and knowledge evidence.
- Checked g6-dance-sequences and g6-express-variety against their prerequisites and grade 7 handoffs, all four named indicator paraphrases, the dance and SEL seams, and the grade 6 year-end check on days 94 and 95.
- Traced the frame's “four-phrase sequence to the beat” to the day 77 goal and individual check. Traced the day 78 knowledge goal to two independent answers and the previously observed activity and conduct records. The teacher's samples stay off the student prompts.
- Checked 30 dancers in six groups of five. At 80 beats per minute each 32-beat run takes 24 seconds. Five runs take two of a group's four minutes. Six rotations take 24 of 45 minutes. Day 78 separately fits 4 + 8 + 24 + 4 + 5 = 45 minutes.
- Checked partner choice of contact, spacing, weather, dry-land activity, body privacy, injury and disability access, and the equipment-free path. Read the Ciénaga community account and the Colombian education guide cited in field 10. The original swap is available pending the sensitivity read.
- The initial course check reported writer prompts at rendered lines 29 to 32, 35 and 36 onward, the missing reviewed code in field 2, missing Spanish at line 126, and the missing goal map in field 5. Its final run printed `PASS docs/courses/physical-education-grades-6-to-8/s06.md` and no unit 6 section-file failures.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Fields 8 and 9 now give space, access, print and family options.
2. Field 5 now includes the skill, knowledge, participation and conduct evidence with keys and samples.
3. Fields 1 to 3 now name the unit, teach the cues, withdraw the card, identify conduct as review and trace the handoffs.
4. Fields 2 and 10 now distinguish the original classroom partner dance from the cultural candidate and document the sources.
5. Field 4 now supplies the two day 67 retrievals and keeps day 79 for response. The separately generated retrieval table still needs the correction above.
6. Field 5 now maps and exemplifies each teaching-day exit.
7. Fields 6 and 7 now connect observations to errors, time the checks and allocate day 79 once.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-6-to-8:6": {"docs/courses/physical-education-grades-6-to-8/s06.md": "327d19b1278b40c0"}} -->
