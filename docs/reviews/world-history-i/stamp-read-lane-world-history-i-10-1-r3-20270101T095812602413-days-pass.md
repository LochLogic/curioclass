STATUS: PASS
Line: days world-history-i 138-139

I read both complete day files in order, expanded their item references from the data, checked the incoming and outgoing handoffs and compared the classroom, shorter and home routes. Both days run the sources engine in substance. Each has visible retrieval, an actionable check of every student, sufficient independent writing and a fresh exit. The historical evidence supports the teaching and both exits. No FIRM stands.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/world-history-i/u10-1/d138.md:42` | SOFT | engine | The observer retry gives everyone 15 seconds to reconsider, but the teacher receives no specific direction for responding to a persistent R after the second scan. The later Together check still satisfies I2. | After the rescan, add “For anyone still marking R, point to what the observer actually heard and ask which discussion was missed.” Give this cue during the opening comparison in Together. |
| `courses/world-history-i/u10-1/d139.md:26,42-44,110` | SOFT | handoff | The source side begins underneath the student page and students must keep it closed until asked. Classroom teaching moves into the sources without an explicit instruction to uncover them. The home route supplies that instruction. | Begin the ten-minute teaching passage with “Have everyone turn to From invitation to law. Read the invasion account together.” |
| `data/plans/world-history-i/materials.csv:314` | SOFT | handoff | `Folded exit 139` lists only day 139 under `used_days`, although its own note, the handback row and day 140 all specify its return. The receiving page actually returns it, so the handoff survives. | Change `used_days` to `139 140` and include `Folded exit 139` in day 140's materials header. |

Counts: 0 FIRM, 3 SOFT

- Day 138: 0 FIRM, 1 SOFT.
- Day 139: 0 FIRM, 2 SOFT.

Data fixes for the lead:

- `materials.csv`, row `Folded exit 139`, change `used_days` from `139` to `139 140`. Preserve all other cells.
- The E139 prompt recommendation is counted once in the section report.

For the layer above: none beyond the section report.

Checked / not checked:

- **Day 138, engine and timing.** The parts total 11 + 10 + 5 + 14 + 5 + 5 = 50 minutes. Dropping Partners gives 45. The home route totals 37. The first five minutes contain 60 seconds for folder return and warning, 60 for the hook, 60 for reading the prior cue and 120 for correction. The remaining warm-up minute checks that correction, followed by five minutes of retrieval. The retrieval scan takes 30 × 4 = 120 seconds within those five minutes.
- **Day 138, teaching and independence.** The second teaching interval takes 30 + 25 + 90 + 15 + 90 + 50 = 300 seconds. Together allows 120 seconds for the attempt and 60 seconds per full scan, leaving 60 seconds on the retry path for comparison and correction. Independent work gives six minutes for the strip and eight for the visitor's claim. The teacher cues the prior group for five minutes and checks 30 links × 10 seconds = five minutes while students continue writing.
- **Day 139, engine and timing.** The parts total 7 + 15 + 5 + 13 + 5 + 5 = 50 minutes. Dropping Partners gives 45. The home route totals 37. The opening uses 60 seconds for return and 240 for repair. The supporting question takes 45 seconds, followed by 15 × 5 = 75 seconds of scanning. Teach completes the second 75-second scan and 225-second repair before ten minutes of direct teaching. Together permits two 60-second scans around the two-minute attempt. Independent work retains six minutes for the chain and seven for the claim and participation note.
- **Both days, one adult.** Six speakers × 45 seconds = 270 seconds, leaving 30 seconds for the common check. Each pair has 90 seconds of exchange and 210 seconds of annotation, including that check. The three neighboring pairs can stagger their turns. The optional exchange carries no essential exit teaching. Exit collection takes 15 + 240 + 45 = 300 seconds. Preparation totals 4 + 1 + 2 + 3 = ten minutes. Marking allows 30 × 20 seconds = ten minutes including the cue and record mark. These are tight estimates without observed classroom timings.
- **E138, `s10-X138`.** Financial leverage is taught at `d138.md:40` through `s10-P138-8`. The interruption and return are taught at lines 44 and 56 and `sources-138.md:10-14`. Checked the hook, observer, source comparisons, visitor's claim, partner check, student page, returned papers and source sheet for the dismissal-and-refusal case. No worked answer to that case appears. Line 68 closes the supporting material. The key preserves practice status and leaves exact chronology for day 154.
- **E139, `s10-X139`.** Invitation, invasion, flight and settlement are taught at `d139.md:42`. Grant authorization and restricted participation are taught at lines 44, 48 and 56 and `sources-139.md:10-16`. Checked the town repair, council question, budget example, parliamentary speech comparison, chain, partner check, returned slip and source sheet. Neither the expired bell-metal duty nor the buyer's demand is resolved beforehand. Line 68 closes the evidence. The key correctly distinguishes Parliament's grant from an individual's voting entitlement.
- **Handoffs.** `d137.md:84` and `handbacks.csv:341` lead to `d138.md:32-34`. The E138 return reaches `d139.md:32-40`. E139 reaches `u10-2/d140.md:32-40`, including the grant-maker diagram and participation repair. Both receiving branches combine nearly and not yet. Day 138 introduces the optional public account and printed alternative for day 151.
- **Reading and access.** The student pages, source sheets and exits together count 380 words on day 138 and 345 on day 139 using `lesson.words()`. The additional day 138 board prompt is 33 words. The specified read-aloud passages and assigned prior details leave room under the 450-word limit. The source sheets count 132 and 139 words respectively. Teacher prose counts 954 and 850, within the current kit 21 ceiling of 1,200. The older 750-word default is superseded by `voice.txt` and `lesson.py:602-604`.
- **Safety and participation.** The execution is named plainly. Religious fears are attributed to historical actors. The pages permit pauses, later writing and private participation. No required disclosure, reenactment, outside contact or student handling of the paper cutter appears.
- **Mechanical checks.** Neither verbose day-shape report identified these days or their plan. The full filtered lesson check stopped at the sandbox temporary-directory error. The frame check returned zero failures. In-memory `check_day` and `new_day_gates` produced no failures. The two informational notes concern the plan's kit number 21. Both half-sheet exits generate named response spaces. Physical print fit and classroom performance remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-i:138": {"courses/world-history-i/u10-1/d138.md": "b9479dceecdcd924"}, "day:world-history-i:139": {"courses/world-history-i/u10-1/d139.md": "014c22f0b40a7a29"}} -->
