STATUS: FAIL
Line: days world-history-i 138-139

## Reader: clock (its own verdict: fail)

I walked days 138 and 139 in order for one adult and 30 students, including the full and shortened classroom routes, the no-copier alternative, home instruction, and both sizes of repair group. The day pages have two additional timing faults beyond those counted in the section report. The observer check cannot accommodate its retry, and the exit instructions allocate all five minutes before accounting for closing materials and opening the slips.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d138.md:34` | FIRM | timing | The observer task has 120 seconds after the two-minute independent revision. Even treating each response as one visible mark, the first scan costs 30 × 3 = 90 seconds and the repeat check costs 10 × 3 = 30 seconds. That exhausts the 120 seconds before reviewing authority, reading the observer case, marking or retrying. The stated two-second glance is too short. Both classroom routes retain the entire opening. | Repartition the four-minute return and repair. Allow 90 seconds for the priority cue, independent revision and oral support, 20 seconds to review authority and mark the observer's limit, 90 seconds for the first scan, 10 seconds for correction and 30 seconds for ten rechecks. Keep the five-minute retrieval intact. |
| `d138.md:68`, `d139.md:68`, `opener.md:14` | FIRM | timing | Both exits reserve 240 seconds for answering and 60 for filing. The teacher must first cover the board and models while students close sources, notebooks and folders, then signal students to open the slips. Even 10 seconds for simultaneous closing and five for opening give 10 + 5 + 240 + 60 = 315 seconds in a 300-second block. The 45-minute route removes Partners and retains this same sequence. | Allocate 15 seconds to closing and opening, 240 seconds to answering and 45 seconds to collection by row. Have students pass closed slips to row ends simultaneously, then collect the row stacks into the tray. On 138 use the final collection interval for the brief bank invitation. Match the opener and section plan's collection allowance. |
| `d139.md:48-52` | SOFT | timing | On the many-miss route, two scans of all 30 marks take 2 × 30 × 3 = 180 seconds. The two-minute task plus those scans would fill 300 seconds before the introductory comparison or retry. The page permits a workable overlap because students explain while the teacher scans, but its stated two-second rate obscures that dependency. | Specify 45 seconds for the opening comparison, 30 for the initial mark, 90 for the first scan during written explanation, 30 for correction, 90 for the full rescan and 15 for transition. Total 300 seconds. |
| `d139.md:14-16,26,32`, `materials.csv:313` | SOFT | other | Day 139 returns the marked day 138 slip. The slip exists and its return is explicit in the instructions and handback row, but the materials row lists only day 138 and the day 139 materials line omits it. The teacher can still prepare the folders from the Before class instructions. | Add `Folded exit 138` to day 139's materials line and change that material's `used_days` to `138 139`. |

Counts: 2 FIRM, 2 SOFT, counting the repeated exit fault once.

- Day 138: 2 FIRM, 0 SOFT.
- Day 139: 1 FIRM, 2 SOFT, including the shared exit fault.
- The two section-level FIRMs affecting these days are counted in the section report only.

Data fixes for the lead: In `data/plans/world-history-i/materials.csv:313`, change `Folded exit 138.used_days` from `138` to `138 139`. Keep its existing `made_day`, `kept_in`, `per` and `scored` values. No handback-minute changes are required.

For the layer above: The section plan needs the two repairs recorded in its report. Also align `u10-1.md:49` and `opener.md:14` with the revised exit transition and collection split. The unit plan and course minutes can stand.

Checked / not checked:

- Day 138 totals 11 + 10 + 5 + 14 + 5 + 5 = 50 minutes. Day 139 totals 7 + 15 + 5 + 13 + 5 + 5 = 50 minutes. Dropping Partners gives 45 minutes on each day.
- Both independent blocks accommodate five minutes of desk coaching followed by 30 × 10 seconds of individual evidence checks. Four minutes remain on 138 and three on 139 for continued writing and revision.
- The rotating six consume 270 seconds on each full day. The other pairs can exchange and annotate concurrently. The short routes retain all required individual checks and returns.
- Both home routes total 37 minutes. The one-child routes, board alternatives, three-minute extensions and private absentee arrangements were walked separately.
- Marking allows 30 × 20 = 600 seconds on each day, including the cue and record mark. This is tight but possible with brief notation and one chosen record.
- No additional safety fault found. The pages allow private participation, pauses and later writing, and require no personal disclosure or reenactment.
- Mechanical gates and the other readers' assigned checks were intentionally excluded. Timing is an independent desk estimate, not an observed classroom result.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read both complete day files in order and independently answered all 13 registered questions, including their home uses. I also checked the spoken questions, corrections, extensions, supports and partner answers. Four FIRM findings originate on the day pages or in their practice keys. The two faults originating in the section plan are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/world-history-i/items.csv:1165` | FIRM | key | `s10-P138-1`, printed at `d138.md:112`, asks students where power should come from and whom the historical answers left out. Its required criterion demands **a question about participation**. A student who proposes consent and directly identifies people without representation answers both parts but supplies no question. The criterion can reject that correct response, contrary to lessons 41 and 57 and the teacher's instruction at `d138.md:32` to accept tentative ideas. | Change the criterion to “possible source of authority and a plausible exclusion or question about whose views counted.” Supply a positive sample that directly answers both parts. Retain the unit's compelling question unchanged. |
| `courses/world-history-i/u10-1/d138.md:44,56,120` | FIRM | key | `s10-P138-5` earns credit for two accounts and supported changes of office (`items.csv:1169`). The teacher has just narrated the entire change of office in order. `sources-138.md:10,14,20` supplies the court finding, the same ordered changes, the names and the corresponding dates. The model answer can be assembled by transcribing those lines. The criterion requires no distinction between what the two accounts can establish. This breaks lessons 4 and 46. | Keep the dated strip and both accounts. Add a fresh claim to test, such as “A museum visitor says the trial account alone proves who governed England in 1660. Is that justified? Use both accounts to explain the interruption and return of monarchy.” Require a source-specific limit and supporting evidence from the other account alongside the dated changes. Use the same task at home. |
| `courses/world-history-i/u10-1/d139.md:44,52,56,116-118` | FIRM | key | `s10-P139-3` asks whose debate is protected and why protection matters before a grant. The teacher has already supplied the setting. The next question on the same visible page explicitly identifies members challenging a demand. Then `s10-P139-4` asks students independently to explain essentially the same application they just completed together. Both keys accept members questioning spending before a grant (`items.csv:1173-1174`). This breaks lessons 29 and 46. Hiding the teacher's example leaves the guided answer available. | Give Together a distinct setting comparison. For example, “Made up. A member speaks during a parliamentary debate and later at a town meeting. Which speech falls under this provision? What sets the two occasions apart?” Keep the scan and retry focused on the protected setting. Reserve the application to challenging a spending demand for independent work. Update the home prompt and keys accordingly. |
| `courses/world-history-i/u10-1/d139.md:62-64` | FIRM | key | `s10-P139-5` asks partners to verify the link **into James's flight**. Its key at `items.csv:1175` requires the invasion to be connected to the flight. The supplied check instead confirms the invitation before the invasion and the disputed throne after the flight. Neither statement checks the requested arrow. Moreover, `sources-139.md:10` gives the sequence without the supporting detail about desertions that the cited parliamentary account supplies. A pair writing only dates receives no usable correction of its missing reason. This breaks lesson 68 and the item's own causal criterion. | Add to the invasion summary, “Many of James's officers went over to William as the invading army advanced.” Replace the spoken check with “As William advanced, officers deserted James. Losing military support helps explain why James fled. The date alone does not explain his flight.” Accept equivalent evidence-based causal explanations. |
| `courses/world-history-i/u10-1/d139.md:56,118` | SOFT | key | `s10-P139-4` ends with “Mark who could participate.” The immediately preceding sentence concerns members debating a demand. The positive sample instead describes restrictions on choosing members. A student could reasonably answer about parliamentary speakers alone. | Ask “Who could debate the demand, and what limited who could choose members of the Commons?” Name both kinds of participation in the criterion. Accept the county property qualification or an accurate explanation of the varying borough rules. |

Counts: 4 FIRM, 1 SOFT.

- Day 138: 2 FIRM, 0 SOFT.
- Day 139: 2 FIRM, 1 SOFT.

Data fixes for the lead:

- `items.csv:1165`, `s10-P138-1`. Replace the required criterion as above. Add a positive sample such as “Government should rest on people's consent. People without a representative voice could be left out.” Update `wrongs.csv:1153` to match the criterion.
- `items.csv:1169`, `s10-P138-5`. Retain the dated recording and revision directions. Add the visitor's claim and require the distinction between the trial finding and the later evidence of Restoration. Update the answer, samples, required criterion and `wrongs.csv:1157`.
- `items.csv:1173`, `s10-P139-3`. Replace the guided stem with the parliamentary debate and town meeting comparison. Key the protected parliamentary proceeding and the limit of that specific protection. Update the positive sample, required criterion and `wrongs.csv:1161`. Retain error A.
- `items.csv:1174`, `s10-P139-4`. Clarify participation as above. Preserve the causal chain, reasons, protected debate and grant application. Update the corresponding criterion in `wrongs.csv:1162`.
- `items.csv:1175`, `s10-P139-5`. Add the loss of military support as an acceptable evidence-based explanation in the answer and positive sample. Preserve the invasion-to-flight criterion. The existing `U10-invasion` source row supports the added detail.

For the layer above: The section-level retrieval and exit corrections are listed in the section report. No additional unit-plan or progression change is needed.

Checked / not checked:

- **Day 138:** Checked `s10-P138-1` through `s10-P138-6` and `s10-X138`, including every home reuse. Traced the observer task to `d011.md:43-45`, the revision routine to `d137.md:31,52,56`, and the historical reasoning to `d138.md:40-52`. The statutory source-identification task requires locating the applicable text. The partner task requires locating evidence for the final entry. Both can use the source itself.
- **Day 139:** Checked `s10-P139-1` through `s10-P139-5` and `s10-X139`, including every home reuse. Traced the supporting question to `d004.md:40`, the organizer to `d027.md:48`, and the historical and legal instruction to `d139.md:40-56`. The invented town and council cases are distinct.
- **Exits:** Checked the titles, goals, spoken instructions, source sheets, remaining questions, sentence frames and closure directions at `d138.md:68,86` and `d139.md:68,86`. Neither invented exit dispute is worked beforehand. The historical limits needed for E139 are supported by the [statutory provisions](https://avalon.law.yale.edu/17th_century/england.asp) and [franchise history](https://researchbriefings.files.parliament.uk/documents/RP13-14/RP13-14.pdf).
- **Causal evidence:** The [parliamentary invasion account](https://www.parliament.uk/about/living-heritage/evolutionofparliament/parliamentaryauthority/revolution/overview/invasiondesertion/) specifically identifies defections as contributing to James's decision to flee. That evidence supports the proposed partner correction.
- **Pictures and safety:** Neither day contains a picture or a figure-coded item. The organizers are textual. No required personal disclosure or unsafe activity was found.
- **Scope:** No historical judgment rests on memory. Mechanical gates, timing, hand-offs and rendered output were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read days 138 and 139 in full and in order, including the teacher and student pages, home and alternate routes, their item rows, and the exit and repair instructions on days 137 and 140. Both days retain their planned engine order, independent writing and exit tickets. The receiving pages provide the classroom repair slots for A and B. Five additional FIRM findings remain across the two days, with recurring faults counted once.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d138.md:76-86; d139.md:76-86 | FIRM | lost | Both home versions require source reading but tell the adult to use “the sheet.” The home generator at scripts/lesson.py:2574-77 lists the student page and exit ticket. It does not supply the classroom print instruction to back the student page with the separate source piece. Consequently the home print directions omit **An office in dispute** and **From invitation to law**, which the guided and independent items require. | Name the corresponding source sheet explicitly in each Swap line. Tell the adult to print it with the student page, keep the source side covered until directed and keep the exit separate. On 139 also bring forward the saved dated strip. |
| d138.md:80,86; d139.md:80,86 | FIRM | handoff | The home route asks for yesterday's cue on both days. Day 137:72 files both attempts, and day 138:86 files the slip. Neither home handoff tells the adult to prepare the private correction cue that the next home lesson requires. Day 139 also needs its own cue for the next lesson. The classroom Tomorrow directions are absent from the generated home view. | In the home directions, have the adult use the supplied answer and look-fors after the independent response, write one private correction cue and return the work before the next repair. On 138 explicitly collect the day 137 revision, Final fold and cue, with instructions to prepare the cue from the prior answer if necessary. Retain unscored practice. |
| d138.md:94,120; d139.md:94,118 | FIRM | lost | LESSON-DAY.md:207-213 requires a frame under Words and supports to appear on the student page under its question. The two teacher pages offer “The loss of ___ mattered because ___” and “Debate mattered because ___.” Neither student page prints its frame. The student renderer at scripts/lesson.py:2526-36 uses the authored student sides. | Print the loss frame beneath P138-5 and the debate frame beneath P139-4. Retain the teacher directions and withdraw the supports with the other practice material before the exit. |
| materials.csv:313-314; d139.md:15,26,32; d140.md:15,26,32 | FIRM | handoff | The inventory gives each folded exit only its creation day in `used_days`. Both papers are physically returned and acted on the following day, as handbacks.csv:342-343 and the receiving pages require. Neither receiving Materials line names the earlier folded exit. This disagrees with the material schedule a teacher uses to assemble the folders. | Extend the two `used_days` cells to include their return days. Name the returned folded exit in each receiving Materials line. Keep the existing five-minute Warm-up return slots. |
| d139.md:62-64; items.csv:1175 | FIRM | key | P139-5 asks partners to test the causal link **into James's flight**. Its key identifies the pressure created by William's invasion. The promised spoken check instead gives the invitation before invasion and the consequence of flight. Neither statement checks the particular arrow students just marked. | Replace the spoken check with “William's invasion put James under pressure to leave. A date alone does not explain his flight.” Keep the existing partner check interval. |
| d139.md:81-84; u10-1.md:115 | SOFT | handoff | The home version has the adult ask about the setting of protected speech. It does not explicitly give the planned adult exchange about defending an arrow before the model is put away. P139-4 still requires the student to write reasons independently. | During Together, have the adult ask the student to defend one modeled arrow using a source detail, then cover the example before independent writing. |
| d138.md:98; d139.md:98 | SOFT | handoff | Both Tomorrow paragraphs identify the receiving day and the intended correction, but neither states the five-minute return allocation recorded in handbacks.csv:342-343. The receiving pages actually supply it. | Add “Use the first five minutes of Warm-up for the private return and correction” to both Tomorrow paragraphs. Preserve the separate follow-through in Teach. |

**Counts:** 5 FIRM, 2 SOFT, counting repeated patterns once.

- Day 138: 4 FIRM, 1 SOFT.
- Day 139: 5 FIRM, 2 SOFT.
- Four FIRMs and one SOFT occur on both days. The section-origin findings are counted only in the section report.

**Data fixes for the lead:**

- `materials.csv:313`, `Folded exit 138` — change `used_days` from `138` to `138 139`. Set `note` to `Collect privately. Return in the numbered folder on day 139.`
- `materials.csv:314`, `Folded exit 139` — change `used_days` from `139` to `139 140`. Set `note` to `Collect privately. Return in the numbered folder on day 140.`
- Preserve `handbacks.csv:341-343` and the existing exit item identifiers. The P139-5 answer already supplies the correct causal link.

**For the layer above:** none beyond the findings recorded in the section report.

**Checked / not checked:**

- Verified the two 50-minute sequences, the 45-minute Partners cuts, both 37-minute home routes, the named Show moves, the source sheets and the exit identifiers.
- Traced E138 error A through day 139's office and participation work, Restoration recheck and independent follow-up. Traced E139 errors B and A through day 140's grant-maker and representation work, diagram recheck and independent follow-up.
- Verified the private record, quick record, family notice, public-account invitation and bank, and the separation of teaching material from the reserved assessment.
- Both dayshape reports were clear for these days. The scoped lesson check returned zero failures and one informational kit-number note per day. The frame check returned zero failures.
- The repository-wide lesson check did not finish. Browser print fit, full timing feasibility and independent blind solving were not checked in this promises read. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-i:138": {"courses/world-history-i/u10-1/d138.md": "b60ac834f85aac59"}, "day:world-history-i:139": {"courses/world-history-i/u10-1/d139.md": "3a33955d013c883d"}} -->
