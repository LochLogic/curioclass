STATUS: FAIL
Line: section world-history-i 8.4

## Reader: clock (its own verdict: fail)

I read the complete section plan, all seven supporting pieces, the four day pages, the unit plan and the relevant course rules and data. I traced the work for one adult and 30 students through the full and shortened periods. Three FIRM findings remain. The exit inserts supply too few copies, the smaller repair group loses designated claim time, and the shortened assessment leaves no time to surrender the packets.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `insert-122.md:8-18`, `insert-123.md:8-14` | FIRM | other | Both exits use half sheets. The day pages specify 15 pairs for 30 writers. `scripts/lesson.py:2727` repeats the ticket front twice, while lines 3722-3728 print a blank piece as written. Each supplied reverse contains only one stimulus. Printing the supplied masters gives 15 complete stimulus backs for 30 tickets. Fifteen writers lack the evidence needed throughout the independent exit. | Put two complete, vertically aligned copies of each stimulus on its reverse master, following `u08-3/insert-121.md`. Specify the duplex orientation and check both halves before copying 15 sheets. |
| `u08-4.md:120-125`, `d123.md:46-56` | FIRM | timing | `s08.md:91` and `days.csv:124` allocate 30 minutes to the closing claim. Writers needing the smaller E122 repair receive 5 minutes of interpretation work and 20 minutes of writing, then spend the remaining 5 on a separate flax case. Their claim receives 25 minutes. Giving them both activities in full requires 5 feedback + 10 revision + 30 claim + 5 separate repair + 5 exit = 55 minutes. | Use the opening feedback period for the individual dye correction on both paths. During Partners, guide the smaller group through a five-minute second reading of its own claims, applying the cost-and-gain distinction to the evidence in those claims. Move the separate flax exercise to the opening repair as an alternative example. Preserve the 30-minute claim allocation on the full day. |
| `u08-4.md:140-141`, `d124.md:28-40,55-57` | FIRM | timing | The shortened assessment allocates 10 + 4 + 10 + 9 + 12 = 45 minutes to the five tasks. Students then close and deposit packets. Even allowing just one second per student at the single collection box requires another 30 seconds. The short path has zero seconds for that operation. It also removes the entire five-minute reread and submission period specified in `s08.md:93` and `days.csv:125`. | Keep the assessment intact in a 50-minute supervised sitting, including the four-minute reread and one-minute row collection. For a 45-minute timetable, obtain an explicit course-level arrangement for the remaining five minutes before promising this route. |
| `u08-4.md:154-158`, `d125.md:35-48,76-78` | SOFT | timing | The shortened response day fits its stated 45 minutes by reducing guided work from 25 to 20 minutes. All four principal rounds survive. The course's shorter-route rule says assessment and respond days stay whole, and the unit allocates 25 repair minutes. The five-minute difference needs an explicit ruling. | Identify the extra contrast as optional on the 45-minute route in the controlling response allocation if authorized. Otherwise retain the full 50-minute response period. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead:

- `materials.csv`, rows `Unit 8 insert-122` and `Unit 8 insert-123`. Replace the note with “Print two complete reverse panels per pair of half slips. Check both halves before copying and fold closed.”
- `handbacks.csv:301-302`. If adopting the claim-time fix, describe the opening as individual correction from the returned feedback and Partners as guided application during the second reading of the claim. Preserve the alternative five-minute routing and avoid counting both slots as separate repairs.

For the layer above:

- Reconcile `scope-and-sequence.md:187-190` with `s08.md:93,174` and `days.csv:125`. The full assessment needs 45 minutes for items and five for rereading and submission. The response allocation needs 5 + 25 + 20 = 50 minutes. Specify how intact sittings are scheduled in a 45-minute timetable, or authorize exact shorter allocations at the controlling layer.

For the layers below:

- Day 122's opening scan exceeds the available time, and the alternative ferry sketch leaves insufficient work for the class.
- Day 125 needs a workable exit-check sequence and an explicit five-minute route for the outstanding day 116 planting repair.
- The day pages also need the materials and scan-budget corrections detailed below.

Checked / not checked:

- Read all section pieces, the unit record and the earlier silver and patrol materials needed for physical returns.
- Checked the 50-minute and 45-minute routes, alternative repair placements, simultaneous pair work, independent work, preparation, marking, home and absence arrangements. The course has no once-a-week route.
- Confirmed the course shape with `python -X utf8 scripts/dayshape.py shape --course world-history-i`.
- Mechanical reports, question correctness and the general handoff audit were left to the other readers as assigned.
- No rendered print or classroom trial. The insert finding follows from the supplied masters and the generator's duplication rules. Timing estimates use the brief's rates and explicit classroom assumptions. No outside factual claims or memory-derived evidence were needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all seven non-day pieces, the unit plan, the applicable course rules, the relevant CSV rows and the earlier teaching behind the questions. The assessment has substantial preparation, but the source packet contains two claims that exceed their cited evidence and an incorrect voyage span. Three faults in the repair materials also prevent an independent demonstration of learning. The section needs another contributor read before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `booklet-124.md:63`, `u08-4.md:61` | FIRM | content | S1 dates the Hannibal voyage to 1693 to 1694. That follows `s08.md:110`, but [the publication record](https://literaturabrasileira.ufsc.br/documentos?id=239114) gives those years in the journal's title. [Voyage 9714](https://www.slavevoyages.org/voyage/9714) records departure from London on October 25, 1693, arrival in Barbados on November 4, 1694 and departure for home on April 2, 1695. The [journal selection](https://www.johndclare.net/KS3/3-2-4e_Hannibal.pdf) also dates the voyage through 1695. The caption incorrectly ends the voyage before its return leg. | Correct the parent source description and booklet together. Print “Captain Thomas Phillips, Hannibal voyage, 1693 to 1695. Journal published in 1732.” Retain the Whydah transaction date of 1694. |
| `booklet-124.md:47`, `u08-4.md:57` | FIRM | content | G1 attributes support for plantations in both regions to colonial authorities. The credited [Slavery and Remembrance account](https://www.slaveryandremembrance.org/articles/article/?id=A0002), `sources.csv:638`, describes European planters spreading sugar production, enslaved Africans cultivating it and European governments organizing the slave trade. It does not document the stated plantation-support policy in both regions. The change introduces a political actor the cited regional evidence does not establish. | Print “European planters expanded sugar cultivation in Brazil and the Caribbean. They forced enslaved Africans to grow cane on plantations.” Retain the export schematic. Accept the resulting explanation of colonial plantation organization and coerced production without requiring an unsupported policy claim. |
| `sources-123.md:14` | FIRM | content | “Despite his officials’ efforts” turns a prescribed investigation into documented implementation. [Afonso's letters](https://pohlmanpavilion.weebly.com/uploads/2/1/2/6/21268594/doc_3.pdf), `sources.csv:641`, describe kidnappings, conditional interception by guards and a law requiring investigation. They do not establish that the designated officials carried out the investigations described. `d118.md:50` expressly teaches the distinction between ordering and enforcing an investigation. This matters when students evaluate Kongo's control. | Replace the sentence with “Afonso reports kidnappings and says he ordered officials to investigate whether people offered for sale were free.” Let students judge what this establishes about enforcement. |
| `retry-125.md:25-30`, `u08-4.md:65-67,157-158` | FIRM | key | The plan requires a correction supported by a separate parallel detail. The four panels cannot do this for every assigned criterion. For example, `s08.md:178` sends an A1 jurisdiction error to group 1. The panel supplies only signing and effective dates. The returned booklet supplies the false jurisdiction caption. Neither supplies historical evidence about whom the court tried, as `d125.md:54` and `items.csv:968` require. The same mismatch affects other nonchronological A1 errors and several A2/A3 errors assigned the exporter panel. | Keep four groups but provide criterion-specific independent choices within them. Include a short credited historical detail and a fresh reasoning test for each routed need. For Q, give an attributed note about baptized converts investigated for suspected heresy and a fresh case distinguishing a religious charge from a departure order. Provide corresponding cases for rivalry, war, missions, route motives, mortality, coercion and persistence. Mark the relevant choice in the private feedback. |
| `retry-125.md:15`, `items.csv:960` | FIRM | key | The second contrast gives the entire credited parallel answer. “A shipper saving time as carriers lose income” supplies both parties and both outcomes. The key requires only different parties with different outcomes in both situations. A student can copy the contrast and its parallel without explaining how either change distributes benefits and costs. This breaks `lessons.txt` points 1 and 55. | Give an unfinished case. For example, “A new loading machine halves the hours needed for a shipment. Carriers are paid by the hour.” Ask who could gain and lose, and why. Require the connection between reduced loading time, the shipper's advantage and the carriers' possible loss of paid hours. |
| `retry-125.md:27`, `items.csv:964` | FIRM | key | The independent test prints both date-to-event matches and accepts either match. Copying “signed in spring” earns the stated credit. The key also equates taking legal effect with actual enforcement, a distinction already taught on `d118.md:50`. | Supply a separate event to locate. For example, “An order was signed in spring and took effect in winter. A traveler left in summer. Can the order's effective date establish that officials forced this departure? Explain.” Require the intervening sequence and the limit on enforcement evidence. |
| `u08-4.md:51` | SOFT | other | “No ... two-motive response in practice” is inaccurate. `items.csv:902`, `s08-P110-4`, asks students to list two attractions of a sea route. A2 still requires explanation using a fresh three-route display, so the earlier list does not establish a copied assessment answer. | State the actual distinction. “No earlier explanation of two incentives from this simultaneous three-route display.” |

**Counts: 6 FIRM, 1 SOFT.**

**Data fixes for the lead:**

- Add a `sources.csv` row for [SlaveVoyages, voyage 9714](https://www.slavevoyages.org/voyage/9714), day 124, packet use, paraphrase only, recording the dated voyage events. Preserve U8-29 for publication metadata and U8-61 for the journal.
- `items.csv` `s08-P125-3` and `s08-P125-7`, replace `stem`, `answer`, `steps` and `samples` to match the corrected contrasts above. Update `wrongs.csv` for both IDs to test the new reasoning.
- Add separate practice rows and corresponding wrong-answer rows for the missing criterion-specific retry choices. Update `ledger.csv:1320-1321` and `materials.csv:294` to identify those choices and their historical evidence.

**For the layer above:** Correct `s08.md:110` to distinguish the journal title's years from the actual voyage span. The voyage evidence is given in the first finding. Preserve the 1694 Whydah setting, the 1732 publication year and the existing source-analysis demand.

**For the layers below:** Correct the day-level question and key faults listed in the days report. Carry the revised repair choices into day 125, including its home version.

**Checked / not checked:**

- Checked all seven pieces, including both sides of the comparison and repair materials, the route symbols, cultivation symbol, source captions and assessment labels. The arrows in the underlying files are intact.
- Checked the comparison evidence against [Butzer](https://sites.utexas.edu/butzer/wp-content/uploads/sites/6106/2017/07/Butzer-1988-CattleandSheepSpai.pdf), [Nunn and Qian](https://economics.ubc.ca/wp-content/uploads/sites/38/2022/01/nathannunn-The-Columbian-Exchange.pdf), [Clemson's dated estimates](https://pammack.sites.clemson.edu/lec124/carney4-5.html) and the [colonial labor study](https://egc.yale.edu/sites/default/files/2025-01/the-impact-of-colonial-labor-market-institutions-on-colonial-development-in-mexico-and-peru.pdf). The hypothetical cultivation effects are appropriately qualified.
- Checked the other claim selections against [Equiano](https://history.hanover.edu/courses/excerpts/144equiano.html), the [Indian Pueblo Cultural Center](https://indianpueblo.org/revolt/) and the [United Confederation of Taíno People](https://www.uctp.org/taino-history-art). The [FAO potato account](https://www.fao.org/newsroom/story/the-potatos-travel-through-ages-and-continents/) supports G2.
- The registered [Strayer PDF](https://marcuse.faculty.history.ucsb.edu/classes/2c/2c14/StrayerChap14ocr.pdf), [Bolivia country study](https://sites.usc.edu/latinamerica/files/2022/04/Bolivia.-A-Country-Study-1991.pdf) and [journal OCR](https://archive.org/download/10366556bsb/10366556bsb_djvu.txt) did not open. I checked overlapping evidence through the alternative sources linked above. No finding rests on historical memory.
- Mechanical checks, timing and general handoffs were excluded by the assigned reader split. No unsafe question was found.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all seven pieces, unit 8's plan, the relevant course rules and ledger rows, and the adjoining handoffs. The assessment sequence preserves the draft, feedback, independent revision and later scoring. Five FIRM findings remain in the section's promises, including a missing second try, incomplete exit masters and a change to the unit's specified exit task.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-4.md:155` | FIRM | handoff | `d116.md:83`, `d117.md:91`, `u08-3.md:87` and `handbacks.csv:317` promise a five-minute second try in day 125's third round for **E, L or P**. The plan carries only E and L. The P repair at line 84 concerns a general route inference. It never asks for the promised grower's planting decision under mining pressure. `d125.md:41` repeats the omission. | Restore E, L and P to round 3. Give the silver writers a fresh independent sketch with separate country, planting-under-mining-demand and Pacific-exchange components. Check each flagged component against *Markets at different scales*. Preserve the separate assessment repair for writers who also owe A4. Include the silver retry on the home path. |
| `insert-122.md:8-18`, `insert-123.md:8-14` | FIRM | lost | `u08-4.md:111,131` promises 30 folded slips each day. `d122.md:17,27` and `d123.md:16,26` specify 15 pairs, with evidence on each reverse. Both reverse masters contain only one stimulus. `scripts/lesson.py:2725-2727` generates two fronts, while lines 3722-3727 print a blank piece once as written. Fifteen sheets supply 30 fronts and only 15 complete reverse stimuli. | Lay out two complete, aligned copies of *Dye legend* and two of *Records* on their respective reverse masters. Use the paired construction already demonstrated by `insert-121.md:12-22`. Specify duplex orientation and an alignment check before copying. |
| `u08-4.md:27-31,107` | FIRM | lost | `s08.md:67,139` requires E122 to add a cost and gain to a comparison table from fresh details and name the spatial connection. The section replaces that product with correcting a legend. `items.csv:889` asks for an explanation without the table entry. The independent comparison collected earlier cannot supply this fresh exit evidence. | Keep the invented dye stimulus and mistaken beneficiary. Give the slip a separate blank comparison row for the affected groups, cost and gain, followed by the spatial-link explanation. Require that row in E122 and its look-fors. Keep the scored draft separate. |
| `u08-4.md:23`, `table-122.md:16-18` | FIRM | content | The section explicitly promises checked regional notes identifying who controlled pasture and who grew and sold the introduced crop. The sheet establishes livestock movement and tomato diffusion, then asks students to imagine a rancher seeking space and growers deciding whether to plant. Neither note supplies the promised evidence of control or actual cultivation and sale. | Add brief, attributed regional evidence for the actors and actions promised at line 23, with corresponding checked source rows. Keep hypothetical consequences expressly conditional. Preserve the existing map, data strip and independent selection of evidence. |
| `u08-4.md:65-67,157-160`, `retry-125.md:25-30` | FIRM | handoff | The plan promises a separate parallel detail for the writer's missed criterion. The record routes by assessment item (`record.md:20-27`). The four panels test only effective dates, sales versus profit, planting chronology and unheard voices. For example, an A1 jurisdiction miss receives an effective-date test, and an A3 disease-only miss receives a fees test. Neither tests the missed distinction. An A6 land-mechanism miss also goes to group 2 despite its P error (`wrongs.csv:852`). | Keep four teaching groups, but route the independent panel by the starred component and error. Supply matching parallel tests for the distinct criteria within each group, including jurisdiction, sponsorship, warfare, conversion, mortality, consent, persistence, both land mechanisms and sourcing limits. Give the no-gap writer a matching test of the selected strong claim. Update the panel rows and directions together. |
| `u08-4.md:33,39,45-61` | SOFT | other | Several prompts presented as exact quotations differ from the item rows. For example, E123 says “both records” in the plan and “both accounts on Records” in `items.csv:891`. The assessment stems also add sheet titles. These particular differences preserve the requested evidence. | Use the actual item stems in the plan wherever quotation marks indicate the words to print. Keep explanatory summaries outside quotation marks. |

Counts: 5 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s08-X122`: change the stem to “Using Dye legend, (a) complete the comparison row with one gain and one connected cost for the groups involved. (b) Explain how the changed land use connects to the overseas market. Use the sketch and note.” Update `practice`, `steps` and `samples` to require both products. Update `wrongs.csv:833-834` accordingly. Preserve C and P.
- `items.csv`: add a day 125 practice row for the independent silver retry, with separate E, P and L look-fors and corresponding `wrongs.csv` rows. Retain `handbacks.csv:317` and its five minutes.
- `items.csv`, `s08-P125-7` through `s08-P125-10`: retain the existing tests for matching needs. Add separate practice rows and wrong-answer rows for the missing parallel tests. Match the printed panel labels to the routing instructions.
- `sources.csv`: add the checked regional evidence used for the revised pasture and planting notes, assigned to day 122, with actual citations, rights and verification dates.

For the layer above: `s08.md:179-180` should explicitly accommodate the revised table's P error identified at `s08.md:84` and `wrongs.csv:852`. Keep A6 in group 2 for distribution and route its land-mechanism miss to the appropriate group 3 evidence test. Coordinate the routing with `u08-1/record.md:27`.

For the layers below: Days 122-125 inherit the section findings above. The days report gives the additional page-level faults, counted separately.

Checked / not checked:

- Checked every section day block against its day, including named activities, carried work, supplied sheets, exit goals, repair routes and first cuts.
- Checked the preceding promises from days 110-121, the unit record and the available day 126 plan.
- Both verbose day-shape reports had no findings naming section 8.4 or days 122-125. The frame check returned zero failures.
- The full lesson check stopped because the sandbox had no writable temporary directory. The scoped lesson check with printing disabled returned zero failures for all four days and seven pieces. The repository-wide text-only rerun had not finished. Printed pagination was not verified.
- This was the assigned handoff read. Historical source verification, blind solving and independent timing review were outside its scope. No finding relies on memory or an outside source.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:8.4": {"courses/world-history-i/u08-4/booklet-124.md": "918ba4c6ba7e749e", "courses/world-history-i/u08-4/insert-122.md": "1fb51b30575d4843", "courses/world-history-i/u08-4/insert-123.md": "8a2b9c7d17e363a2", "courses/world-history-i/u08-4/opener.md": "ff4a1af836d7696e", "courses/world-history-i/u08-4/retry-125.md": "5c502b1095809c59", "courses/world-history-i/u08-4/sources-123.md": "e47d416268f9243b", "courses/world-history-i/u08-4/table-122.md": "81250ae8242029b9", "docs/courses/world-history-i/u08-4.md": "a97ba43f15948473"}} -->
