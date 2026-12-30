STATUS: FAIL
Line: section chemistry 2.4

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 16 supporting pieces, the four day pages, the unit plan and the relevant course rules and ledger rows. The four classroom schedules each total 50 minutes. The ordinary oral rotation fits, including its recording intervals. Two problems remain in the section's allocation of adult time, one involving accommodated participation and one involving preparation of the assessment references. The shorter-year option also needs a decision above this section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u02-4.md:113-115,211` | FIRM | one-adult | The plan offers dictated reasoning and supported speech while requiring the teacher to hear and record all 30 speakers. The teacher is occupied for 30 × (45 + 15) = 1,800 seconds of the 1,800-second rotation. The 15 seconds already include notation and changing speakers on `d028.md:48`. Even one additional five-second dictated label exceeds that allocation. The 45-minute path removes Share, the only subsequent packet-working interval. `ENGINES.md:78` requires the individual adult work to fit. | Give a student needing a scribe a separately supervised packet-writing appointment before written feedback, using the existing 35-minute packet makeup provision. Retain the student's ordinary oral minute and omit the duplicate oral turn from that appointment. State when the student completes independent accessible work during the classroom rotation. Carry this arrangement into the opener and day 28. |
| `docs/courses/chemistry/u02-4.md:129-130,142` | FIRM | timing | The three minutes after day 29 have to establish that 30 individual models are clean for the assessment. `model.md:15-19` has three separate written entries. Even three single-mark glances cost 30 × 3 × 3 = 270 seconds, against 180 available. Reading the entries against the board costs at least 30 × 3 × 5 = 450 seconds. `d029.md:100` additionally requires replacing examples and covering the reading sides. The ten ticket-marking minutes are already fully allocated. This affects both lesson lengths. | Allow ten minutes for references, with 15 seconds per model for reading its three entries and five for backing or substituting a prepared clean copy. Keep ten minutes for tickets. Set day 29 `mark_min` to 20 and specify the clean replacement master and opaque backing in the preparation instructions. |
| `courses/chemistry/u02-4/cues.md:13-21` | SOFT | other | The slip has one teacher-question line. Day 28 requires three written mechanism cues, and `d030.md:84` later requires an individual copy of the oral entry. There is no designated space for that entry. The teacher can use available margins, but the printed form makes the private return harder to manage. | Give the slip three short cue rows labeled by comparison and a separate teacher-only space for the oral note copied after scoring. Keep the shared speaking sheet private. |
| `data/plans/chemistry/materials.csv:39-100` | SOFT | other | All four `days.csv` supply lists name `paper and pencil`. That exact material has no ledger row. The model notebook row covers pencils and paper boards on days 28, 29 and 31, and the scope assumes ordinary stationery. The supplies are obtainable, so this does not prevent the lessons from running. | Add the common stationery row described below, including the tracing scrap used on day 28 and blank response paper for the no-copy paths. |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead: In `data/plans/chemistry/materials.csv`, add `paper and pencil,28,28 29 30 31,folder,student,"Pencil and loose writing paper. Include one tracing scrap on day 28, paper boards on day 29 and blank response sheets for the no-copy paths.",no`. Update the `private feedback slip` row's note to identify the three mechanism cues and the separate private oral entry. The revised marking minutes belong in the section and day headers.

For the layer above:

- `docs/courses/chemistry/scope-and-sequence.md:267-273,282` directs the shorter-year route to fold day 29 into day 28. Even dropping Share, day 28 consumes 5 + 30 + 8 + 2 = 45 minutes. Adding just the 15-minute record revision makes 60 minutes, before the source comparison or consensus model. More decisively, the teacher owes 30 × 90 = 2,700 seconds of packet feedback between production and revision. `s02.md:63,65,239-240` requires that sequence. Remove this fold from the shorter-year table and retain day 29 as a separate meeting. Recalculate the claimed calendar saving or identify a different feasible consolidation elsewhere.
- `docs/courses/chemistry/s02.md:112` needs its 90-minute marking allowance reconsidered in light of the day 30 finding below. Preserve all six scored components and the written feedback.

For the layers below: Day 30 has a separate FIRM marking-time finding. Days 28 and 29 inherit the two section findings above. The day report counts those inherited faults only here.

Checked / not checked:

- Checked the section's timings against the unit allocations, the four day schedules, the relevant handback rows, the print instructions and the supporting pages.
- Checked both 45-minute teaching routes, the protected 50-minute assessment and response routes, the longer repair option, the home and no-copy alternatives, and the shorter-year fold. No separate once-a-week route is specified.
- Confirmed the referenced source pages exist. Checked the paper-only safety arrangements. No live chemical handling is required in this section.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course chemistry`. The mechanical reports and lesson check were excluded by this reader's narrowed assignment.
- No external sources or memory-derived factual claims were needed. Timing judgments use the brief's stated allowances and the repository's own allocations. No classroom trial or rendered print inspection was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all 17 supporting pieces, the unit plan, the relevant course rules and data rows, and the earlier teaching needed to solve the questions. Two transfer prompts permit scientifically sound responses that cannot earn the points specified in the unit plan. Both need revision before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u02-4.md:45`, `courses/chemistry/u02-4/one.md:15-32`, `items.csv:156` | FIRM | key | T1b asks for improved recordings for Sheet one, which contains two reports. A student could request finer load measurements with matched grain sizes, packing, repeated trials and appropriate limitations. That answers the printed question but misses the required temperature resolution and melting comparison in `s02.md:62`. This violates lessons.txt rules 41 and 57. | Specify the investigation being improved. Replace the prompt with “Invented for practice. Request better existing recordings of the melting of L and M. Justify the measurement resolution, controls and repeats. Weigh cost, time and risk, and explain what the improved comparison could and could not establish about attractions.” Keep all four scoring relationships. |
| `docs/courses/chemistry/u02-4.md:49`, `courses/chemistry/u02-4/two.md:15`, `items.csv:158` | FIRM | key | T2b asks for a follow-up test with electrical and visual evidence over time. A student could hold the strip bent and record resistance and contact images over time to test whether the path persists. That answers the question but misses repeated bending, expressly required for the fourth two-point relationship in `s02.md:63` and the item key. | Replace the final two sentences with “Design a follow-up test of whether the contact keeps working through repeated bending. What electrical and visual evidence would you collect, and how would it test your explanation?” Retain the two points for the complete proposed investigation. |
| `courses/chemistry/u02-4/contrasts.md:23`, `items.csv:282` | SOFT | key | The secure challenge says “equal bulk behavior” while its example establishes equal pass decisions. Sheet two gives different flat resistances, 4 and 5 ohms. The intended categorical comparison works, but the wording invites a numerical objection. | Ask “Does meeting the same performance requirement always require identical structures? Use evidence from your returned work to challenge that claim.” Keep the example of the two flat contacts. |

Counts: 2 FIRM, 1 SOFT

**Data fixes for the lead**

- `data/plans/chemistry/items.csv`, `s02-E4`, replace `stem` with the T1b wording above.
- `s02-E6`, replace the last two sentences of `stem` with the T2b wording above.
- `s02-P31-2`, replace `stem` with the secure challenge above.
- Preserve the transfer point allocations, answers, error letters and numerical evidence.

**For the layer above:** none.

**For the layers below:** Day 29 has a matched-property key restriction. Day 31 requires an unrequested explanation on the observation classification. Both are detailed in the days report. The two transfer findings originate in the section plan and are counted here only.

**Checked / not checked**

- Checked all supplied drawings in their source code, including the UTF-8 signs, force arrows, molecular groupings, tensile legend, transition readings and contact gaps. The transfer calculations and numerical comparisons agree with the unit plan.
- Checked source rows and external references for [intermolecular forces](https://openstax.org/books/chemistry-2e/pages/10-1-intermolecular-forces), [liquid properties](https://openstax.org/books/chemistry-2e/pages/10-2-properties-of-liquids), [phase transitions](https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions), [molecular and metallic solids](https://openstax.org/books/chemistry-2e/pages/10-5-the-solid-state-of-matter), [mixture composition](https://openstax.org/books/chemistry-2e/pages/11-4-colligative-properties), [measurement uncertainty](https://openstax.org/books/chemistry-2e/pages/1-5-measurement-uncertainty-accuracy-and-precision) and [evaporation conditions](https://van.physics.illinois.edu/ask/listing/1471).
- Checked [electrical interactions](https://openstax.org/books/physics/pages/18-1-electrical-charges-conservation-of-charge-and-transfer-of-charge), [short-range repulsion](https://openstax.org/books/chemistry-2e/pages/8-1-valence-bond-theory), [resistance](https://openstax.org/books/physics/pages/19-1-ohms-law), [circuits](https://openstax.org/books/physics/pages/19-2-series-circuits), [polymer structure](https://openstax.org/books/organic-chemistry/pages/31-7-polymer-structure-and-physical-properties), [polyethylene flexibility](https://msecore.northwestern.edu/331/331text.pdf#page=45) and [receptor binding](https://www.nigms.nih.gov/biobeat/2023/10/how-do-medicines-work).
- Direct browser checks remain outstanding for [C2S23](https://ndl.ethernet.edu.et/bitstream/123456789/61799/1/1151.pdf), [C2S26](https://galileo.phys.virginia.edu/classes/606.ral5q.spring05/Chapter16pdf/plastics.pdf), [C2S27](https://repository.lib.ncsu.edu/server/api/core/bitstreams/f41d1a6b-cc99-4a67-a1f7-f07c2696bb38/content) and [C2S29](https://www.usgs.gov/water-science-school/science/condensation-and-water-cycle). Independent supporting references were available for [granular packing](https://www.math.ucla.edu/~mason/papers/granular-review-published2018.pdf#page=2), [polymer recoil](https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/47b8bb075c947c20da6f30ac2fbb0719_MIT3_11F99_elas_2.pdf#page=8), [electrical contacts](https://www1.coe.neu.edu/~smuftu/docs/2011/ME_5656_Term_Project_Tribology%20of%20Electrical%20Contacts.pdf#page=3) and [condensation](https://www.ei.lehigh.edu/learners/cc/planetary/planetary5.html).
- Anticipated student errors are from memory as identified in the unit register. Constructed observations are invented for practice. No finding relies on memory alone.
- Mechanical checks, timing, engine compliance and hand-offs were outside this reader's narrowed assignment. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 17 non-day pieces, the unit plan, the relevant course rules and ledger rows, and the incoming and receiving plans. The ordinary four-day sequence preserves the investigation, the single spoken revision, the written communication packet and both transfers. The section is not ready for final read. Its printing commitment, promised extension, absence arrangements and outgoing repair need reconciliation.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-4.md:89`, `scope-and-sequence.md:104` | FIRM | content | The section promises to use the existing printing allowance of six single-sided pages per student for the **whole unit**. The print lines at `d028.md:16`, `d029.md:16`, `d030.md:14` and `d031.md:15` require 3 + 3 + 4 + 2 = 12 printed sides per student in this section alone, counting a double-sided half slip as one full side. Earlier unit days already consume part of the allowance. | Give the section an actual print tally and a specified reuse or board route that fits the approved allowance. If that cannot preserve the assessment sheets, refer the revised unit printing quantity and cost to the owner before claiming the allowance holds. |
| `u02-4.md:191`, `opener.md:24-39`, `u03-1.md:65` | FIRM | handoff | The first minute of day 32 is explicitly promised to a fresh, letter-specific retry of the response front. `handbacks.csv:68-70` reserves that minute and two separate drawing minutes. The receiving plan returns the drawings but never returns or retries the front. Its eight-minute opening instead proceeds through the hook, observation marks and proposals. This loses the second attempt for unresolved A through J. | Amend the receiving day 32 plan to reserve minute 1 for the assigned `s02-F31-A` through `s02-F31-J` question and check, then one minute per readiness drawing. Preserve the hook by reallocating the remaining opening work explicitly. Carry the same sequence onto the eventual day page. |
| `opener.md:15,19`, `u02-4.md:95,190-191` | FIRM | handoff | The opener gives an absent student eight minutes for a missed exit without distinguishing day 31. Day 31 requires a ten-minute independent response and two five-minute readiness drawings. Even the drawings alone require 5 + 5 = 10 minutes. There is no separate recovery route for a student who attended the assessment but missed the response day. | Restrict the eight-minute provision to E28 and E29. Specify a supervised day 31 makeup with the same feedback and response sequence, ten-minute parallel case and separate five-minute drawings before the corresponding answers or repairs are shown. |
| `s02.md:254`, `u02-4.md:211` | FIRM | lost | The unit promises an extension critiquing a contradictory property pattern. The section substitutes identifying a further observation, and the day extensions address legibility, uncertainty or labels. No supplied contradictory pattern or task delivers the promised critique. | Supply a short, fresh contradictory property record with a question and expected judgment. Place it in the day 29 longer route, with its own minutes and item row, retaining the request for evidence that could change the judgment. |
| `u02-4.md:80,83` | SOFT | handoff | The contrast column dates the length-and-recovery correction to day 28 and the pre-contact repulsion correction to day 29. Those days flag the errors. The explicit corrections occur on days 29 and 31 respectively. The repair slots themselves exist. | Distinguish the day the error is detected from the day its corrective contrast is shown. Keep the existing E and H repair dates. |
| `cues.md:13-21`, `u02-4.md:105,139` | SOFT | other | The packet promises three mechanism-specific cues, but the feedback slip has one teacher-question field and one evidence field. The later individual oral note also needs a clearly identifiable private location. | Give the slip three compact labeled cue spaces and a separate private oral-entry space or identify the separate sheet that holds it. |

**Counts:** 4 FIRM, 2 SOFT.

**Data fixes for the lead:** Add a day 29 `items.csv` challenge row and corresponding `wrongs.csv` row for the restored contradictory-pattern extension. Retain `handbacks.csv:68-70` and the existing ten retry rows. The missing receiver is in the next section plan.

**For the layer above:**

- `scope-and-sequence.md:267,273,282` folds day 29 into day 28 on the shorter calendar, saving a full meeting. `s02.md:63,65,239-240` requires written feedback on the completed day 28 packet before day 29 revision. The section allocates 55 minutes of marking between meetings. Even removing Share leaves 45 minutes on day 28, and adding the 15-minute revision alone makes 60 minutes before the source comparison, model or second exit. Remove this fold from the approved list pending a replacement that preserves feedback before revision. Reconcile the claimed calendar saving.
- Reconcile the printing allowance in `scope-and-sequence.md:104` and `s02.md:135` with the actual unit inventory. The section alone requires at least 360 full-side equivalents for 30 students, compared with the unit allowance of 180. The owner should decide any spending change.
- The adjacent receiving plan needs the day 32 correction specified above. `s03.md:27` also still says no day 31 lesson or Tomorrow line exists.

**For the layers below:** The days report identifies the missing source fallback, the disposition of the collected consensus models, conflicting correction directions, and the unit 3 readiness key and home handoff.

**Checked / not checked:**

- Checked the plan, all pieces, named routines, assessment allocations, paper routes, shorter paths, error register and returns against the supplied layers. The copper, polymer, binding, tensile, melting and contact data agree across the relevant records.
- Both day-shape reports ran. Neither named section 2.4 or days 28-31. The 13 reported plan findings concern other sections.
- The full lesson check could not obtain a writable temporary print directory. The scoped nonprinting check found zero failures across all 21 files. `frame.py check chemistry` found zero failures.
- Days 32 and 33 have plans but no written lesson files in this checkout. Checked the receiving plans only.
- This was the promises and mechanical read. Independent timing, blind solving and rendered-page review were outside my assignment. No external factual claims or memory-derived findings were needed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:2.4": {"courses/chemistry/u02-4/contrasts.md": "725c53c2f9cbc2ec", "courses/chemistry/u02-4/cues.md": "5fb2587a2e0b5852", "courses/chemistry/u02-4/key-notes.md": "6471be37595087fe", "courses/chemistry/u02-4/loop.md": "6b0a8e0e5d38b55b", "courses/chemistry/u02-4/model.md": "23fd61dae68a7ce3", "courses/chemistry/u02-4/one.md": "951e638847ad4267", "courses/chemistry/u02-4/opener.md": "a11fdf311168d9d7", "courses/chemistry/u02-4/packet.md": "8d69622c6e2ba3a8", "courses/chemistry/u02-4/panel-28.md": "5a52d8a93f398556", "courses/chemistry/u02-4/panel-29.md": "7856b154d36b2835", "courses/chemistry/u02-4/parallel-1.md": "faf74376f91d51b1", "courses/chemistry/u02-4/parallel-2.md": "2442a0ce7b4afac9", "courses/chemistry/u02-4/parallel-3.md": "87b9274ee1784ad7", "courses/chemistry/u02-4/parallel-4.md": "7cffef75a9331351", "courses/chemistry/u02-4/readiness.md": "b0c5b954cdc8bc87", "courses/chemistry/u02-4/reading.md": "77297f4b6376d975", "courses/chemistry/u02-4/two.md": "315d0dd623726c32", "docs/courses/chemistry/u02-4.md": "ae43659424a78f81"}} -->
