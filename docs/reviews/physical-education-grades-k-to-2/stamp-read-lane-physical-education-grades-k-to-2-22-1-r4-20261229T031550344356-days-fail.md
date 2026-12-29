STATUS: FAIL
Line: days physical-education-grades-k-to-2 229-240

## Reader: clock (its own verdict: fail)

I read all twelve day files in order, including preparation, teaching, independent practice, partner turns, exits, home alternatives, short paths and after-class work. The daily headings total 30 minutes apiece. The section-level shortages above remain applicable and are counted there once. The day pages also assign overlapping after-class work and leave several equipment and transition details too tight for confident use by one adult.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d236.md:14, 21, 98 | FIRM | timing | The five marking minutes are assigned twice. Line 21 gives sorting 30 × 10 = **300 seconds**. Line 98 assigns drawing the individual cues another 30 × 10 = **300 seconds** inside those same five minutes, with folding also required. The two priced actions alone require ten minutes. | Set `mark_min` to 10 and give five minutes to sorting and five to drawing and folding the prepositioned cues. If folding cannot fit the ten-second cue allowance, increase the figure accordingly. Update the matching exception in `u22-1.md:126`. |
| d238.md:13-14, 110, d239.md:13-14, 110, opener.md:24 | FIRM | timing | The opener requires five minutes of daily record sorting. Each check day already has 15 × 6 × 15 = **1,350 seconds** of response marking. Adding the 300-second sort gives 1,650 seconds, or **27:30**, on 238 against 23 minutes. On 239 add another 300 seconds for reminders, producing **32:30** against 28. Even the rounding allowance leaves each day 270 seconds short. | Set `mark_min` to 28 on 238 and 33 on 239. Name the five-minute private sort separately from marking the six answers and preparing reminders. Alternatively revise the opener to specify a single timed marking-and-sorting operation and demonstrate its combined allowance. |
| d230.md:20, 50, 56, 60 | SOFT | other | The teacher tosses a foam piece before 30 children each make a first throw. The inventory provides 30 pieces and the first explicit signaled fetch follows the children's set. If the demonstration piece stays downrange, only 29 remain. | Retrieve and restage the demonstration piece during the stopped Together reset before the children's waves, or provide a separate demonstration piece and record 31 pieces in the equipment list. |
| d232.md:20, 70-74 | SOFT | timing | The drawing interval is exactly 45 + 30 × 3 + 15 = **150 seconds**. The final 15 seconds must accommodate replaying a flat trail and returning all the drawings. An actual collection and redistribution would allow less than half a second per child before the replay. The preplaced arrangement makes an in-place return possible. | Say that children retain their own numbered slips for inspection, the teacher scans in place, and the children cover and file their own slips during the final replay. |
| d233.md:20, 38, 54-58 | SOFT | safety | The room has ten soft floor spots. A whole-class return for a widespread float or kick error could be read as simultaneous floor practice for 30 before station rotations begin. The correction can be performed safely using the existing spots if the rotation is made explicit. | Use seated hand models for the common contrast. During each two-minute practice or retry interval, rotate three tens through the ten floor spots for 40 seconds each, including changes. Keep the remaining children on the separate stepping route. |
| d236.md:56-68 | SOFT | timing | The private visits consume all 1,380 seconds. The page permits extra private time later for unfinished accounts but does not identify an available interval within the day. If ten children need even 15 additional seconds, that is **150 seconds**, more than the entire closing block. | Name a supervised continuation before the child's feedback on 237 and state its capacity. Keep incomplete accounts pending if that opportunity is unavailable. |
| d237.md:60-72 | SOFT | one-adult | A full half uses 45 + 15 + 15 + 45 + 5 + 45 + 10 = **180 seconds**. During the first 45 the adult watches five helpers. The next 30 are committed to throwing and retrieval while partners reset jackets. There is no spare adult inspection interval between stations if a reset is incomplete. | Prestage the fitted closed sets before each half wherever possible. Require the teacher to check the next set before releasing the wearers. Stop and carry the affected turn forward if the check or adjustment takes longer. |
| d240.md:19, 63-75 | SOFT | other | The day explicitly requires a secure envelope for the band transfer. The private water record materials row lists folders, spare paper and crayons, but no envelope. A clock is also required by every day's print instructions and is absent from the station inventory. | Add a reusable clock or timer to `water unit bay marks` and a secure transfer envelope for day 240 to `private water record` in `materials.csv`. |

Counts: **2 FIRM, 6 SOFT**, counting the repeated assessment-marking issue once on day 238. Section findings are excluded from these totals.

| Day | FIRM | SOFT |
|---|---:|---:|
| 229 | 0 | 0 |
| 230 | 0 | 1 |
| 231 | 0 | 0 |
| 232 | 0 | 1 |
| 233 | 0 | 1 |
| 234 | 0 | 0 |
| 235 | 0 | 0 |
| 236 | 1 | 1 |
| 237 | 0 | 1 |
| 238 | 1 | 0 |
| 239 | 0 | 0 |
| 240 | 0 | 1 |

Data fixes for the lead:

- `materials.csv:49`, `water unit bay marks`, append to `note` that the teacher needs one visible clock or timer for timed waves and transitions.
- `materials.csv:254`, `private water record`, append to `note` that day 240 needs one secure envelope for band transfer.
- `materials.csv:256`, `foam lanes`, change 30 floating foam pieces to 31 only if a separate demonstration piece is chosen on 230.
- Retain the existing assessment and exit items. The timing corrections require no reductions in what children demonstrate.

For the layer above:

- `u22-1.md:126` needs the corrected marking allowance for 236 and explicit treatment of the daily sort on 238 and 239. Revise `opener.md:24` consistently.
- The assessment, shortened-day and equipment-capacity decisions are listed in the section report. They require resolution before these day pages are ready for final reading.

Checked / not checked:

- Walked each timed block, including simultaneous responses, individual turns, private tips, solo work outside the teacher's group, equipment changes, paper handling, missed-cue branches, clarification and dismissal.
- Checked the 27-minute cuts, the 29-minute limit on 236, the 20- and 25-minute substitutions, the reduced-frequency transfer of practice to 237, and the supervised makeup and response alternatives.
- Verified the numbered record, practice pictures, assessment drawing blank, teacher prompt sheets, family sheets, folded reminder and saved star-and-wish card against the relevant materials entries and existing files.
- The ordinary 240 retry and close allocations balance exactly. The retry uses 30 + 15 × 48 + 30 = 780 seconds. The close uses 15 + 90 + 15 + 135 + 45 = 300 seconds.
- Simultaneous demonstrations were credited where the adult can scan one common movement. Individual explanations and meaningful private responses were accounted for separately.
- Mechanical checks and independent question and hand-off reviews were outside this reader's assignment. Actual room dimensions, jacket fit, equipment-change speeds and children's performance times remain untested. No findings rest on prior review memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 229 through 240 in order, including the teacher pages, student sides, home alternatives, practice cases, rolling exits, assessment prompts and response tasks. I traced the questions to the earlier teaching and checked the answer available to the child at each point. One additional FIRM originates on day 229. The two section-level FIRMs also affect the days identified above and are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d229.md:21,38-44,124`, `items.csv:894` | FIRM | key | The print instruction says to read the goal aloud. The student goal names the life jacket. The subsequent empty-boat retrieval asks “What must you wear to ride?” and accepts naming a life jacket as the entire answer. The child can repeat the equipment name already supplied. The unit requires retrieval before teaching at `s22.md:32`, and kit lesson 50 requires asking before revealing the cue. | Keep the student side and jacket picture out of sight during the stream and boat retrieval. Add “Ask all three questions before reading the student goal or showing any jacket.” Read the goal immediately after the responses, when the three rules are taught at line 46. |
| `d238.md:20-21,32,62-64`, `days.csv:239` | SOFT | key | The direction to read the goal aloud is ambiguous on the first assessment day. The student-side goal is safe. The generated teacher header's Goal contains the complete rescue saying, which is part of the separately scored recall. `scripts/lesson.py:2404` prints that full CSV goal. Reading the wrong goal would supply a substantial part of E238-11. | Replace the general direction on both check days with “Read only the student-side goal aloud. Keep the teacher header, cue guide and answers private.” |
| `d238.md:88-91`, `d239.md:88-91`, `pond.md:8-10` | SOFT | content | The home check tells the parent to use the kite picture. The home supplies line omits it, and the student side contains no scene. The generated parent key does describe the scene, so the parent has enough information to reconstruct it, but the preparation step is easy to miss. | Add “Print On the path or draw one child with a kite on a path ending at a pond. Leave out adults and safety equipment. Hide it until the first drawing question.” Keep the drawing unmarked. |

**Counts by day**

| Day | FIRM | SOFT |
|---|---:|---:|
| 229 | 1 | 0 |
| 230 | 0 | 0 |
| 231 | 0 | 0 |
| 232 | 0 | 0 |
| 233 | 0 | 0 |
| 234 | 0 | 0 |
| 235 | 0 | 0 |
| 236 | 0 | 0 |
| 237 | 0 | 0 |
| 238 | 0 | 2 |
| 239 | 0 | 0 |
| 240 | 0 | 0 |
| **Total** | **1** | **2** |

Repeated home directions on 239 are counted at their first occurrence on 238. The shared key findings affecting 232, 238 and 239 are counted in the section report.

**Data fixes for the lead:** None additional. Retain the existing day 229 retrieval stem and answer. Change when the student goal is revealed. Apply the shared item changes listed in the section report.

**For the layer above:** The float-purpose and recall findings are recorded in the section report. No additional change.

**Checked / not checked**

- Checked all 12 days, including the unnumbered responses, repeated demonstrations, partner prompts, private clarifications and home questions. All 67 section item IDs have a corresponding day reference or assessment prompt.
- Traced earlier instruction for stopping and space, turn exchange, balance, stretching, setting equipment down, calm steps, star and wish, and the goal cycle to days 1, 6, 14, 17, 24, 115, 156 and 173.
- Checked fastening, adult-first rescue, distance choice and float-purpose instruction against days 229, 230 and 232. Checked the reflection questions against days 234 through 236 and the subsequent independent recall.
- Compared both assessment cohorts' stems, samples, picture access and private response panels. Checked the home question assembly in `scripts/lesson.py:2539-2607`. It includes all assessment questions and their parent-only answers.
- Treated identifying the reason in the teacher's day 235 memory as a listening task. The private exit requires the child's own experience and reason. Treated the first modeled motor trials as guided rehearsal and checked the changed independent cases separately.
- Outside safety facts were checked against the linked sources in the section report. Anticipated mistakes remain author estimates from memory.
- Mechanical checks, timing, handoffs and rendered-page appearance were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read all twelve days in order, the preceding exit and Tomorrow on 228, and the earlier pages that retained the star-and-wish card. I matched each day against its section block, unit promises, item rows, materials, handbacks and alternative versions. The daily exit references and most paper movements agree. The remaining day-specific faults concern promised follow-up work, repair instructions and record handling.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d236.md:56-62,96-98; d237.md:36-40 | FIRM | handoff | Day 236 promises extra private time later for an unfinished account. Its 23-minute visit block ends with the scheduled accounts. Tomorrow prepares a correction for a two-minute revision on 237. The receiving page has no unfinished-account turn before the correction or revision. An incomplete original account and a revision are different tasks. | Name a private completion opportunity before feedback, with its day, duration and capacity. Keep the original prompts unaided. Give the folded correction and revision only after that account is complete. Update both pages and the E236 handback. |
| d240.md:31-35,41,63-67 | FIRM | handoff | The page requires pairing cleared children across cohorts while deferring anyone still awaiting a check. The retry directions then require fifteen cross-cohort pairs without an alternative. With one outstanding child in groups 4 to 6, fourteen pairs are possible and one cleared child in groups 1 to 3 has no assigned partner or individual turn. This breaks the promise that every cleared child tries one adjustment. | Retain the fifteen 48-second visit windows. Pair available children across cohorts first, then use same-cohort pairs and a singleton when necessary. For an unpaired helper retry, have the adult take the wearer role. Keep deferred children outside feedback and leave their turns pending. |
| d240.md:57-59; s22.md:97 | FIRM | lost | The unit’s response allocation explicitly gives E a float-versus-kick contrast. The day gives E a rest-versus-speed explanation and assigns the separate physical actions only to L. A child assigned E alone can complete the return without making the promised comparison. | For E, contrast the quiet face-up float with alternating kicks, then have the child indicate which permits rest or recovering breath. Keep the separate L retry for the particular movement missed. Use the same distinction on the short and single-child paths. |
| d240.md:69-75; items.csv:891 | FIRM | lost | The `s22-X240-1` practice cell promises private feedback by signal during the exit. The page directs a scan, longer accounts and sealing, but gives no feedback signal. The general practice instruction in the header does not identify an exit response. | During the existing scan give each child a private agreed signal for the observed adjustment or the need for further practice. Record unresolved cues before sealing the records. |
| d234.md:110,120-126 | SOFT | other | The teacher offers the exact practice frame “___ was hard. ___ helped.” The student side omits it. `LESSON-DAY.md:207-208` says teacher-page frames also appear on the student page. The oral practice remains possible. | Add the frame to the practice side, read it aloud and put it away before the independent response. |
| d238.md:18,20; d239.md:18,20; materials.csv:274-275 | SOFT | other | The first and second drawing prompt sheets have the correct `used_days`, are named in materials and are linked in `leans_on`. They are omitted from both the daily supplies lists and the matching `days.csv` supplies cells. The teacher can still locate them. | Append `first drawing prompts` to day 238’s supplies and `second drawing prompts` to day 239’s supplies in both places. |

Counts: 4 FIRM, 2 SOFT. Repeated patterns are counted at their first occurrence.

| Day | FIRM | SOFT |
|---|---:|---:|
| 229 | 0 | 0 |
| 230 | 0 | 0 |
| 231 | 0 | 0 |
| 232 | 0 | 0 |
| 233 | 0 | 0 |
| 234 | 0 | 1 |
| 235 | 0 | 0 |
| 236 | 1 | 0 |
| 237 | 0 | 0 |
| 238 | 0 | 1 |
| 239 | 0 | 0 |
| 240 | 3 | 0 |

Data fixes for the lead: In `days.csv:239-240`, append the corresponding drawing prompt material names to `supplies`. In `handbacks.csv:372`, identify the approved private completion arrangement for unfinished E236 accounts. In rows 374-375, specify the pairing fallback for unequal cleared cohorts. Preserve the existing item IDs and the separate treatment of missing opportunities.

For the layer above: The assessment hold and unresolved short-calendar allocations are reported in the section report. The unfinished E236 account needs a protected completion slot before its revision. No change to the assessed goals is warranted.

Checked / not checked:
- Confirmed the day 228 opening promise, the saved card from 160 and 173 returned on 235, immediate return of the foot drawing on 232, the family card on 236, folded reminders on 237 and 240, and private band transfer.
- Matched the exit IDs, both sets of six printed assessment prompts, the eleven assessment items per cohort, `drop_first` lines, supplies and `used_days`. Checked the home views in memory, including the automatically included assessment questions.
- Both day-shape reports had no in-scope finding. The frame check passed. The scoped lesson check without printing reported zero failures and two informational notes, on 238 and 239.
- The full lesson check could not finish because the read-only sandbox had no usable temporary directory. Printed page fit was not checked.
- Independent timing and blind question review belong to the other readers. No outside factual claims or memory-based findings were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:physical-education-grades-k-to-2:229": {"courses/physical-education-grades-k-to-2/u22-1/d229.md": "0d16a65452c1b737"}, "day:physical-education-grades-k-to-2:230": {"courses/physical-education-grades-k-to-2/u22-1/d230.md": "458a37f76d7b9af7"}, "day:physical-education-grades-k-to-2:231": {"courses/physical-education-grades-k-to-2/u22-1/d231.md": "7ff2c9e46a2401de"}, "day:physical-education-grades-k-to-2:232": {"courses/physical-education-grades-k-to-2/u22-1/d232.md": "8e0bb4fe972f0f62"}, "day:physical-education-grades-k-to-2:233": {"courses/physical-education-grades-k-to-2/u22-1/d233.md": "21545455fa3a33d7"}, "day:physical-education-grades-k-to-2:234": {"courses/physical-education-grades-k-to-2/u22-1/d234.md": "89555bd273ee4fcb"}, "day:physical-education-grades-k-to-2:235": {"courses/physical-education-grades-k-to-2/u22-1/d235.md": "6ab3963d871a077f"}, "day:physical-education-grades-k-to-2:236": {"courses/physical-education-grades-k-to-2/u22-1/d236.md": "7782242c0ce40372"}, "day:physical-education-grades-k-to-2:237": {"courses/physical-education-grades-k-to-2/u22-1/d237.md": "50e3f22c4edae95b"}, "day:physical-education-grades-k-to-2:238": {"courses/physical-education-grades-k-to-2/u22-1/d238.md": "78740552df5c44b8"}, "day:physical-education-grades-k-to-2:239": {"courses/physical-education-grades-k-to-2/u22-1/d239.md": "935fddb55459c08f"}, "day:physical-education-grades-k-to-2:240": {"courses/physical-education-grades-k-to-2/u22-1/d240.md": "d1643620fe62327e"}} -->
