STATUS: FAIL
Line: section world-history-i 8.3

## Reader: clock (its own verdict: fail)

I read the section plan, opener, five source sheets, five exit inserts, unit plan and relevant course rules and data. The section needs one timing correction before the final read. The 45-minute version of day 117 preserves both repair slots but exhausts its guided practice time before the required correction can happen.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-i/u08-3.md:85,90` | FIRM | timing | On the two-repair short path, Together uses 60 seconds modeling + 120 marking + 90 scanning + 30 rechecking ten marks = 300 of 300 seconds. Line 85 requires correcting a band ending at 1700 and explaining deaths before boarding after students respond. There is no time between the initial scan and the recheck to explain the correction and let students change their marks. | Change the short sequence to 12, 3, 6, 13, 5 and 6 minutes. In Together retain the first 270 seconds, give 60 seconds for the explanation and corrections, then recheck ten marks in 30 seconds. Keep both repairs and the exit intact. Mirror this on `d117.md:82`. |
| `docs/courses/world-history-i/u08-3.md:68,72` | SOFT | other | The section depends on the returned Silver network map on day 117, but `materials.csv:278` lists its use only on day 116. The map exists and the day names it, so the return can run. The materials record could nevertheless cause a teacher to put it away too soon. | Add days 117 and 125 to the existing `Unit 8 insert-116` row and specify retention of the numbered original with its error flags. |

Counts: 1 FIRM, 1 SOFT.

Data fixes for the lead:

- `data/plans/world-history-i/materials.csv:278`, `Unit 8 insert-116`. Change `used_days` from `116` to `116 117 125`. Append to `note` the instruction `Return Silver network privately on day 117. Retain the numbered map and unresolved E, P and L flags through day 125, round 3.`

For the layer above: none.

For the layers below: Day 117 also needs a feasible three-part map check. Day 118 needs more time for the guided source check. Days 119 to 121 need sustained work for students outside the short-day repair group. The days report gives the arithmetic and fixes.

Checked / not checked:

- Checked all five schedules against 50 and 45 minutes, including the two-repair branches, materials, returns, collection, solo work and teacher availability.
- Checked the course's 13-minute independent-work floor using `python -X utf8 scripts/dayshape.py shape --course world-history-i`.
- The shorter school-year route merges none of these five days. The course specifies no once-a-week route.
- Mechanical reports, historical source verification, question quality and other readers' assigned checks were outside this read. No external sources or memory-derived factual claims were needed.
- Timing estimates use the brief's observation allowances. No classroom trial or physical print test was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: pass)

I read the full section plan, opener, five source sheets and five exit inserts against the unit plan, course requirements and relevant data rows. I checked the questions, evidence, answer visibility and scoring requirements, including the drawing code for Crossing outline. The section passes this contributor read. The five exits use fresh evidence and require students to interpret it. Two small clarifications would make the intended scoring and source boundaries clearer. The day-level findings below still need correction.

| file:line | FIRM or SOFT | kind (engine, content, key, timing, one-adult, handoff, safety, ladder, mechanical, lost, other) | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-i/u08-3.md:40` | SOFT | key | E119's answer paragraph includes “Seek independent evidence for disputed early biography.” The exit asks for a revised description and a chronological limit. The actual `s08-X119` scoring steps correctly require only recognition, relief amid coercion and a date-based limit. The plan could lead a reader to require an additional answer about corroboration. | Move the corroboration sentence into the day 119 teaching note or label it “Teacher background, no additional credit required.” Keep the existing exit scoring steps. |
| `courses/world-history-i/u08-3/insert-120.md:16,51` | SOFT | content | The maternal-status summary conveys the general rule correctly. The [1685 edict, article 13](https://pressbooks.online.ucf.edu/app/uploads/sites/482/2021/09/TranscriptionCodeNoir1685.pdf) describes particular combinations of parental status, including an enslaved husband married to a free woman. The abbreviated wording leaves that context implicit. | On both copies write “Under article 13, children of an enslaved husband and a free wife were free. Children of a free father and an enslaved mother were enslaved.” Preserve the direction to explain the wider system from the day's learning. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: none.

For the layer above: none.

For the layers below: Day 117's map repair exposes the Pacific answer. Day 119's independent memoir question and scoring requirements differ. Day 121's inheritance retry repeats the comparison on the returned paper.

Checked / not checked:

- Read the section's complete assigned files, `s08.md`, the specified course rules, relevant CSV records and earlier teaching needed to establish question prerequisites.
- Verified the Kongo accounts and forced-route evidence against [South African History Online](https://sahistory.org.za/article/kingdom-kongo-1390-1914), [Afonso's letters](https://pohlmanpavilion.weebly.com/uploads/2/1/2/6/21268594/doc_3.pdf), [Heywood and Thornton](https://www.npshistory.com/publications/afbg/unearthing-v3.pdf#page=31), [Slave Voyages](https://legacy.slavevoyages.org/blog/seasonality-trans-atlantic-slave-trade), [Slavery and Remembrance](https://www.slaveryandremembrance.org/articles/article/?id=A0002) and the [Clemson estimates](https://pammack.sites.clemson.edu/lec124/carney4-5.html).
- Verified Equiano's three selections against the [Hanover text](https://history.hanover.edu/courses/excerpts/144equiano.html) and [complete narrative](https://www.gutenberg.org/files/15399/15399-h/15399-h.htm). Checked the [biographical dispute](https://ecti.english.illinois.edu/cumulative-review/olaudah-equiano-the-problem-of-identity/) and [crossing mortality](https://ldhi.library.cofc.edu/exhibits/show/africanpassageslowcountryadapt/introductionatlanticworld/the_middle_passage).
- Checked the earlier comparison and plantation evidence against [Justinian](https://www.gutenberg.org/files/5983/5983-h/5983-h.htm), [the appendix citing Trigger, pp. 310–311](https://eml.berkeley.edu/~groland/pubs/JCE2020DATA.pdf), [Lewis](https://sourcebooks.fordham.edu/med/lewis1.asp), [the Mamluk account](https://openstax.org/books/world-history-volume-1/pages/17-2-from-the-mamluks-to-ming-china), [Morgan](https://blogs.law.columbia.edu/abolition1313/files/2020/08/Morgan-Partus-1.pdf), [the Pernambuco description](https://userpages.umbc.edu/~kars/history%20200/Sept%2022%20images.htm) and [Slave Labor](https://slaveryandremembrance.org/articles/article/?id=A0056).
- Verified resistance, trails and communication against [Resistance to Slavery](https://slaveryandremembrance.org/articles/article/?id=A0006), [UNESCO's Jamaican heritage account](https://whc.unesco.org/en/list/1356) and [Moore Town Maroons' public history](https://www.mooretownmaroons.org/about).
- Browser check remains for the registered [Strayer chapter](https://marcuse.faculty.history.ucsb.edu/classes/2c/2c14/StrayerChap14ocr.pdf) and [Barker chapter](https://admin.library.oapen.org/bitstream/handle/20.500.12657/63910/978-3-031-13260-5.pdf?isAllowed=y&sequence=1#page=176), which the web tool could not open. Related claims were checked against other sources, including [Curtin on Mediterranean plantations](https://www.cambridge.org/core/books/abs/rise-and-fall-of-the-plantation-complex/sugar-planting-from-cyprus-to-the-atlantic-islands/E3713B76B145B742A161B2AD3E13EBB8). No historical finding rests solely on memory.
- Mechanical gates, timing and handoffs were assigned to the other readers. No safety fault surfaced in the question review.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan and all eleven pieces against the unit plan, course rules, relevant ledger rows and receiving pages. The five lessons carry the planned subject sequence, source comparisons and independent exits. Two handoffs need correction before the final read. The first concerns what the crossing estimates cannot establish about an individual. The second concerns the promised use of resistance evidence on day 122.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-3.md:26,57,103,123 | FIRM | handoff | E117(c) asks why the totals cannot establish one captive’s fate. Line 26 assigns this limitation to C, and d117.md:92 explicitly promises correction of claims about individual fate or gains. The planned C repair identifies a payee and unrecorded losses. Neither that task nor the later gains contrast tests whether aggregate counts can establish what happened to one person. The day 119 retry choices cover only M and F. This leaves a student who infers individual survival without a matching repair or second try, contrary to lessons.txt:26. | Distinguish individual-fate errors from shared-gain errors within C. In day 118’s existing count repair, give the former group a fresh register and ask whether it establishes that a named individual arrived. Retain the receipt for the latter group. Add a matching individual-inference option to the single two-minute retry on day 119. Carry the distinction through the day pages and ledgers. |
| u08-3.md:16 | FIRM | handoff | The plan promises that day 122 takes evidence about resistance and record limits into the comparison table. Day 122 addresses the patrol account in its repair at d122.md:35-37,55. Its independent comparison at lines 49-51 and table-122.md:12-28 supplies sheep, tomatoes, mining and crossing estimates. No resistance evidence enters the table, and students outside the repair group have no receiving task for that evidence. | Keep the existing comparison requirements. Give every writer a brief attributed resistance detail with the comparison sources and direct them to use it when explaining a limit of the crossing totals or a claim about control. Carry that instruction into u08-4.md:103, d122.md:49-51 and the comparison sheet. |
| u08-3.md:40,48 | SOFT | other | The quoted E119 and E121 prompts differ from the prompts generated from items.csv:886,888. The actual questions preserve the intended evidence and limits, so the differences do not change the judgment. | Copy the two existing `stem` cells into the corresponding quoted prompts in the section plan. |
| u08-3.md:171 | SOFT | lost | The planned question about why a king might write to another king is implicit in the purpose work on d118.md:48 and items.csv:933. The specific relationship between writer and royal recipient is less visible in the prompt students receive. | In the existing letter-purpose task, explicitly ask how the Portuguese king’s ability to intervene shapes Afonso’s request. Keep the judgment and independent-confirmation requirements. |
| sources-120.md:12-14, insert-120.md:44,79 | SOFT | other | The earlier comparison credits Trigger and the military-slavery source. Their checked records exist at sources.csv:464,460, but their `days` cells omit 120. The sources are identifiable, although the day-level inventory is incomplete. | Add 120 to the existing `U6-rights` and `U6-army` source records. |

Counts: 2 FIRM, 3 SOFT

Data fixes for the lead:

- In `wrongs.csv`, retain the existing `s08-X117` C example and add the individual-survival misconception already printed in `items.csv:884` as another C example.
- In `items.csv` and `wrongs.csv`, add distinct day 118 and 119 practice rows for individual inference, with fresh evidence, a keyed limit and matching C examples. Preserve the existing M, F and shared-gain questions.
- In `handbacks.csv:291-292`, include the individual-fate branch in the count repair. In row 319, include the new day 118 practice ID and its day 119 retry alongside the existing alternatives, retaining one two-minute retry per student.
- In `sources.csv`, set `U6-army.days` to `81 82 120` and `U6-rights.days` to `81 82 88 120`.

For the layer above: none.

For the layers below: The day 122 comparison needs the promised resistance evidence. The day 118 and 119 pages need the individual-fate repair and retry described above. The days report records the remaining day-level faults separately.

Checked / not checked:

- Read the complete section and unit plans, opener, five source sheets, five inserts, specified course and kit rules, and relevant data rows.
- Traced the planned questions, source reservations, contrasts, frames, materials, returns, repair alternatives, short paths and downstream uses.
- Both verbose day-shape reports produced no finding naming section 8.3 or its five days. The frame check returned zero failures.
- The full lesson check stopped because the sandbox had no usable temporary directory. The scoped `lesson_course.py` check with print checks disabled returned zero failures across the five days and eleven pieces.
- No rendered print inspection or independent historical-source verification. This assignment covered promises and mechanical checks. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:8.3": {"courses/world-history-i/u08-3/insert-117.md": "0af3a19910afed06", "courses/world-history-i/u08-3/insert-118.md": "5391f4e8996eded0", "courses/world-history-i/u08-3/insert-119.md": "14e92c19db87bd03", "courses/world-history-i/u08-3/insert-120.md": "358a19d88cd5bcc0", "courses/world-history-i/u08-3/insert-121.md": "274ba90e060ccda1", "courses/world-history-i/u08-3/opener.md": "1fc430b25c34bd7e", "courses/world-history-i/u08-3/sources-117.md": "71ea10373bcbd4ee", "courses/world-history-i/u08-3/sources-118.md": "0bcb25309478cbd9", "courses/world-history-i/u08-3/sources-119.md": "09bf2689de4b0b76", "courses/world-history-i/u08-3/sources-120.md": "abfd9f57aeb8fbba", "courses/world-history-i/u08-3/sources-121.md": "5fecbc3fafcf2b6c", "docs/courses/world-history-i/u08-3.md": "bf321fb35abc59ad"}} -->
