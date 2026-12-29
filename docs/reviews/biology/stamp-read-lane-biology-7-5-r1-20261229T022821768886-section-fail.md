STATUS: FAIL
Line: section biology 7.5

## Reader: clock (its own verdict: fail)

I read the section plan, all ten pieces, the unit plan, the relevant course rules and ledger rows, and both days. I traced the full and shortened schedules for one adult and 30 students. Two timing faults remain. The shorter schedules cut protected assessment or response time, and the planned individual scan leaves no time for students to produce the evidence being checked.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u07-5.md:104,111-115,126,133-138 | FIRM | timing | Both shortened schedules cut time protected by scope-and-sequence.md:115,123,257 and days.csv:112-113. Day 111 retains 10 + 25 + 5 + 5 = 45 minutes of answers, leaving zero minutes for collection when review disappears. Even allowing just the two minutes for collecting records in s07.md:171 gives 47 minutes, with all five checking minutes still missing. Day 112 drops five minutes of contrasts, leaving 5 + 10 + 15 + 5 = 35 minutes of response against the required 40. The ten readiness minutes cannot absorb the difference. | Protect both 50-minute sittings on the shorter calendar. On day 111 have students close numbered folders at their seats after five minutes of checking and allow two teacher minutes immediately afterward to retrieve them. If periods are shorter, specify separate supervised continuation time for the unfinished work and checking. On day 112 retain the five-minute contrast or place it in a named supervised continuation before readiness. Change both drop instructions and the corresponding day pages together. |
| docs/courses/biology/u07-5.md:136 | FIRM | one-adult | The teacher helps the revision group for five minutes, then has exactly 600 seconds for 30 individual checks at 20 seconds each. The first record must already be available when the students first receive their cases. Allowing the one minute for producing a mark that d112.md:62 correctly supplies gives 60 + 30 × 20 = 660 seconds in a 600-second interval, before any separate movement. This breaks lessons.txt rule 43. | Give one minute to mark evidence, then allow 18 seconds per student including movement and any cue, 30 × 18 = 540 seconds. Check the written citation separately during the following five-minute explanation, with the schedule given in the days report. |
| courses/biology/u07-5/repair.md:20; docs/courses/biology/u07-5.md:77,86,134 | SOFT | one-adult | The independent F group receives a direction to compare reproductive results but no actual results on its card. With 11 students in each of two other priority groups and eight in F, the teacher can spend both five-minute intervals leading the other groups. The teacher page supplies the numbers, so a brief announcement could make the branch work. | Put the two comparisons from d112.md:49 directly in row F of the reusable card. The eight students can then compare the records without interrupting either guided group. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead: Keep the existing assessment and response allocations in days.csv. No change to those rows is needed.

For the layer above: none. The unit and scope already specify the protected minutes.

For the layers below: Day 111 needs a timed no-printer preparation route. Day 112 needs a feasible written-citation check and a revised opening scan allowance. Carry the two section timing fixes into both day pages without counting them again.

Checked / not checked:
- Checked full and short schedules, the earlier fold-in option, independent and guided repairs A through H, secure students, delayed work, home and paper routes, collection, marking and available materials.
- The ten trio sets suffice for the two guided intervals. The optional partner comparison can use students' own completed group boxes.
- Map marking fits the separate ten teacher minutes after class, 30 × 20 seconds. No additional classroom marking interval is needed.
- No once-a-week route is specified. No physical safety hazard was apparent in the paper activities.
- Ran the read-only Biology day-shape lookup. Mechanical gates, question quality, keys and general handoff judgments were left to the other readers as assigned. No outside source or memory-based factual claim was needed. Timing estimates are untested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all ten non-day pieces, the unit plan, the applicable course rules and data rows, and the earlier teaching and retained work relevant to the questions. The four independent assessment items have defensible solutions. The section needs corrections to the repair evidence, repeated practice and one individual response key before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u07-5/repair.md:18` | FIRM | content | Row D supplies an adult scar and a recurring family color. The answer to `s07-P112-2` in `items.csv:708` says the scar is confined to one adult. The card never reports whether offspring have the scar. A student cannot establish that contrast from the supplied observations. The unit's required repair at `s07.md:152` explicitly calls for an untransmitted injury. | Replace the comparison with “Under identical care, young share their parents' color. None has the scar that one parent acquired as an adult.” Keep the inference for students to make. |
| `courses/biology/u07-5/repair.md:20` | FIRM | content | Row F says only that reproductive results differ. That allows long tongues to outperform short tongues in both settings. The key at `items.csv:708` requires recognizing equal output in short flowers. The figures appear in `d112.md:49`, but students following the written comparison independently or at home have no such figures on their assigned card. This breaks the evidence requirement in `u07-5.md:86`. | Print “Equal groups of long- and short-tongued parents leave 27 and 9 surviving young in deep flowers, respectively, and 12 and 12 in short flowers.” Leave the conclusion blank. |
| `docs/courses/biology/u07-5.md:87`; `courses/biology/u07-5/repair.md:21` | FIRM | key | The G repair repeats the complete comparison already solved in `s07-P103-2`, `items.csv:672`. Day 103 explicitly compares half with one fifth and keeps practice in the folder (`d103.md:32,38,114`). Day 112 restores earlier work. The student can reproduce the same shaded bars and answer without reconsidering the denominators. This is the specific repeated-number fault in `lessons.txt`, rule 61. | Retain the unit's required 5-of-10 versus 8-of-40 demonstration as a teacher example. Give the student a separate comparison, for example 11 of 20 versus 14 of 35, with blank equal bars. Ask which share is larger and why. Key 55% versus 40%. Update the card, section action, teacher directions and practice key together. |
| `courses/biology/u07-5/slip112b.md:13`; `docs/courses/biology/u07-5.md:62` | FIRM | key | `s07-X112b` asks why the population could change. A correct answer is “Call length is inherited, and long callers leave more offspring, so long calls could become more common.” The required steps at `items.csv:637` additionally demand competition and an explicit survival comparison. The stem does not ask students to account for both. The key can reject a correct explanation of the question as printed. | Preserve the intended four-factor explanation. Replace the final sentence with “Explain how the shortage, existing differences and the two outcomes together could change the population over generations.” Keep the existing scoring demand and synchronize the slip, section prompt and item stem. |
| `data/plans/biology/items.csv:631` | SOFT | key | The `s07-E5` model answer refers unconditionally to a real embryo series. Days 107 to 109 explicitly permit the invented Amber and Blue series, and `sources.csv:47,49` leaves the published figures awaiting verification. The scoring steps do accept the assigned records, so the alternative can still earn full credit. | Add the substitute answer already present in `s07-P107-1` to the retained model and sample. Explicitly accept the supplied developmental series, with its provenance and limits. |
| `courses/biology/u07-5/slip112c.md:13` | SOFT | content | The wording calls deep cups inherited but leaves the inheritance of shallow cups implicit. The key predicts transmission of the shallow form. A student who explicitly conditions that prediction on inheritance has made a sound qualification. | Begin “Cup depth is inherited. Deep-cupped plants leave more young in still air. Shallow-cupped plants leave more in wind.” Accept a correctly qualified prediction. |

**Counts:** 4 FIRM, 2 SOFT.

**Data fixes for the lead:** In `items.csv`, update `s07-P112-2` answer and sample for the new G comparison, retaining the D and F answers once their observations are printed. Update `s07-X112b` stem as above. Add the fallback to `s07-E5` answer and samples. Clarify `s07-X112c` stem. Preserve the item IDs, assessment points and error letters. Update the G example in `errors.csv` only if it is changed from the teacher demonstration to the new student task.

**For the layer above:** No reduction in the unit assessment or its scoring is needed. `s07.md:155` specifies the familiar G comparison. Keep it as the demonstration and distinguish it explicitly from the fresh student response.

**For the layers below:** Day 112's repeated partner comparison and fossil-response directions are reported below. Apply the card and slip corrections to both classroom and home routes.

**Checked / not checked:**

- Checked all seven assessment records, all four individual tickets, all eight repair rows, the three response practice items and the readiness map against their keys, wrong answers, prior teaching and available student evidence.
- Recomputed the distributions, medians, ranges, proportions and repeat mean. Checked the branching diagram, bar characters and scale, both continental band joins and the ridge position against the drawing code.
- Verified the original invented cases against `ledger.csv:1102-1113,1752` and `source-map.csv:27`. The numerical cases are constructed examples, not published observations.
- Checked the biological background against [National Academies, Evolution Resources](https://www.nationalacademies.org/evolution-resources), [Colosimo and colleagues, 2004](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020109), [Mutation](https://www.genome.gov/genetics-glossary/Mutation), [Crossing Over](https://www.genome.gov/genetics-glossary/Crossing-Over) and the [HS-LS4 evidence statements](https://www.nextgenscience.org/sites/default/files/HS%20LS4_Evidence%20Statements%20Jan%202015.pdf).
- Checked the map interpretation against [NOAA, Age of the Seafloor](https://sos.noaa.gov/catalog/datasets/age-of-the-seafloor/) and the indexed text of [USGS, Historical perspective](https://pubs.usgs.gov/gip/dynamic/historical.html). The direct USGS page and [published embryo figures](https://link.springer.com/article/10.1186/s12052-016-0062-y) were inaccessible. The latter remain a browser check. The invented substitute was inspected.
- The proposed misconceptions A, C, D, F, G and H are marked from memory in the course error register. No finding depends solely on a remembered scientific fact.
- Timing, general handoffs and mechanical gates were outside this reader's assignment.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

Read the complete section plan, all ten pieces, the unit plan, the relevant course rules and ledger rows, and the receiving pages. The assessment components and readiness handoff are substantially aligned. Three promises remain unfulfilled. The written repair for F lacks its evidence, the missing-work route loses an earlier required response, and the section provides no further repair for an unsuccessful individual ticket.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u07-5.md:136-138` | FIRM | handoff | `lessons.txt:26,80` requires another place for a student who misses the repair. `wrongs.csv:687-694` identifies A through H on the four individual tickets. The plan provides a cue during the attempt and an explanation afterward. Neither the plan nor `handbacks.csv:160-161` routes a remaining error to another attempt. Day 113 returns the slips but uses its ten-minute Launch exclusively for the maps (`d113.md:37,43-49`). | Record the unresolved letter after the individual response. Arrange a protected five-minute day 113 repair with a fresh parallel question for each assigned letter, one per student. Guide the largest group and give the others their own written correction and retry. Preserve the map response and provide the same repair on the short route. Update both section plans, both day pages and the handback ledger together. |
| `courses/biology/u07-5/repair.md:20` | FIRM | lost | The section promises a reproductive comparison in each habitat (`u07-5.md:86,134`). The card merely says to compare flowers with different results. The actual results, 27 versus 9 and 12 versus 12, appear only in `d112.md:49`. The assigned written group, other room and home learner cannot establish the tie required by `items.csv:708` from the card they receive. | Replace F's comparison with “Equal groups of long- and short-tongued parents leave 27 and 9 young in deep flowers, respectively. In short flowers each group leaves 12 young. Compare the two results.” Keep the claim and let students judge it. |
| `docs/courses/biology/u07-5.md:117` | FIRM | handoff | The missing wax route allows 15 minutes plus five. `u07-3.md:45,75`, `d104.md:95` and `d105.md:97` require a separate three-minute reasoned first claim **before** the beetle results, then the full 15-minute task, feedback and five-minute revision. `materials.csv:144` requires the first thoughts to be attached. A student missing all stages loses that original response. | Specify three supervised minutes for `s07-P104-5` before revealing any beetle results, 15 minutes for `s07-P105-1`, written feedback and five minutes for revision. Restore only missing stages. Carry the same sequence into `d111.md:85` and the opener's missing-work directions. |
| `courses/biology/u07-5/packet.md:39` | SOFT | content | `s07.md:80` and `scope-and-sequence.md:115,175` explicitly identify the supplied frequencies as gene-variant frequencies. The packet and matching item row shorten this to “a variant.” The association is present, but the distinction from the trait shares in item 4 is less explicit. | Write “A gene variant linked to inherited high ridges starts at 25%” in both the packet and the `s07-E3` stem. |
| `docs/courses/biology/u07-5.md:145` | SOFT | handoff | `s07.md:26` asks for unresolved questions to be revisited after each section. Section 7.4 closes the board before transfer (`u07-4.md:18`), but the final section never says what happens if entries still need evidence. | During the response explanation, have students connect their revised inference to any remaining relevant board question. State that closed entries need no further work. |

Counts: 3 FIRM, 2 SOFT.

Data fixes for the lead:

- `handbacks.csv:160`, retain the one-minute return and add the unresolved-letter route to its note. Add a second `112,113` row for the protected five-minute Biology repair, naming its actual receiving part once day 113 is replanned. Leave the separate `s07-R1` row intact.
- Add the fresh letter-specific retry prompts and keys to `items.csv`, with corresponding `wrongs.csv` rows. Preserve the existing ticket IDs and the distinction between Biology and readiness evidence.
- `items.csv:622`, change “A variant linked” to “A gene variant linked” in `s07-E3` if the wording clarification is adopted.

For the layer above: none. The unit's 40-minute response and ten-minute readiness allocation can stand. The additional Biology retry requires coordination with the receiving section.

For the layers below: Day 111 repeats the incomplete missing-wax sequence. Day 112 needs the written F comparison and the unresolved-ticket handoff described above. The separate day findings follow.

Checked / not checked:

- Checked all seven assessment components, four individual response versions, both map links, error letters, retained papers, scoring order, return dates, alternative routes and relevant material counts.
- Verified that all seven assessment stems, four response stems and the readiness stem match their respective printed pieces.
- Both verbose day-shape reports returned no finding naming this section. The structural frame check reported zero failures.
- The ordinary lesson check stopped because the sandbox has no writable temporary directory. Its text-only rerun reported zero failures for all ten pieces. Printed page fit was not checked.
- This read covers promises and handoffs. Independent timing and blind question solving belong to the other readers. No outside factual claim or memory-derived evidence was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:7.5": {"courses/biology/u07-5/flags.md": "ba1eb33a1cbe24c7", "courses/biology/u07-5/grid.md": "1dd0c6963d88d96c", "courses/biology/u07-5/maps.md": "26636fa177e1035e", "courses/biology/u07-5/opener.md": "92a597c2f4408503", "courses/biology/u07-5/packet.md": "ea9be87fbe8691e8", "courses/biology/u07-5/repair.md": "1e21d1fb6e75f37c", "courses/biology/u07-5/slip112a.md": "2b4e5d423d51c9a4", "courses/biology/u07-5/slip112b.md": "8240f1a269f5aa7c", "courses/biology/u07-5/slip112c.md": "48b55219cca51b7c", "courses/biology/u07-5/slip112d.md": "72f1104756955edc", "docs/courses/biology/u07-5.md": "5072f60470ca9c6a"}} -->
