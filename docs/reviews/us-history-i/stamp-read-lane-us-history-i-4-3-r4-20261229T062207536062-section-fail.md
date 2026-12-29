STATUS: FAIL
Line: section us-history-i 4.3

## Reader: clock (its own verdict: fail)

I read the complete section plan, all eight supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. I walked the classroom schedules for one teacher and 30 students, including the shorter routes, repairs and paper alternatives. Two timing faults remain. The day 58 map circuit has no allowance for movement, and the retry arrangements on days 58 and 59 leave some students without enough assigned work.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/us-history-i/u04-3.md:92`, `d058.md:46-48` | FIRM | timing | The seven-minute Together block spends 60 + 75 + 180 + 45 + 60 = 420 seconds. Two route marks per student require 30 × 2 × 3 = 180 seconds of looking alone. Students are writing during the scan, so the teacher must reach their papers. Even one second between adjacent desks adds 29 seconds before any return circuit. The 45-minute path retains this entire block. | Use 60 seconds for explanation, 45 for marking, 210 for the first circuit, 35 for correction and 70 for checking up to ten corrected pairs. Use the existing simultaneous comparison for larger groups. Total 420 seconds. Update the plan and day together. |
| `docs/courses/us-history-i/u04-3.md:29,93,116`, `opener.md:26-29`, `d058.md:52`, `d059.md:52` | FIRM | one-adult | Each flagged student receives just one retry, with four minutes before the private comparison. The day 58 missing-shipment retry has a 15-word prompt and an 11-word model answer. The day 59 domestic-sale retry has a 20-word prompt and a 10-word model answer. Even allowing 30 seconds for directions, 30 to think and 60 to write leaves 240 − 120 = 120 seconds without assigned work for a quick finisher. The annotation directions expressly assign that work to others. This also happens on the short path. | In the opener, plan and both days, direct flagged readers to join the existing independent annotations immediately after their one retry. On day 58 annotate the dated transitions. On day 59 trace the financing links and explain the effect of missed repayment. Keep the private comparison in its existing minute. |
| `docs/courses/us-history-i/u04-3.md:51`, `d058.md:91`, `d059.md:91` | SOFT | timing | Thirty tickets at 15 seconds for sorting and five for written cues consume all 600 seconds. Circling retries and recording the largest group have no separate allowance. This is possible with very short cues and a running tally, but tight. | Specify that the five seconds include a short written cue, circled retry and tally mark. Increase the estimate if fuller individual comments are intended. |
| `data/plans/us-history-i/materials.csv:211-212,219`, `d057.md:15`, `d058.md:14`, `d059.md:14` | SOFT | other | All three day headers require a paper cutter for stack-cutting. The course materials ledger has no corresponding cutter entry. The daily headers and reusable-packet alternative make the lessons runnable. | Add the room supply row given below. Keep cutting in adult preparation time. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead: Add this row to `data/plans/us-history-i/materials.csv`, using its existing column order.

```csv
unit 4 paper cutter,57,57 58 59,teacher file,room,Adult use before class to stack-cut the two-sided exit tickets.
```

For the layer above: none

For the layers below: Correct the day 57 opening scan described in the days report. Carry the two section-level timing fixes into days 58 and 59 without counting them again.

Checked / not checked:

- Checked all three 50-minute schedules and their 45-minute versions. The shorter school-year route does not combine these days. No once-a-week schedule applies.
- Checked preparation, simultaneous partner work, private returns, collection, marking, makeups and the individual-screen and reusable-packet alternatives.
- Checked the earlier readiness sheet, survey strip, menu, routes, workers' chart, ticket evidence and teacher record against their pages and materials rows.
- Ran the read-only `dayshape.py shape` lookup. Mechanical gates, question quality, historical verification and cross-page content promises were outside this reader's assignment.
- Timing estimates are desk calculations from the supplied pages and reading brief. No classroom trial, outside source or memory-based historical claim was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, opener, private key, three source sheets, three ticket backs, days 57 to 59, the unit plan and the relevant course and ledger records. I independently solved the questions and checked their factual foundations. The section needs correction before Claude’s final read. The historical insurance evidence does not establish the contractual right the question requires, and the movement organizer requires evidence that one of its permitted choices lacks.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/us-history-i/u04-3.md:115,127,135`; `sources-59.md:24`; `items.csv:651` | FIRM | content | The plan asks who could file a claim and supplies a frame asserting that the record names a recipient. The [California insurance registry report](https://www.insurance.ca.gov/01-consumers/150-other-prog/10-seir/slavery-era-report.cfm), U4INS1, describes a magazine reproduction of a $550 policy issued to a slaveholder on Charles’s life. Its account gives exclusions but does not establish the claimant or beneficiary provision of that particular contract. `s04-P59-7` requires an unqualified answer naming the slaveholder. A student correctly distinguishing the documented policyholder from an unverified right to claim cannot meet that key. This breaks lessons 13 and 41. The invented B entry supplies its own payment provision and can stand. | Change the historical question to “Who held the policy, and what further contract wording would establish who could claim payment?” Require the slaveholder as holder and a claims or beneficiary provision as the missing evidence. Change the frame to “The record identifies ___ as ___. To establish who could collect, I would need ___.” Update the plan, day 59 Together, student frame and item row together. |
| `sources-58.md:39-41`; `u04-3.md:93`; `items.csv:605` | FIRM | key | The organizer permits any one legal change, then requires “movement still constrained” alongside the change in power. The Haiti chronology supplies an uprising, abolition and independence. It gives no evidence of a continuing restriction on movement after Haitian emancipation. The regional table supplies no Haitian movement evidence either. A student choosing French abolition in 1794 cannot fill that field from the assigned records without importing a fact or attributing British apprenticeship to Haiti. This breaks lessons 5 and 41. [Duke’s chronology](https://sites.duke.edu/blackintranslation/the-haitian-revolution-and-its-declaration/) and the [British parliamentary account](https://www.parliament.uk/about/living-heritage/evolutionofparliament/legislativescrutiny/parliament-and-empire/parliament-and-the-american-colonies-before-1765/the-west-indian-colonies-and-emancipation/) document different histories. | Change the field to “What restriction continued, or what remains unknown about movement?” Require an evidenced restriction or an explicit evidence limit. Add a Haiti example to `s04-P58-4` accepting that abolition changed legal authority while the supplied chronology alone cannot establish actual freedom of movement. Retain the separate regional comparison. |
| `sources-58.md:10-23,37`; `sources.csv:334-341,406` | SOFT | content | The 1830 state boundary and legal-status sketch has no specific map citation. The [1830 census](https://www2.census.gov/library/publications/decennial/1830/1830b.pdf#page=22) supports the presence of slavery in both states. The source sheet’s attribution near the regional table leaves the provenance of the separate legal map unclear. | Add a source row for the 1830 census state summaries, pages 22 to 24 of the linked PDF, and credit the original schematic separately from the movement map. |
| `sources-59.md:24-26` | SOFT | content | The historical policy and aggregate claims ledger are distinguished, but their different provenance is easy to miss. The [2002 clarification](https://www.insurance.ca.gov/01-consumers/150-other-prog/10-seir/upload/ny-life-letter.pdf) concerns a different insurer’s records. Its aggregate claim payments cannot establish any payment under Charles’s policy. | Begin the last paragraph with “A different New York insurer’s ledger.” Keep the existing figures and the distinction between receipts and profit. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv`, `s04-P59-7`, replace the stem, answer, required steps and samples with the documented-holder and missing-contract-evidence question above. Retain the error about Charles holding the contract in `wrongs.csv`.
- `items.csv`, `s04-P58-4`, explicitly accept a supported account of continuing constraint or a justified statement that the selected record cannot establish it. Add the Haiti example to the answer and samples.
- `sources.csv`, add `U4LEGAL58`, kind `data`, author `US Census Bureau`, date `1830`, title `Fifth Census, South Carolina and Georgia state summaries`, [source](https://www2.census.gov/library/publications/decennial/1830/1830b.pdf#page=22), rights `public domain (United States government publication)`, days `58`, use `teach`. Identify the legal-status schematic as original.

For the layer above: The wording of `days.csv:59` and `s04.md:274` attributes approximately a million forced moves to the domestic slave trade. [Yale’s estimate](https://onlineexhibits.library.yale.edu/s/ysmslavery/page/alumni) covers roughly 1790 to 1860. The [National Park Service study, p. 82](https://irma.nps.gov/DataStore/FileSource/Get/2293486?filename=AfAm+NCA+HSR_Final_June2022_ED_508.pdf#page=90) distinguishes sales from relocation with enslavers. Replace “with the domestic slave trade that forced about a million people south and west” with “with domestic sales and forced relocation by enslavers among the movements of nearly a million people south and west from roughly 1790 to 1860.” Apply the same qualification to the corresponding frame summary. The section already makes this distinction correctly.

For the layers below: Day 57 gives away the cotton transformation check and two individual retries. Day 58 supplies the complete route-and-crop key immediately before checking it. Day 59 inherits the unsupported claimant question above. See the days report for the additional question and key findings.

Checked / not checked:

- Checked the plan and all eight non-day pieces, including the actual SVG paths, arrowheads, captions, alternative text, source tables and ticket evidence.
- Checked the three ticket keys against their prompts, the evidence available at exit and the unit’s required distinctions.
- Verified the legal and cotton claims against the [Constitution](https://www.archives.gov/founding-docs/constitution-transcript), [National Archives cotton gin history](https://www.archives.gov/education/lessons/cotton-gin-patent), [cotton economics](https://openstax.org/books/us-history/pages/12-1-the-economics-of-cotton), [antebellum history](https://openstax.org/books/us-history/pages/12-2-african-americans-in-the-antebellum-united-states), [Library of Congress](https://www.loc.gov/exhibits/african-american-odyssey/free-blacks-in-the-antebellum-period) and [Lowell historical account](https://www.nps.gov/lowe/learn/historyculture/southern-ties-northern-gospels.htm).
- Checked the testimony against [Northup, chapter XII](https://www.gutenberg.org/cache/epub/45631/pg45631-images.html) and [Sarah Byrd’s interview](https://www.gutenberg.org/cache/epub/13602/pg13602-images.html). Checked the forced-movement comparison against the Yale and National Park Service records above, [Eltis](https://legacy.slavevoyages.org/blog/brief-overview-trans-atlantic-slave-trade), [Brazil’s 1850 law](https://www.gov.br/palmares/pt-br/assuntos/noticias/173-anos-da-lei-eusebio-de-queiros), Duke and Parliament.
- Checked financial evidence against the [1833 Lowell wage schedule](https://openstax.org/books/us-history/pages/9-1-early-industrialization-in-the-northeast), [Lannon’s archival description](https://ncph.org/phc/2019-annual-meeting-topic-proposals/inside-the-counting-house-the-brown-brothers-records-at-new-york-public-library/), [Murphy’s banking research](https://gwtoday.gwu.edu/how-banks-played-role-upholding-slavery-during-19th-century), [Stafford](https://supreme.justia.com/cases/federal/us/53/327/) and both California insurance records above.
- Confirmed the course shape with `dayshape.py shape`. Mechanical reports, minute arithmetic and handoff auditing were assigned to the other readers.
- The plan’s anticipated errors are marked as memory-based in its own text. No historical finding above rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all eight supporting pieces, the unit plan, the applicable course rules and ledger rows, and the neighboring handoffs. The three days preserve their main historical goals and exit evidence. Five FIRM findings remain in the promises between pages, including overlapping retries, a missing handback record and a financial repair that does not test the original misunderstanding. The section is not ready for Claude’s final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-3.md:70`, `opener.md:10`, `handbacks.csv:143,149` | FIRM | handoff | A student missing readiness item 4 and carrying a day 56 flag receives two independent retries on day 57. Voting occupies minutes 4 to 5 and the assigned G, V, J or U case occupies minute 8 or minutes 8 to 9. Nothing excludes students with both flags. `lessons.txt:66,81` permits at most one retry per student. Day 56 already distinguishes overlapping assignments at `d056.md:52`. | Resolve the overlap explicitly. For students with both flags, retain the employment work and use voting as a guided comparison, keep the assigned day 56 case as the independent retry, and use the school-access exit as the independent readiness recheck. Obtain the unit-plan adjustment described below before changing the required voting retry. Synchronize the opener, day, and handback notes. |
| `u04-3.md:41`, `opener.md:30`, `handbacks.csv:170` | FIRM | handoff | Error N is the belief that the insured person receives the benefit (`wrongs.csv:530`, `errors.csv:68`). The changed retry instead asks who receives a premium when coverage begins. A student can correctly identify the insurer and still believe the insured person collects the death benefit. The next section explicitly promises a claim-payment trace at `u04-4.md:41`. | Give N a fresh coverage case that distinguishes the insured person from the contract holder and asks who could collect after a covered death. Retain the premium direction as supporting instruction. Change the opener, `d059.md:91`, handback row 170 and the receiving section together. Keep D’s threatened-loan case separate. |
| `u04-3.md:72,90,93`, `materials.csv:224`, `handbacks.csv:150,168` | FIRM | handoff | The numbered school-access strip is collected, marked, returned and used again. The two handback rows from day 57 record only X57 and its cotton repairs. Neither records `s04-P57-11`, its written correction or the day 58 chart application. The day pages actually keep this promise at `d057.md:69,96` and `d058.md:32,54`. The handback ledger must agree with them under `lessons.txt:9`. | Record the strip separately with its private opening return and its application during day 58 independent minutes 6 to 8. Preserve the existing cotton repair and retry. See the proposed CSV row below. |
| `u04-3.md:94`, `sources-58.md:31-39`, `items.csv:606` | FIRM | content | The partner instruction requires checking a second timeline date **against the table**. The regional table supplies 1808 and 1850. The five dates students put on their emancipation timelines are 1791, 1794, 1804, 1834 and 1838. None appears in that table. The actual item correctly directs students to the date’s own record. | Replace the plan instruction with “Check a second date against its own dated account and explain what changed.” Keep `s04-P58-5` and the separate timelines. |
| `opener.md:10`, `u04-3.md:113-114,135,139`, `sources-59.md:10-14` | FIRM | handoff | The opener requires testimony before interpreting business records. Day 59 begins by interpreting an invented planter’s renewal request and bank rule. Northup comes afterward. The plan itself orders these tasks that way, and both classroom and home versions follow that order (`d059.md:32,38,76`). This contradicts the section’s explicit testimony-first instruction. | Open the financial investigation with an attributed portion of Northup’s account before interpreting the renewal papers. Retain the full reading in Teach and the financial-authority retrieval. Put the testimony ahead of the renewal on the source sheet and give the home adult the same sequence. |
| `u04-3.md:20,22`, `items.csv:525-526` | SOFT | other | The quoted E57 and E58 questions differ from the questions the day and home pages actually print. The E58 ledger wording explicitly requests demand, routes and US import law. The section’s scoring requirements retain those elements, so I found no lost exit goal. | Copy the exact `s04-X57` and `s04-X58` stems into field 3. Leave their evidence specifications and scoring requirements intact. |
| `u04-3.md:131`, `ledger.csv:477-479` | SOFT | other | The plan says sections 2.1, 3.1 and 3.2 are planned only. Their relevant days exist. Day 23 covers the import restriction, day 35 covers financial policy and day 44 distinguishes legal status from other evidence. Day 35 does not itself teach the specific lender-extension decision. | Update the status statements. Describe the extension request as a new application of day 35’s question about financial authority. Retain the independent reminders. |
| `ticket-58.md:10`, `u04-3.md:53` | SOFT | other | The invented arrival row is credited and identified as invented, but uses “invented for practice from” where the plan specifies “invented for practice, based on”. | Use the specified label and retain the named historical sources. |
| `materials.csv:223`, `u04-2/d056.md:58,66` | SOFT | other | The survey strip is made, written on and collected on day 56, but its `used_days` lists only 57. The row explains its origin, so the physical return remains identifiable. | Change `used_days` to `56 57` and name the survey strip explicitly in day 56’s materials if needed for the ledger check. |

**Counts: 5 FIRM, 4 SOFT.**

**Data fixes for the lead:**

- `handbacks.csv:143,149` — After the unit-plan decision, specify which students take the voting retry and which take only the day 56 priority retry. Preserve the five-minute readiness slot and the separate five-minute day 56 slot.
- Add a handback row for the access strip with `from_day=57`, `to_day=58`, `what=s04-P57-11`, `where=On your own`, `minutes=3`, `error=Q`. The note should state “Return the corrected numbered access strip privately in the opening minute. Apply freedom versus exclusion to control over movement beside the saved workers’ chart in independent minutes 6 to 8.” These are the existing chart minutes.
- `handbacks.csv:170` — Replace the N instruction with “N identify who could collect after a covered death in a changed policy case, distinguishing the person insured from the contract holder.” Retain D’s crop-failure and Northern repayment instruction.
- `materials.csv:223` — Set `used_days=56 57`.
- `ledger.csv:477-479` — Remove the obsolete planned-only descriptions. In row 478 distinguish the earlier financial-policy question from the new loan-extension application. Use the ledger’s prescribed update mechanism.

**For the layer above:** `s04.md:47,52,54` requires a changed voting retry for readiness gap 4 and an exit recheck. Combined with the mandatory day 56 priority retry, this conflicts with the one-retry rule for students holding both flags. Add an explicit overlap exception allowing a guided voting comparison and the separate school-access exit recheck for those students. Retain the independent voting retry for students without another assigned retry. The existing arrangement for gap 3 at `d056.md:52` supplies a closely related precedent.

**For the layers below:** Day 57 does not ensure the promised research-question revision. Day 59 does not give returning students the promised independent financing trace. See the days report. Day 60 is unwritten. Its receiving plan at `u04-4.md:37,73,76` also needs to distinguish N’s benefit-recipient retry from D’s threatened-loan retry, preserve minutes 1 to 5 and use the more-than-a-third threshold consistently.

**Checked / not checked:**

- Checked all three section day blocks, their six parts each, printed pieces, goals, retrievals, question-board commitments, source retention, supports, return routes and `drop_first`.
- Checked day 55 readiness flags, day 56’s ticket and survey assignments, and the receiving plans for days 60, 61 and 68.
- Confirmed all three private exit answers match `items.csv` and all three ticket evidence files exist.
- Both day-shape reports identified faults only in unit 5. The frame check returned zero failures.
- The filtered full lesson check stopped because the read-only sandbox supplied no usable temporary directory. Direct read-only `lesson.check_day` and `lesson.check_piece` checks returned no failures for this section.
- No independent outside historical verification or blind key solve was undertaken in this narrowed handoff read. Findings rest on the named repository files, with no factual finding based on memory.

**Fixed and re-checked:** none (a contributor read; the lane’s fix round acts on the FIRMs)

<!-- read-hashes {"section:us-history-i:4.3": {"courses/us-history-i/u04-3/key.md": "15b361a1db7ab028", "courses/us-history-i/u04-3/opener.md": "76df7d78ab844b01", "courses/us-history-i/u04-3/sources-57.md": "23212caf1d235e3e", "courses/us-history-i/u04-3/sources-58.md": "014ff07e14b3cf7d", "courses/us-history-i/u04-3/sources-59.md": "d54c86c0402d3f2c", "courses/us-history-i/u04-3/ticket-57.md": "f02ea2e642e568c5", "courses/us-history-i/u04-3/ticket-58.md": "5bb28a02633aa928", "courses/us-history-i/u04-3/ticket-59.md": "a9f2107e9fc825ad", "docs/courses/us-history-i/u04-3.md": "5528855832159ac5"}} -->
