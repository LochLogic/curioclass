STATUS: FAIL
Line: section world-history-i 6.4

## Reader: clock (its own verdict: fail)

I read the section plan, all nine non-day pieces, the unit plan, the relevant course rules and data rows, and the two assigned days. For one adult and 30 students, the written feedback schedule, competing repair assignments and shortened response schedule need correction before final read. The copy-failure route also lacks a workable way to supply private papers.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-4.md:107`, `feedback.md:20-27` | FIRM | timing | The teacher must judge six written details per writer in 15 minutes. Even at five seconds per detail, 30 × 6 × 5 = 900 seconds, the entire block. There is no time to move between desks, mark the judgments or fold and return the forms. Day 87 line 48 explicitly assigns all 30 seconds to the six choices. The short path retains this workload. | Give each evidence detail a short reference code beside the supporting note. Have students position and fold their own sheets. Budget four seconds per coded choice including its tick or circle and six seconds per writer for movement and return. That gives 30 × (6 × 4 + 6) = 900 seconds. Preserve all six judgments and the private feedback period. |
| `u06-4.md:74-89,140`, `opener.md:14` | FIRM | one-adult | Every common miss goes to everyone first, each move takes five minutes, and the teacher must guide the largest group and two others. Consider 11 students with E and 11 with H, both in Plague and maps, with the other eight spread across the remaining groups. Checking a mortality denominator and rejecting false accusations require different moves. Even counting both whole-class moves as the largest group's visit, two minutes settling + 10 minutes common repair + 10 minutes visiting two other groups = 22 minutes against 17. The extra practice disappears on the short path. | Make each whole-class move consume one of the three rounds. With two common moves, use round three for the largest remaining need. Give all other groups the written pair routine for that round. State explicitly how many individual group visits remain after each common move. Apply the same rule on day 89. |
| `u06-4.md:136,140-144` | FIRM | timing | The five minutes marked first to drop are part of the unit's required 25 minutes of repair. The full allocation is 17 + 5 + 3 = 25. Dropping additional practice leaves 17 + 3 = 20. The shortened day totals 45 minutes, but `s06.md:154` requires 5 + 25 + 10 + 10 = 50, and `scope-and-sequence.md:189` keeps respond days whole. | Protect the full respond period. If five minutes are lost, schedule the missing five-minute repair round in a named supervised slot before independent revision. Replace the instruction to omit it outright in both the section plan and day 89. |
| `opener.md:14`, `u06-4.md:26,94,168` | FIRM | other | The copy-failure route supplies spoken notes and copied spatial lists. It does not supply the 30 private six-box feedback forms, differentiated fresh retry records or assigned unseen slips. Reading the different retry records and slips aloud to everyone cannot preserve the required individual assignments. The 15-minute feedback walk already has no spare preparation time. | Prepare a reserve set before the section starts. Include 30 feedback forms, 30 copies of each possible retry version with the appropriate strips concealed, and 30 copies of each potential exit version. Store them privately. Add the preparation time and reserve quantities to the opener and materials rows. |
| `u06-4.md:125-126` | SOFT | timing | The seven assessment allocations total exactly 45 minutes. Closing and collecting 30 booklets must therefore use the beginning of Clean-up. The current wording leaves the boundary uncertain, particularly when the provisional sort is omitted. | Say that pens go down at minute 45, collection by row takes the first 30 seconds of Clean-up, and the remaining 4½ minutes are for the provisional sort. Retain collection when the sort is dropped. |

Counts: 4 FIRM, 1 SOFT

Data fixes for the lead: In `materials.csv`, extend the notes for `Unit 6 feedback`, `Unit 6 retry`, `Unit 6 retry-maps` and `Unit 6 half slips` to specify the section 6.4 reserve quantities, preparation time and private storage. Keep the six feedback criteria and the existing assessment allocations.

For the layer above: `s06.md:86` fixes 15 minutes for 30 six-choice checks. Retain that allocation only with a markable evidence-reference format that accommodates movement and marking. If six written details must be read in full, increase the circulation allowance. The current minimum reading time alone is 900 seconds. The unit's response allocation at line 154 and the scope's protected respond day should stand.

For the layers below: Day 87 needs a workable comparison scan and a genuine shortened schedule. Day 89 needs realistic individual scan times and the repair-round correction above. Both days need the materials corrections listed below.

Checked / not checked:

- Checked all three section-plan schedules, the day 87 and 89 classroom and home routes, repairs, individual checks, returns, preparation and marking arithmetic.
- Checked the supplied pieces and relevant materials, item, error and hand-back rows. The day 88 booklet is assigned to the later CHECKS job under `scripts/codex_lane.py:2504-2505`. Its finished paper could not be inspected.
- Ran the read-only course shape query. Mechanical reports, question validity, historical verification and broader hand-off review were outside this reader's assignment.
- No outside sources or remembered historical claims were used. Timing judgments use the brief's stated checking rates and the printed allocations.
- No unsafe classroom action found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all nine non-day pieces, the unit plan, the relevant course rules and the associated question, answer, error and source rows. The section needs another round before final reading. Several questions allow students to reproduce the required answer, one assessment criterion exceeds its prompt, and the commercial connection on the sack maps needs correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/world-history-i/u06-4/sack.md:10–18` | FIRM | content | The legend defines a line as commercial contact. The Venice–Constantinople line disappears after 1204. This represents the disappearance of contact as a documented change, although `s06.md:94` permits only an inference about disruption. Venice actually gained commercial advantages after the conquest. See [Venetian navigation to the Black Sea](https://www.cambridge.org/core/books/abs/sea-in-history-the-medieval-world/venetian-navigation-to-the-black-sea-areas-13th15th-centuries/FF9F276883A8A16B87CB3EE9FCEECC01). | Keep the commercial connection on both maps. Define the line as a documented commercial relationship without a measure of traffic. Let students infer possible disruption from the sack evidence. |
| `docs/courses/world-history-i/u06-4.md:52` | FIRM | key | A5 asks for two interacting influences in each account, then requires a particular court and family combination for Anna and three specified influences for Equiano. The unit's A5 at `s06.md:82,104` permits supported combinations. A student could explain how Anna's family loyalty and retrospective writing reinforce an idealized recollection, with evidence and a limit, yet miss the mandatory court factor. | Retain the unit's requirement of two interacting influences per account, a supporting detail, comparison across eras and a limit per account. Make the specified combinations examples. Accept other supported interactions explicitly in the scoring criteria. |
| `courses/world-history-i/u06-4/retry.md:14` | FIRM | key | `s06-P89-7` requires the limits on both permissions. The strip prints both limits outright, including the judge's refusal and the traders' inability to vote. It also never says what the petition requests, although the answer assumes release. | Specify a petition for release. Give an invented petition receipt and a separate shop lease, with an independent rule about eligibility to vote. Ask whether each document establishes the claimed change of status and why. Require reasoning from the records. |
| `courses/world-history-i/u06-4/retry.md:16` | FIRM | key | The entire required contrast for `s06-P89-8` is printed immediately before the question. Negotiated surrender and the lost opportunity for plunder are precisely the two elements required by `items.csv:692`. | Give the [campaign chronology's](https://piccionep.people.charleston.edu/graphics/crusadeschronology.htm) evidence of a negotiated surrender without plunder and subsequent distrust. Ask why recovering the city could damage cooperation between allies. Require a connection between the settlement, competing interests and distrust. |
| `courses/world-history-i/u06-4/retry-maps.md:28–30` | FIRM | key | The agency strip supplies the corrected link accepted by `s06-P89-9` almost verbatim. A student assigned error H can copy the statement identifying the attackers' choice and false charges. The same correction was taught in `d085.md:43,116–118` and is rehearsed again in `d089.md:43`. This defeats the unseen independent repair required at `u06-4.md:64–66`. | Use the contrasting actions in the [Strasbourg account in chapter 16](https://openstax.org/books/world-history-volume-1/pages/16-3-the-black-death-from-east-to-west). Some officials tried to protect Jewish residents, while a mob attacked them on false accusations. Ask how the difference in actions tests an explanation that treats violence as inevitable. Require the comparison and inference while keeping the accusation explicitly false. |
| `docs/courses/world-history-i/u06-4.md:28` | FIRM | key | The instruction to print E87 omits the explicit request for a causal limit in `s06.md:68` and `items.csv:620`. It also requires an explanation of why the changes mattered that the printed question does not expressly request. | End the printed question with “Explain why one of these changes mattered and give one limit on what the evidence establishes about cause.” Use the same demand in the item and scoring criteria. |
| `courses/world-history-i/u06-4/evidence.md:10–12` | SOFT | content | S1 credits Trigger where the section's prescribed panel at `u06-4.md:36` credits Smith. The [comparative data appendix](https://eml.berkeley.edu/~groland/pubs/JCE2020DATA.pdf#page=310) attributes the household labor statement to Smith and the debt, redemption and free-born children evidence to Trigger. The combined summary obscures that distinction. | Credit both Smith and Trigger. Attach the household labor evidence to Smith and distinguish it from Trigger's account of debt bondage, redemption and children. |
| `docs/courses/world-history-i/u06-4.md:64` | SOFT | key | The example for error G and its wrong answer concern a movement order. The actual retry gives a restriction and reported departures, without an order to leave. | Use “A travel restriction proves everyone left” as the wrong example. Contrast restrictions with reported departures and a missing measure of their duration. |

Counts: 6 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv`, `s06-A5`, `steps` — Require two supported interacting influences per account, a detail and limit per account, and comparison across eras. Move particular combinations into examples.
- `items.csv`, `s06-X87`, `stem` and `steps` — Add the explicit importance judgment and retain the causal limit. Align `answer` and `samples` with both.
- `items.csv`, `s06-P89-7`, `s06-P89-8` and `s06-P89-9` — Revise the corresponding stems, answers, required steps and samples to match the independent reasoning described above. For `s06-P89-9`, preserve the other assigned criteria and replace only the agency example.
- `wrongs.csv`, `s06-P89-9` — Replace the supposed departure order with the travel restriction example and revise its note accordingly.
- `sources.csv` — Add a day 88 reserved reference for Venetian commercial access after 1204 using the linked Cambridge chapter. Add day 88 to `U6-descent` for the Smith attribution. Extend `U6-pla`'s evidence description to include the contrasting actions at Strasbourg.

For the layer above: none. The unit's requirements can be met with the corrections above.

For the layers below: Day 87's partner prompt and day 89's opening, differentiated revision and final review questions have additional faults detailed below. Carry the corrected retry strips and map into every student copy.

Checked / not checked:

- Checked all section pieces, including the three schematic map pairs, the assessment evidence panels, the withheld anchors and the independently assigned retry strips.
- Compared A1 through A7 with the unit's requirements and the corresponding answer and wrong-answer rows. Day 88's lesson page was outside this assignment.
- Verified relevant passages in [Anna Komnene](https://sourcebooks.web.fordham.edu/source/annacom1.asp), [Equiano](https://history.hanover.edu/courses/excerpts/eureq.html), [Choniates](https://web.mit.edu/aorlando/www/ChurchHistory/Church%20History%20Readings/Nicetas%20Choniates%20-%20The%20Sack%20of%20Constantinople.pdf), the [English labor law](https://avalon.law.yale.edu/medieval/statlab.asp), the [Central Asian study account](https://www.mpg.de/18778852/origins-of-the-black-death-identified) and [Slavin's London evidence](https://academic.oup.com/past/article/256/1/325/6658530).
- The register's [Schiel chapter](https://link.springer.com/chapter/10.1007/978-3-031-13260-5_10) remains a browser check for the full passage. Its [author's publication record](https://ucrisportal.univie.ac.at/en/publications/slavery-in-the-western-mediterranean/) confirms its subject. The [Hayes passage](https://history.rutgers.edu/files/198/1992/14/Michael-VIII-Palaiologus-and-the-Loss-of-Byzantine-Asia-Hayes-1992.pdf#page=25) was available through indexed text.
- Mechanical checks, minutes, engine compliance and hand-offs were assigned to the other readers. No unsafe question found. No historical finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine non-day pieces, unit 6, the relevant course rules and ledger rows, and the adjoining hand-offs. The section preserves the two catastrophe judgments and the distinction between practice and assessment. It needs a fix round before final reading. The principal faults concern missing repair routes, retry evidence that does not address the assigned error, and assessment records that identify the wrong skills.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-4.md:74,139-142 | FIRM | handoff | The plan promises to include held E87 errors in day 89 repair. `wrongs.csv:520-523` identifies G and L separately. The three rounds develop one priority, and `handbacks.csv:194-195` assigns only the return and priority selection. A student with both G and L, or either alongside a different assessment priority, has no guaranteed separate repair for each held error. | Give G and L distinct five-minute rounds when indicated. Use one to distinguish mapped position from evidence of movement and one to separate the three consequences. Reserve the remaining round for the assessment priority. Specify the corresponding second tries and record the routes in handbacks.csv. |
| u06-4.md:68-70,144,150 | FIRM | handoff | E89 can reveal B or E, but the section ends with recording the error and returning the folder. `handbacks.csv:196` allows zero minutes before day 90. Neither the section nor the subsequent schedule assigns corrective work or a second try. This breaks `s06.md:52` and the repair requirement in `lessons.txt:44`. | Preserve the uninterrupted mid-year assessment. Assign a named supervised follow-up outside its sitting, with distinct campaign and registration cases for B and E and a second case for anyone still missing the distinction. Record the day, minutes and recipient in handbacks.csv and the receiving instructions. |
| retry.md:10-16; retry-maps.md:24-30 | FIRM | handoff | `u06-4.md:64-66,80,83,90,142` promises parallel evidence for the original criterion. The rights strip contains no inheritance or ancestry evidence for C or M. The plague pair contains no wage decision or competing labor mechanism for F. A student assigned one of those weaknesses cannot correct it from the supplied fresh evidence with original answers covered. | Add distinct assigned strips for contrasting inheritance rules, changed legal status versus descent, and a labor shortage with a contingent wage decision. Identify each strip by criterion, supply matching item and wrong-answer rows, and retain the independent change explanation. |
| review.md:12-22 | FIRM | handoff | `u06-4.md:78-90,140` promises that the fourth group can follow the written repair moves. The master gives only a permission contrast for the rights group and a change-of-condition and blame task for plague and maps. It supplies no written route for C, M, I, E, G or L. Those students may be in the group the teacher never visits. | Put the letter-specific directions from the section's error table on the master. Identify the earlier record to consult and the second detail to test for each letter. Direct the teacher to display or distribute the assigned directions before the rounds. |
| evidence.md:8-12; u06-4.md:34-38,172 | FIRM | lost | `s06.md:90,190` requires Smith and a Nahua study for day 88. The section's proposed S1 names Smith, while the actual S1 substitutes Trigger and contains no Nahua attribution or testimony. `sources.csv:462-464,493` confirms that the records are distinct. | Restore Smith's attribution for debt and birth, retain Trigger where his comparison is used, and include a short attributed Nahua merchant detail with its source context. Reconcile the S1 text in the plan and evidence piece within the booklet allowance. |
| u06-4.md:56-58; items.csv:627 | FIRM | lost | `s06.md:83,105` requires a **branched** causal chain. The actual A6 prompt asks for direct and indirect links but never requires branching. Its own key requires an indirect branch. A linear diagram can follow the printed direction while missing the required structure. | Change the shared A6 direction to “Draw a branching diagram with direct and indirect links. Mark evidence and possibilities, and defend which effect might last.” Keep the two interacting causes and three effects in the opening question. |
| items.csv:622-630 | FIRM | handoff | The skill assignments for A1 through A7 and both E89 versions contradict the progression's ownership of these standards. For example, A1 is attributed to plague and the campaign exit to plague. `scripts/lesson.py:2593-2605,2656` prints these assignments for teachers to use as evidence of IEP progress. | Correct the nine skill cells as specified below. Preserve item IDs, standards and scoring criteria. |
| u06-4.md:122-126,136-142 | FIRM | lost | `scope-and-sequence.md:189` keeps assessment and respond days whole. `s06.md:74,154` requires the five-minute provisional sort and 25 minutes of repair. The section permits dropping the sort and five-minute additional practice. The latter leaves 17 + 3 = 20 repair minutes instead of 25. | Protect the complete two 50-minute days on the shorter calendar. Replace the optional omissions with a named continuation for any interrupted sort or rehearsal. Bring the day 89 shorter instructions into agreement. |
| u06-4.md:28; items.csv:620 | SOFT | other | The printed E87 stem ends with “Include one causal limit.” The section's quoted version omits that sentence, although its explanation recognizes the limit. | Append the sentence to the section's quoted E87 stem. |
| u06-4.md:40,48,52,60 | SOFT | other | Several assessment prompts are quoted in slightly different forms from the registered stems. The registered A7 wording additionally makes the saved plague evidence explicit. | Use the registered A2, A4, A5 and A7 stems verbatim wherever the plan presents printable wording. Keep the surrounding teaching and scoring notes separate. |
| u06-4.md:130; handbacks.csv:193 | SOFT | handoff | The revised plague judgment is carried into A7 through a zero-minute `Clean-up` entry. `data/plans/README.md:102` provides `assessment` for this purpose. The current label obscures the distinction between scoring and returning work. | Change the row's `where` to `assessment` and retain zero classroom minutes and the instruction to count the evidence once. |

Counts: 8 FIRM, 3 SOFT

**Data fixes for the lead**

- `items.csv`, column `skill`, using `data/progressions/social-studies.csv:227-229`:

| Item IDs | Correct skill |
|---|---|
| `s06-A1` | `wh1-slavery-across-world` |
| `s06-A2`, `s06-A3`, `s06-A5`, `s06-X89` | `wh1-mediterranean-encounters` |
| `s06-A4`, `s06-A6`, `s06-A7`, `s06-X89b` | `wh1-black-death` |

- `items.csv:627`, revise the A6 stem as above. Preserve its existing branched criterion.
- `sources.csv:493`, change `U6-descent.days` from `81 82` to `81 82 88` when Smith is restored to S1. Retain `U6-nahua`, `U6-folio` and `U6-rights` on day 88.
- `handbacks.csv:193`, change `where` from `Clean-up` to `assessment`.
- Retain the shared paper return in `handbacks.csv:194-195`. Add separate `87,89,s06-X87,Groups,5,G` and `87,89,s06-X87,Groups,5,L` repair rows with the distinct moves above. Identify the corresponding retry in each note.
- Retain the pre-assessment return in `handbacks.csv:196`. Add separate B and E follow-up and retry rows once their supervised receiving slot is set.
- Add the new criterion-specific retry prompts, look-fors and wrong examples to `items.csv` and `wrongs.csv`. Update the `Unit 6 retry` and `Unit 6 retry-maps` materials notes to identify the additional variants.

**For the layer above**

- `s06.md:52,154` and `scope-and-sequence.md:96` need an explicit exception to the next-day repair rule for the last respond-day exit. Specify the supervised day and minutes for E89 repair and retry without using the mid-year assessment sitting. The current course schedule names assessment days 90 through 92 and a response to that assessment on day 93, with no reserved unit 6 repair.
- The existing 45-minute teaching-day requirement and the protected day 87 allocations also need reconciliation. See the days report.

**For the layers below**

- Day 87 needs a complete shorter path and a usable individual timeline extension.
- Day 89 needs the correct home retry materials and consistent earlier-sheet and review-master records. Carry the section-level repair and short-path fixes through to the day without counting them again.

**Checked / not checked**

- Checked all nine section pieces, all seven assessment rows, the revised claim, both daily exits, the A through M error register, held papers, retry variants and adjoining section promises.
- Checked the named engine shape and both verbose shape reports. Neither report identified section 6.4 or either requested day.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check world-history-i` returned zero failures. Direct read-only `check_piece` checks returned no failures for all nine pieces.
- Day 88 has no day file in this checkout. Its promises were checked against the unit plan, section plan, pieces and data. Its eventual classroom delivery remains unverified.
- The source register still marks [Schiel](https://link.springer.com/chapter/10.1007/978-3-031-13260-5_10) and [Slavin](https://academic.oup.com/past/article/256/1/325/6658530) for browser checking. I checked source assignments and attributions within the repository. Independent historical verification and blind solving belong to the other reads. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:6.4": {"courses/world-history-i/u06-4/anchors.md": "1fbea6e0308630a1", "courses/world-history-i/u06-4/comparison.md": "a0ea4e55a0a1bf42", "courses/world-history-i/u06-4/evidence.md": "f0e34945a0df38de", "courses/world-history-i/u06-4/feedback.md": "0526832d8ee54be3", "courses/world-history-i/u06-4/opener.md": "182fa3eb978bd9d2", "courses/world-history-i/u06-4/retry-maps.md": "ec1c47826536da96", "courses/world-history-i/u06-4/retry.md": "5b668f877e5927aa", "courses/world-history-i/u06-4/review.md": "6c640ec5b41fd602", "courses/world-history-i/u06-4/sack.md": "2cbcaf62875a6450", "docs/courses/world-history-i/u06-4.md": "84c73e293374672d"}} -->
