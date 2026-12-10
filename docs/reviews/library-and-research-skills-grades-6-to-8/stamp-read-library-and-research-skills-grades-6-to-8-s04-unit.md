STATUS: FAIL
Line: unit library-and-research-skills-grades-6-to-8 4

I read Unit 4, “Search smarter, check the hard cases,” with its rendered facts, the frame, scope and sequence, day rows, progression handoffs, four standards phrases and library guidance. The regular four-day sequence fits. The cold read found seven FIRM faults. Five were repairable in s04.md. The rendered standards still contradict their ownership records, and the scope's shorter paths move work into a sitting without enough time.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:6, rendered field 2; scripts/unit_skeleton.py:1772 | FIRM | Standards ownership | The read view says all four standards begin here and are owned later. The progression owns IV.B.1 in grade 4, IV.A.3 and IV.B.3 in grade 5, and VI.A.3 in grade 6. The frame and written field 2 correctly call them review. | Render these four rows as review. Determine the label from the owning progression row and grade before describing a carried code as begun here. |
| scope-and-sequence.md:245 and 252; s04.md:58 | FIRM | Shorter paths | The short-year option moves ten minutes of sharing and reflection onto day 22. The sitting needs 35 minutes and setup and collection take six, so that option needs 51 of 45 minutes. The shorter-period rule also moves reflection onto a sitting that already uses all 35 working minutes. | Keep both activities on day 21. For a 35-working-minute day 21, allow 5 for background, 11 for searches, 9 for the case and log, 7 to share and 3 to reflect. Remove the optional day 21 transfer in the short-year paragraph. |
| s04.md:96 | FIRM | Missing source trail | The water-use repost and the rinse ledger gave compatible figures, but nothing connected the repost to the ledger. The day 21 key required students to find its original. | Have the repost credit the sale notice, and have the notice cite Rinse Ledger entry R12. Keep the auditor's review available to check the scope. |
| s04.md:47 | FIRM | Incomplete assessment evidence | Item 4's tally said “16 of 20” without saying what those 16 did. The shift sheet identified the helpers but could not establish which ones took the bus. | Give the volunteer's original counts by travel mode, 16 by bus and four on foot. Leave group H's identity on the separate shift sheet. |
| s04.md:70 | FIRM | Prompt and key disagree | The day 20 ticket asked only for the source, supplied its ID, and marked an answer naming that ID as a miss. The scoring distinction was what the source counted. | Ask students to trace the number to what was counted. Supply an editor's lead and two records containing 48, so the note and the records determine the answer. |
| s04.md:90 | FIRM | Response to a missed step | A student missing the subject-heading route was assigned filter practice. A student confusing a repost with an original could satisfy the C repair by naming the caption writer. Neither repair requires the missed move. | Match A to the missed query or route. Have C trace the repost to the underlying record and identify its maker. |
| s04.md:14 | FIRM | Reflection | The plan asked students to rate one card step. The frame's inquiry arc and library approach require them to rate their use of the card's steps after sharing. | Have each student rate each step and name one change, using the three minutes already set aside. |
| s04.md:38 | SOFT | Retrieval evidence | A student can repeat “Saturday” from the organizers' schedule without showing what they checked about the flyer. The sample answer models attribution, but the prompt does not ask for it. | Ask for one visitor note that gives the opening day and names the record the student relied on. |

Counts: 7 FIRM, 1 SOFT.

For the layer above: In shared unit-plan rendering, label the four earlier-owned AASL codes as review. The progression, frame and day codes already agree. In the scope's shorter paths, keep the share and self-check on day 21 for both schedules and reserve day 22 for the sitting. The 35-minute day 21 allocation is in the table.

For the layers below: none.

Late leans: none in Unit 4. The optional Dust Bowl host opens in week 7. The printed T-shirt case carries the week 6 inquiry.

Checked:

- All six displayed day-list columns match days.csv word for word on days 19 to 22. Section 4.1 owns all seven items. The unit has two understanding days, one application day and one check day. Only day 22 is assessed.
- Checked day 20's two grade 6 retrievals, the grade 8 handoffs on days 38 and 48, the samples on days 28 and 35 and the response on days 24 and 29. Neither grade 7 progression row requires a core-course host.
- Followed both search routes and solved the exits and end items against their records. Checked teacher-judged look-fors and meeting and missing samples, keyed items, error groups, and the share and reflection sequence. The card comes away on day 21, its hard-case strip before day 22.
- Checked all ten unit fields against the shared and library guidance. Checked the source voices, bilingual family note, privacy, account-free print path, stop rule, adult response and disclosure procedure. The optional historical sources require checking before use. The other cases are identified as invented.
- For 30 students, days 19, 20 and 21 each use 39 working minutes plus six for handling materials. Six groups of five share at once on day 21. On day 22, 8 + 6 + 15 + 3 + 3 = 35 minutes for the sitting. That leaves four minutes after setup and collection. Teacher marking is 30 × 3 = 90 minutes after class.
- The course unitplan.py check printed PASS for s04.md and no lines naming Unit 4 section files. The course has no DEFAULTS.md.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 8 connects the repost through the sale notice to R12. The ledger supports 360 ÷ 60 = 6 liters per shirt for this batch's rinse.
2. Field 5 supplies a bus tally that supports 16 ÷ 20 = 80% for helpers. The visitor claim still lacks support.
3. Field 5's day 20 prompt and samples now distinguish a trace to the grower's 20 + 28 planted pots from the cashier's 48 received and 31 sold.
4. Field 7 gives the missed search route and original-maker judgments their own retries.
5. Field 2 restores the full card self-check within the scheduled three minutes.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:library-and-research-skills-grades-6-to-8:4": {"docs/courses/library-and-research-skills-grades-6-to-8/s04.md": "fec3d298b6088120"}} -->
