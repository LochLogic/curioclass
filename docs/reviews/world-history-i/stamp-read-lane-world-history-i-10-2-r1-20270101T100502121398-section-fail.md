STATUS: FAIL
Line: section world-history-i 10.2

## Reader: clock (its own verdict: fail)

I read the section plan, opener, all three source sheets, the unit plan, applicable course rules and supporting records. I walked the classroom routines for one teacher and 30 students. The section needs two timing corrections before the final read. Both affect all three days, including their 45-minute versions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/world-history-i/u10-2.md:56,69,91,113 | FIRM | timing | The plan says no cutting is needed. All three days specify `exit: half`. LESSON-DAY.md:22 and scripts/lesson.py:2727 establish that these print two to a sheet. Fifteen sheets must become 30 separate slips. The nine preparation minutes already contain four for copying, two for folding and three for distribution. Using day 139's one-minute batch cut gives 240 + 60 + 120 + 180 = 600 seconds against 540 available. | Restore the teacher's paper cutter and one minute to cut 15 sheets in batches before folding. Set `prep_min: 10` on all three plan blocks and day pages. Update the preparation paragraph, materials and print lines accordingly. |
| courses/world-history-i/u10-2/opener.md:14 | FIRM | timing | The opener allocates four minutes to answering and one to filing. Every day also requires covering models, closing sources and folders, clearing desks and opening slips first. Day 139:68 budgets 15 seconds for that same transition. The total is 15 + 240 + 60 = 315 seconds against 300. Dropping Partners leaves this overrun intact. | Use day 139's arrangement on the opener and all three days. Allow 15 seconds to close and uncover, 240 to answer and 45 to pass folded slips to row ends and collect stacks in the closed tray. |
| docs/courses/world-history-i/u10-2.md:60 and courses/world-history-i/u10-2/opener.md:12 | SOFT | one-adult | Six speakers at 45 seconds take 270 seconds. The common check on each day takes the remaining 30. This can work if the teacher can hear the three adjacent pairs from one position and the final check belongs to annotation. There is no spare time for changing position or recording observations separately. | Preselect the neighboring pairs and mark their names before class. Allow 40 seconds per speaker, 30 seconds across the three pairs for changing attention and recording, and 30 seconds for the common check. Include verification in annotation. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead: In `data/plans/world-history-i/materials.csv:343`, change the last sentence of `Classroom masters.note` to “For copies on days 138 to 142, supply a copier and the teacher's paper cutter.” Keep the existing room quantity. The preparation minutes belong in the plan and day headers.

For the layer above: none.

For the layers below: Carry both section corrections through days 140 to 142. The days report identifies additional scan timing and materials issues.

Checked / not checked:

- Checked preparation, hand-backs, repair branches, independent work, partner rotation, collection and marking against the section instructions.
- Checked the 50-minute and 45-minute routes. The shortened year leaves these three days intact. There is no once-a-week route.
- Confirmed the generated half-sheet arrangement from the print code and the existing day 139 preparation and collection instructions.
- Timing estimates are planning estimates, untested in a classroom. No outside facts or memory-derived evidence were needed.
- Mechanical gates, question quality and curricular hand-offs were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: fail)

I read the section plan, opener, three source sheets, unit plan and relevant course and assessment records. The historical comparisons are broadly sound. Five FIRM findings remain. The day 141 exit can earn full credit without correcting the museum’s claim, the independent assignments reuse modeled cases, and the last source sheet lacks evidence needed for all four requested ratings.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-i/u10-2.md:30-34` | FIRM | key | E141 promises to repair the museum’s false inference. The question asks how to assess Peter and Catherine, and the credit instruction requires two Russian examples and an English constraint. A student can supply those three facts without deciding whether opening the school proves constitutional monarchy. `s10.md:68,159` explicitly requires correcting the account. | Ask “Is the guide’s conclusion justified? Use one change under Peter, one under Catherine and one specific English limit to explain your correction.” Require the correction and its reasoning in the second scoring element. |
| `docs/courses/world-history-i/u10-2.md:76-78` | FIRM | key | Teach explains exactly why Zhou loses recognition. Together then asks students to identify that reason. The independent chart repeats the modeled Mencius case and Louis’s already explained claim. `lessons.txt:58,60` requires a different case for independent work. `sources-140.md:12` also supplies the entire keyed answer to P140-3. | Model sourcing with the earlier parliamentary grant. Give Together a distinct argument about worthy conduct. Reserve Mencius on Zhou and the palace history for individual interpretation. Replace P140-3 with a question requiring an inference from the guided argument. Preserve the two historical accounts in P140-4. |
| `docs/courses/world-history-i/u10-2.md:98-100` | FIRM | key | The teacher models Peter’s navy, explains Catherine’s retained authority and gives both English restraints. Together supplies the safety proposal and forced service. P141-4 then calls for those same cases and conclusions. Covering the model leaves its answers in the source summaries. This breaks `lessons.txt:60`. | Model the distinction using a separate invented reform and required approval. Teach the historical vocabulary. Reserve the specific naval reform, legislative outcome and English legal evidence for students to chart, with a different guided proposal before independent work. |
| `courses/world-history-i/u10-2/sources-142.md:10-22` | FIRM | content | `u10-2.md:122` and `items.csv:1189` require four evidence-based ratings of promises against treatment and a claimed basis of rule for each. The Louis entry gives a divine claim and persecution without a stated obligation to test. The English entry gives institutional powers without stating the basis of legitimate rule. The Russian entry gives a proposal and retained authority without explaining its justification. The sample answer supplies no four ratings. The preceding model already pairs the first two rulers with their treatment (`u10-2.md:120`). | Supply four distinct, sourced criteria for judging rule alongside evidence of conduct. For Louis, include his undertaking to defend Catholicism and his treatment of Protestants. For England, identify lawful constraints and parliamentary consent. For Catherine, distinguish her stated legislative aim from her retained authority. Preserve the assessment reserve. Model the rating on a separate case. Give four explicit sample ratings with evidence and accept other supported ratings. |
| `courses/world-history-i/u10-2/sources-141.md:16` | FIRM | content | The paragraph attributes the later parliamentary tax-grant rule to the National Archives Magna Carta account. That account supports limits on treatment of free people. It does not establish the later parliamentary taxation provision. The matching source row, `U10-law`, omits day 141. This breaks `lessons.txt:13` under “Facts and people.” | Separate the charter summary from the later rule. Attribute the latter to the English Bill of Rights of 1689 and add day 141 to `U10-law`. Retain the constitutional-monarchy definition as a teaching gloss. |

Counts: 5 FIRM, 0 SOFT.

**Data fixes for the lead:**

- `sources.csv:735`, `U10-law` — set `days` to `138 139 140 141 142 149 150`.
- `items.csv:1099`, `s10-X141` — replace `stem` as above. Set `steps` to `Needed for has it: distinct reforms under Peter and Catherine | correction of the school claim using a specific binding English limit`. Align `wrongs.csv:1084` with those criteria.
- `items.csv:1178-1179,1184,1189` — align stems, answers, required steps and samples with the distinct guided and independent cases above. For `s10-P142-4`, require four ratings justified by treatment evidence and claimed grounds for rule, followed by the two institutional judgments and their explanation. Align `wrongs.csv:1166-1167,1172,1177` accordingly.
- Register the replacement source selections and cases in `sources.csv` and `ledger.csv` when chosen.

**For the layer above:** none. The unit plan permits the corrections while preserving the historical comparisons and reserved assessment selections.

**For the layers below:** The additional day-level findings appear in the days report. The five findings above also affect the corresponding day pages and should be corrected there in the same round.

**Checked / not checked:**

- Read all four section pieces, the full section and unit plans, relevant course rules, earlier teaching, and the applicable data rows. Checked questions, answer exposure, source support and keys. Mechanical checks, timing and hand-offs were excluded by the narrowed assignment.
- Verified `U10-men` against [Mencius in the Internet Encyclopedia of Philosophy](https://iep.utm.edu/mencius/) and [Legge’s translation, chapter II](https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_2/The_Works_of_Mencius/chapter02). Verified `U10-louis` against the [Palace of Versailles account](https://www.chateauversailles.fr/decouvrir/histoire/grands-personnages/louis-xiv).
- Verified `U10-charter`, `U10-law` and `U10-vote` against [Magna Carta](https://www.archives.gov/exhibits/featured-documents/magna-carta), the [English Bill of Rights](https://avalon.law.yale.edu/17th_century/england.asp) and the [House of Commons franchise history](https://researchbriefings.files.parliament.uk/documents/RP13-14/RP13-14.pdf).
- Verified `U10-cat` and `U10-sal` against [Catherine’s Instruction](https://sourcebooks.web.fordham.edu/mod/18catherine.asp) and [Brooks, The Enlightenment](https://pressbooks.nvcc.edu/wcchv2/chapter/volume-2-chapter-11-the-enlightenment/).
- Browser check needed for the exact passages in [Russia, A Country Study](https://tile.loc.gov/storage-services/master/frd/frdcstdy/ru/russiacountrystu00curt/russiacountrystu00curt.pdf) and the full [Rankin and Weise textbook](https://dc.etsu.edu/etsu-oer/13/). The PDF requests were inaccessible. Independently corroborated the relevant claims with [Legislative Commission of 1767–1768](https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/legislative-commission-1767-1768) and [Brooks, The Society of Orders](https://pressbooks.nvcc.edu/wcchv2/chapter/volume-2-chapter-12-the-society-of-orders/).
- No historical finding rests on memory. The plan identifies its anticipated errors as memory-based.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, opener and three source sheets against the unit plan, course requirements, relevant CSV rows and neighboring handoffs. The three daily goals and their assessment sequence are preserved. Six FIRM findings remain in the arrangements for repairs, materials, source attribution and classroom routines. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u10-2.md:44-50,60`; `lessons.txt`, rule 44 | FIRM | handoff | The plan assigns first repairs for E140 C/A, E141 D and E142 A/D. It gives the independent-work group to yesterday's not yet writers. A writer marked nearly who misses the opening repair again has no designated second attempt. The general evidence scan does not assign another attempt on that error. | Reserve the first five minutes of On your own on 141, 142 and 143 for writers still missing the repaired distinction, including nearly writers. Give each one fresh, error-specific practice within the existing task. On 141 distinguish conduct from entitlement and a complaint from electoral authority. On 142 test whether reform creates a binding constraint. On 143 distinguish access to discussion from control of the result. Record the recheck. |
| `opener.md:14`; `u10-2.md:44`; `s10.md:61` | FIRM | handoff | The opener says to repair with everyone above ten misses. The plans require more than a third of the class. In a class of 24, nine misses require class repair under the plans and individual coaching under the opener. | Replace “Above ten” with “If more than a third of the class are nearly or not yet.” Keep the individual branch. |
| `u10-2.md:56,69,91,113`; `LESSON-DAY.md:22`; `scripts/lesson.py:2724-2727` | FIRM | lost | The plan promises 30 individual folded slips with no cutting. The specified half-sheet output prints two tickets together. Fifteen printed sheets yield 30 individual slips only after separation. The nine-minute preparation allowance contains copying, folding and distribution only. | Follow the existing section 10.1 preparation routine in `u10-1.md:49`. Copy 15 paired ticket sheets, allow one minute for the teacher to cut them in batches, then fold and distribute. Set all three preparation fields to 10 and carry the cutter into the materials and day instructions. |
| `sources-140.md:12`; `u10-2.md:148`; `s10.md:111,224`; `sources.csv:738` | FIRM | lost | The unit explicitly requires the Legge citation for Mencius 1B.8. The section repeats that requirement. The supplied summary and source register credit only the encyclopedia discussion. The required passage is available and discusses the loss of sovereign standing. | Cite [Mencius 1B.8, James Legge translation](https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_2/The_Works_of_Mencius/chapter02) on the summary and day credit. Retain the [Internet Encyclopedia of Philosophy](https://iep.utm.edu/mencius/) for the explanatory background. Register the primary source separately. |
| `opener.md:12`; `u10-2.md:60` | FIRM | other | The opener assigns 45 seconds to each pair. The section plan and all three days assign 45 seconds to each speaker. Three pairs receive 135 seconds under one instruction and 270 seconds under the other. The teacher would run different exchanges. | Change the opener to “Hear three neighboring pairs in succession. Give each speaker 45 seconds. Rotate six names.” Preserve the written exchange and private pass. |
| `sources-140.md:10-14`; `sources-141.md:10-16`; `sources-142.md:10-16`; `LESSON-DAY.md:441-445` | FIRM | lost | The social studies day specification requires a rights line under each primary source. The sheets give attribution and a general credit header, but no source-level rights lines. The blank-sheet renderer supplies only the general footer. | Add a brief rights line beneath each primary-source summary, using its registered rights and distinguishing the original summary from the underlying source. Include the Legge attribution when corrected. |
| `u10-2.md:24,36`; `items.csv:1098,1100` | SOFT | other | The generated E140 and E142 stems start with “Made up.” The plan's quoted questions omit that label, although their surrounding directions identify the cases as invented. The substantive questions agree. | Include “Made up.” in both quoted stems in the section plan so the printed copies agree verbatim. |

**Counts: 6 FIRM, 1 SOFT.**

**Data fixes for the lead**

- `sources.csv` — add `U10-legge`, kind `translation`, title `Mencius, Liang Hui Wang II, 1B.8`, author `Mencius, translated by James Legge`, date `1861`, citation `The Chinese Classics, volume 2, The Works of Mencius, 1B.8`, [unit URL](https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_2/The_Works_of_Mencius/chapter02), rights `public domain. Original factual summary.`, difficulty `Grade 9 with glosses`, purpose `Conduct and conditional legitimacy`, days `140 142`, use `teach`, status `checked: 2027-01-01`. Retain `U10-men`.
- `materials.csv:343` — extend the copier and teacher's paper cutter provision through day 142.
- Preserve `handbacks.csv:343-346`. The second attempts belong within the receiving days' existing independent work.

**For the layer above:** none.

**For the layers below:** Restore the planned classroom questions, printed sentence frames, home source materials, no-copier exit delivery, final comparison check and returned-slip inventory identified in the days report. Carry the section corrections through the corresponding day instructions, including the receiving repair on 143.

**Checked / not checked**

- Read `lessons.txt` first, then the section, all four pieces, unit plan, relevant course rules, ledgers and neighboring handoffs.
- Checked the three assessment promises against the A2 component rows and the separation of Catherine's teaching and reserved selections.
- Both verbose day-shape reports returned no fault for section 10.2 or days 140 to 142.
- The full lesson check encountered a sandbox temporary-directory error. The course-specific check with browser printing disabled returned zero failures for all four pieces and three days. The full text-only retry had not finished. The frame check returned zero failures.
- Verified the two Mencius references linked above. Other historical claims were checked for agreement between assigned pages and records, without a separate historical fact review. The anticipated errors remain the plan's memory-based estimates.
- Did not inspect rendered pages, conduct an independent timing study or blind-solve the questions.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:10.2": {"courses/world-history-i/u10-2/opener.md": "9750da16f53819ba", "courses/world-history-i/u10-2/sources-140.md": "2e0b06d36162e24c", "courses/world-history-i/u10-2/sources-141.md": "ba70ced3e8d48349", "courses/world-history-i/u10-2/sources-142.md": "22119d8dff5bc5a1", "docs/courses/world-history-i/u10-2.md": "4860950ad080b6dc"}} -->
