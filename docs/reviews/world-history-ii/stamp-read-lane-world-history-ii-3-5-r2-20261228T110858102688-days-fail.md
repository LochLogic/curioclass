STATUS: FAIL
Line: days world-history-ii 36-37,39

I read days 36, 37 and 39 in order, including the teacher, student and home routes, their referenced pieces, applicable earlier instruction and all work and feedback promised between them. Each uses its intended engine and provides visible retrieval, an observable teacher response, individual work and a separate exit. Day 39 has one independent hard fault in the recovery of missing historical knowledge. The E36 timing fault and the C37 disclosure originate in the section materials and are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d039.md:26,34–36,44–51 | FIRM | handoff | The day tells students to recover a missing historical fact from returned evidence, cover it and correct their answer. `u03-5.md:135,291` explicitly requires this even for blank responses. A student who left 3c blank receives the sitting packet, which contains no Spanish or Portuguese mission evidence or named Indigenous legal response. The generic instruction at line 47 and the four alternatives in `key-guide.md:25–30` supply none of those facts. The same problem occurs for other recall-only items. A student outside the teacher's group cannot execute the assigned recovery independently. | During marking, place one short, accurate, item-specific factual extract in each affected student's private feedback for every missing recall component. Alternatively, file the relevant marked teaching extract with that student's return. Name these extracts in materials and Before class. For 3c use the applicable lines from `sources-29.md:32–34`. Have the student read, cover and reconstruct the link within the existing five-minute correction. Keep each extract available for additional supervised repairs. |
| d036.md:57–63,85–87 | SOFT | lost | Dropping Partners removes the only explicit comparison of the two Adwa accounts' different emphases. Both readings remain in individual work, so the historical goal survives, but the shorter route loses this source-comparison practice. | Include one brief contrast between the two accounts in the independent evidence notes when Partners is dropped. Retain the leadership decision for day 37. |
| d036.md:75–83; d037.md:70–78 | SOFT | ladder | The home route gives the tariff definition on the day 36 student page but omits the classroom's revenue example. Day 37 then asks the home student to infer a possible export-tariff aim. | Add the separate imported-paper tax example to day 36's home Read part. Keep the export tariff reserved for E37. |
| d037.md:49–54 | SOFT | one-adult | Each argument check uses exactly 30 × 10 seconds = 300 seconds of a 300-second window. This can work if the ten seconds includes movement and recording, but the page leaves that operational assumption implicit. | Have writers flag the four required locations visibly in a fixed order. State that the ten seconds includes moving to the next desk and recording both ticks. Keep papers in place during cultural writing. |
| d039.md:34–36,86–94 | SOFT | handoff | The class route keeps every original at school. The home route requires the marked packet, revised argument and E37 cue without explaining how the adult obtains them while originals remain at school. | Specify that the home route uses the learner's own home-generated work or private copies of the marked components and cue. Keep school originals in their numbered folders. |
| d039.md:34,106–108 | SOFT | handoff | The return directions identify the assessment and carried products descriptively, but omit their item IDs. This complicates checking that every separately scored component and the E37 cue reached the right writer, as required by `lessons.txt` lesson 53. | Add a compact return checklist for E1–E5, E3a–E3c, E5A, E6, E6c–E6e, E7, E8, X37 and the unscored map feedback. Identify X39 separately for the pre-day-40 return. |

**Counts: 1 FIRM, 5 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 36 | 0 | 2 |
| 37 | 0 | 1 |
| 39 | 1 | 2 |

**Data fixes for the lead:** If the factual-extract repair is implemented as separate papers, add a `materials.csv` row with `material` = `Private factual recovery extracts`, `made_day` = `38`, `used_days` = `39`, `kept_in` = `numbered folder`, `per` = `student`, `note` = `Prepare during marking for missing recall components. Release with individual feedback after the sitting. Cover before reconstructing the explanation.`, `scored` = `no`. No scoring or error-letter changes are needed.

**For the layer above:** The day 37 E36 correction duration and the C37 movement disclosure are counted in the section report. Preserve the five-minute E36 handback in the unit plan and ledger. Resolve the regular 45-minute Respond route at section level while retaining all required review.

**Checked / not checked:**

- Both requested engine reports returned no findings naming these pages or their section. The filtered lesson check encountered the sandbox temporary-directory failure. The frame fallback passed with zero failures. Direct in-memory `check_day` and `new_day_gates` checks for all three pages returned no FAILs.
- The direct checks produced informational notes concerning plan numbers and future days 38 and 40, which have no lesson files in this checkout. The planned handbacks were checked against the section and ledger. Actual receiving-page implementation on those two days remains unverified.
- The current kit's teacher-prose ceiling in `lesson.py:602–608` differs from the older prose limits in DEFAULTS. The three pages pass the active kit checks. Teacher prose counts were 861, 955 and 1,069 words respectively. No mechanical failure was inferred from the superseded ceiling.
- Student reading was counted with `lesson.words()` across the expanded student page, main sheet, separate exit evidence and exit stem. The totals before earlier selections and oral exclusions were 369, 390 and 394 words respectively. The specified read-aloud directions and limited extracts provide a route within the independent-reading allowance. Day 37's 40-word evidence allowance and five-word E36 rereading bring printed and selected prose to 435 words. Day 39's twenty-word return selection brings its total to 414. Physical print fit was not verified.

| Day | Engine and invariant evidence | Timing and one-adult check |
|---|---|---|
| 36 | `sources`. Retrieval at 31–37. Together marks, scan and correction at 47–53. Individual source classification and explanation with the E35 group at 55–59. Independent exit and next-day return at 65–67,95–97. | 7 + 9 + 10 + 14 + 5 + 5 = 50. Short route 45. Opening scans require 30 × 3 = 90 seconds following 30 seconds of writing. Together uses 120 seconds for marks and 30 × 6 = 180 seconds for scans, leaving five minutes for chronology, discussion and repair. Fifteen simultaneous pairs use 2 + 3 minutes. Home totals 35. |
| 37 | `sources`. Retrieval at 31–35. Jot and redirect at 41–45. Individual map, comparison, sourced claim and cultural notes at 47–54. Independent exit and the two-stage handback at 60–62,94–98. | 5 + 1 + 4 + 28 + 8 + 4 = 50. Short route 42 plus eight supervised minutes. Together uses 60 + 150 + 30 = 240 seconds. Individual work uses 4 + 6 + 12 + 6 = 28 minutes. Each teacher pass uses 300 seconds. The E36 shortfall is counted above in the section report. Home totals 40. |
| 39 | `respond`. Visible retrieval and redirection at 32–40. Group correction at 42–51. Parallel individual application and checking at 53–62. Review and exit at 68–78. Additional support and pre-check return at 104–108. | 5 + 15 + 15 + 5 + 5 + 5 = 50. Short route 45. Opening uses 60 + 60 + 150 + 30 = 300 seconds. Groups use 5 + 5 + 5. Independent application uses 5 + 7 + 3, with 150 seconds of scanning overlapping writing and revision. Together uses 30 + 90 + 150 + 30 = 300 seconds. Home totals 37. |
 
**Exit and carried-question checks**

| Question | Where taught | Where the answer was sought and result |
|---|---|---|
| X36 | d036.md:41–45,49–59 and sources-36.md:12–22 | Checked the student definitions, chronology, Adwa accounts, teacher explanations, remembrance notice and E36. The fictional voice states its concern, but the student must still explain the connection to inherited loss and compare two outcomes. No completed comparative response is supplied. |
| P37-c | d013.md:39–51; d024.md:46–58; d027.md:43–61; d029.md:40–58; d030.md:41–59; d035.md:47–61; d036.md:55–63 | Checked saved map labels, earlier accounts, both writers' selections, the argument sheet and teacher prompts. They supply evidence without a finished sourced argument or rebuttal. |
| P37-d / E5A | d031.md:40–58; sources-31.md:12–26 | Checked both dated economic details and the prior political work. No completed fiscal-versus-treaty comparison is provided. |
| P37-e / map 9 | u03-2.md:99–103; sources-28.md:24–30; d029.md:34 | Checked the invented map values, arrows and headings. Students must calculate or describe the contrasts and qualify causation. Written feedback only. |
| P37-f / E6c | d034.md:46–50 | C1 and C2 provide custody and access evidence. The scholarly consequence requires interpretation. |
| P37-f / E6d | d034.md:46–50,62 | The acquisition and catalog records leave the audience, authority and consent reasoning to students. |
| P37-f / E6e | d034.md:56–58; d035.md:35 | C3 supplies one required movement identification. Counted at its originating piece in the section report. |
| X37 | d036.md:41–43; d037.md:35,49–53; earlier scale instruction at u03-2.md:99–103 | Checked the fort example, M37, E37 and spoken instructions. The constant rainfall, unequal language shares, possible tariff aim and surviving local decision require a new combined judgment. |
| P39-i | d017.md:39,57; d029.md:34; d039.md:46–51,68–74 | Checked the petition rule, output and pay table, map symbol and three claims. The correct list is confined to the private guide. The table supports doubled output, without establishing purchasing power. |
| X39 | d029.md:40; d033.md:39,55–57; d036.md:43–59; d039.md:44–62 | Checked all assigned analogy variants, review records, teacher wording and E39. The timber, fleet, inland roads and harbor-fee settlement remain a new application. Students must supply and qualify their own causal claim. |

- Checked all three exit keys and their registered wrong answers. The numerical contrasts, responsibility for genocide and alternative supported causal qualifications are sound.
- The genocide lesson gives advance notice, identifies living peoples and German responsibility, permits private work and excludes graphic material, reenactment and compulsory personal disclosure. No physical safety hazard was identified.
- The historical checks used the linked sources in the section report. Classroom workload and pace are reasoned estimates, untested with students. No external factual finding rests solely on memory.
- No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-ii:36": {"courses/world-history-ii/u03-5/d036.md": "c603b65ee4df48c4"}, "day:world-history-ii:37": {"courses/world-history-ii/u03-5/d037.md": "86232f9afe3a575a"}, "day:world-history-ii:39": {"courses/world-history-ii/u03-5/d039.md": "428453f0a3634022"}} -->
