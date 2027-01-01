STATUS: FAIL
Line: section us-history-i 8.1

## Reader: clock (its own verdict: fail)

I read the section plan, all 18 supporting pieces, the unit plan, the relevant course rules and data rows, and days 123 through 128. The printed part totals reach 50 minutes, and dropping Partners saves five minutes. One FIRM remains in the allocation of repair time. The unit requires a five-minute repair on day 125 that the section assigns elsewhere, leaving no room for both repairs when both are needed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-1.md:69,104,107 | FIRM | timing | Unit plan s08.md:48 requires five minutes in day 125's warm-up when many miss day 123's mill comparison. The section instead gives everyone that repair on 123 and assigns day 125's opening to the author inference. If both groups exceed a third, the opening needs 1 minute for the return + 5 for the mill + 5 for the author inference + 2 for retrieval = 13 minutes against 8, even accepting the printed scan speed. DEFAULTS.md:11 also limits the warm-up to one five-minute repair. Dropping Partners leaves the same conflict. | Keep the small mill group on 123. When many miss the mill comparison, reserve the five-minute repair on 125 for that comparison and move the author-inference repair to the first five minutes of day 125's existing 19-minute independent block. Use the whole class there when necessary, leaving 14 minutes for the source comparison. Add the corresponding conditional routes to the two days, the error table and the handback data. |
| u08-1.md:88 | SOFT | timing | The few-readiness-misses route commits 10 of the 16 independent minutes to the teacher's group, leaving six expressly independent minutes. DEFAULTS.md:6 gives a 13-minute floor. The comparison includes independent annotation and a retry, so the group could reach the floor, but the plan does not allocate the seven additional independent minutes needed. | Specify two minutes of reading and instruction, three minutes of independent matching, one minute of contrast and checking, and four minutes of independent convention work. Keep the six-minute organizer. On the other route, preserve at least two independently worked minutes inside the five-minute coverage repair. |
| dossier.md:8-30 | SOFT | other | The policy sheet has no explicit folder-number field. Day 127 collects 30 dossiers and potentially 30 continuation leaves with the tickets in 30 seconds. The continuation and ticket are numbered, but the main sheet relies on remaining in order for private return. | Add a folder-number line at the top of Policy study. Have students complete it when opening the form on 126 and place any numbered continuation behind it before closing work on 127. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead:

- In `handbacks.csv`, add `123,125,s08-P123-1,Warm-up,5,,Only when more than a third miss the mill comparison. Use the reform survey and ideas chart.`
- In `handbacks.csv:258`, retain the five-minute `124,125,s08-X124` row and amend its note to say that the repair moves to the first five minutes of On your own when the mill repair occupies the opening, including when many missed the author inference.
- In `errors.csv:160`, amend unit 8 error N's `if_many` to include that same alternative.
- In `materials.csv:302,334`, add 125 to `used_days` for the reform survey and ideas chart and *Who could act?*. Retain the teacher's copy of *Networks of reform* for the conditional repair.

For the layer above: none. The repair can fit the unit's existing allocation.

For the layers below: The day pages need the conditional mill repair above, corrected warm-up scan times, sustained independent tasks during coaching, and the materials clarifications in the days report.

Checked / not checked:

- Checked all six full and shortened schedules, including simultaneous misses, preparation, returns, collection and marking for 30 students.
- Checked the source sheets, slips, comparison, dossier, record, opener, family note and key as physical materials.
- Confirmed the course meets five days a week. The 155-day alternative folds no day in this section.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course us-history-i`. The sources engine reports a 50-minute block and a 13-minute independent-work floor.
- Mechanical reports, question validity, historical verification and general handoff review belong to the other readers under the narrowed assignment. No outside sources or memory-derived historical claims were used. Classroom timing estimates are untested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 19 non-day pieces, the six days, the unit plan and the relevant curriculum and source records. Four FIRM findings prevent a pass. Two exit questions ask for less than their keys require, the investigation practice gives away its independent comparison, and one historical claim exceeds its cited source.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-1.md:26`, `key.md:17`, `items.csv:1035` | FIRM | key | E125 asks what to check before publication. The required answer also demands a decision about qualifying or withholding uncertain details. A student who identifies the witness, establishes vantage and seeks independent confirmation has answered the question fully but can still miss the required publication decision. Unit plan `s08.md:96` requires that decision. | Ask “What would you check before publishing this account as fact? What would you do with details you could not verify?” Retain all three requirements. |
| `u08-1.md:32`, `key.md:23`, `items.csv:1038` | FIRM | key | E128 permits any other restriction studied. The required answer specifies federal office segregation. A student could correctly connect the letter to the racial separation enforced in the station case on day 128 or another documented restriction and miss the prescribed federal example. The prompt also leaves identification of the discredited theory implicit. Unit plan `s08.md:99` specifies both. | Ask “What discredited idea underlies this proposal? Explain why calling it progress overlooks rights. Connect it to the restriction we studied in federal employment.” Accept accurate descriptions of the idea in equivalent words. |
| `u08-1.md:105-107`, `sources-125.md:12-30`, `d125.md:47-61`, `items.csv:1071` | FIRM | content | The independent comparison uses the same Wells and transit cases just modeled and guided. The teacher supplies the contrary correspondent, the need to establish the correspondent’s basis, the copied bulletin and the unresolved origin of the office time. These are the substance of P125-4’s required answer. Even the publication-history alternative repeats the modeled publication path. This breaks `lessons.txt` rules 29 and 46. | Reserve a different Wells reporting example and a second modern record set for P125-4. Supply an independent publication-history alternative with a different evidence relationship. Model the method on the existing examples. Rewrite the source table and P125-4 key for the reserved evidence. Preserve the three comparison rows and reader note. |
| `sources-128.md:14`, `sources.csv:621` | FIRM | content | “A scientific title gave his movement visibility” makes a causal claim about publicity. U8-9 documents Davenport’s scientific positions, directorship, research network and advocacy. It does not establish that a scientific title caused greater visibility. This exceeds the [Arizona State University biography](https://embryo.asu.edu/pages/charles-benedict-davenport-1866-1944), contrary to `lessons.txt` rule 13. | Replace the two sentences about the title with “Davenport directed the Eugenics Record Office and advocated state control of reproduction. His scientific position did not establish that his claims were true.” |
| `sources-123.md:12-14` | SOFT | content | “Mark these dates between ticks” includes 1892, already printed at the first tick. An accurate placement of that event violates the literal direction. | Say “Place each event at its year, on a tick or between ticks.” |
| `comparison.md:20`, `items.csv:1065` | SOFT | key | The convention statement supplies both halves of the delegate’s position. Repeating them comes close to meeting the entire explanation in the sample. Matching the protection to the gap still requires some interpretation. | Give the delegate a position in less explicit words and ask which protection the delegate supports and which exclusion would remain. Require the link to the amendment text. |

**Counts: 4 FIRM, 2 SOFT.**

**Data fixes for the lead**

- `items.csv` rows `s08-X125` and `s08-X128`. Replace `stem` with the questions above. Preserve the substantive requirements in `steps`, `answer` and `samples`.
- `items.csv` row `s08-P125-4`. Replace `stem`, `answer`, `steps` and `samples` for the new independent evidence. Update `wrongs.csv` row `s08-P125-4` to match the new records.
- `sources.csv` row `U8-2`. Record the additional Wells passage boundaries and the alternative selection in `citation`, `why` and `note`. Retain the existing reservation for later advocacy.
- `items.csv` row `s08-P124-3`. If adopting the SOFT fix, update the stem and sample to require the constitutional gap explicitly.

**For the layer above**

- `s08.md:96` carries the same E125 mismatch. Add the publication-decision question to the minimum prompt while retaining the existing minimum answer.
- `s08.md:99` requires identifying eugenics and connecting documented segregation, although the quoted question asks only why the progress label is insufficient. Add both requests to the quoted question. The section can make these requirements explicit without reducing the unit goal.

**For the layers below**

The days report identifies additional problems with modeled answers, independent cases and requirements in the practice and exit keys. The E125, E128, P125-4 and Davenport findings above are counted here only.

**Checked / not checked**

- Checked all section pieces, including both sides specified by the print instructions, six reserved exit cases, the answer sheet, the organizer, the policy dossier, the comparison sheet, family note and opener.
- Checked the relevant source rows and their outside texts. The [Addams memoir](https://www.gutenberg.org/cache/epub/1325/pg1325-images.html) supports the inquiry, lobbying, organizing and uniform-legislation selections. [Wells’s pamphlet](https://www.gutenberg.org/cache/epub/14975/pg14975-images.html) supports the publication history and correspondent account.
- Verified the statutory and historical evidence against the [1906 act](https://www.govinfo.gov/content/pkg/STATUTE-34/pdf/STATUTE-34-Pg768.pdf), [Munch and Munch’s review](https://www.nlm.nih.gov/hmd/digicolls/fdanj/fda1.pdf), [1912 amendment](https://www.govinfo.gov/content/pkg/STATUTE-37/pdf/STATUTE-37-Pg416.pdf) and [1916 opinion](https://www.govinfo.gov/content/pkg/USREPORTS-239/pdf/USREPORTS-239-510.pdf). Notice 10 supports the guilty plea and $100 fine.
- Checked the [Roosevelt letter](https://dnalc.cshl.edu/view/11219-T-Roosevelt-letter-to-C-Davenport-about-degenerates-reproducing-.html), [federal genetics history](https://www.genome.gov/about-genomics/fact-sheets/Eugenics-and-Scientific-Racism), [University of Washington disability history](https://disabilitystudies.washington.edu/eugenics-and-disability-history-and-legacy-washington) and Library of Congress accounts of [federal segregation](https://www.loc.gov/exhibits/civil-rights-act/segregation-era.html) and [NAACP protest](https://www.loc.gov/exhibits/naacp/founding-and-early-years.html).
- No historical finding rests on memory. The instructional judgments come from the supplied pages and kit.
- Mechanical checks, timing and handoffs were outside this reader’s assignment. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 18 non-day pieces, the unit plan, the relevant course rules and data rows, and the neighboring handoffs. The section is not ready for the final read. The principal problems are a retrieval repair moved away from its assigned day, missing second opportunities after unsuccessful repairs, and promised work that never reaches the teaching pages. The policy dossier has a substantially complete feedback and revision path.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-1.md:69,104,107` | FIRM | handoff | `s08.md:48` assigns a widespread day 123 industrial-reform retrieval miss to **day 125's warm-up**. The section instead gives everyone the repair on 123. Day 125 has no receiving instruction. Its five available repair minutes already belong to the Addams inference. | Keep the small-group repair on 123. Reserve five minutes on 125 for the widespread retrieval miss, using the reform survey and ideas chart. If both repairs are needed, move the Addams contrast and retry to the first five minutes of independent work, with the whole class participating when warranted. Update both day pages and the handback and materials rows. |
| `u08-1.md:37-46` | FIRM | handoff | The repair register assigns the first repair for A, N, B, L and C. It never assigns a separate place for a student who misses that repair too. This affects E123 through E128. `lessons.txt`, rule 44, requires a second try on a named day with its own minutes. The alternatives of warm-up **or** independent work do not guarantee that second opportunity. `record.md:12` asks for a retry date without providing the route. | Add a second-attempt route for each letter, with a genuinely fresh case, the receiving day, its protected minutes and the check. Preserve it on the shorter path. Record the route in the receiving plan, day, item rows and handback ledger. Keep the two distinct C repairs and both A repairs separate from these follow-ups. Coordinate the E128 follow-up with section 8.2. |
| `u08-1.md:43-44,123,126` | FIRM | handoff | The two E125 misses have separate letters in `wrongs.csv:1124-1125`. The register promises a second time claim for B and a new attribution for L. The actual practice rows `items.csv:1073-1074` provide one schedule case and one calendars case. There is no second time claim for B, and no route finishing both repairs for a student who needs both. `d125.md:100` says to trace the weaker link **first**. | Supply a distinct second B time claim and an independent L attribution retry. Give a student with both errors a named second slot for the remaining letter, with a separate response and check. Carry the same path into the home instructions. |
| `u08-1.md:50` | FIRM | lost | The section promises to review region and map-scale and supply fresh definitions and blank forms for planned-only work. `s08.md:26` carries both routines. Neither receives a task, definition or form in the six day blocks or pieces. `ledger.csv:890-891` still has both entries undated and planned. | Assign an actual review within the section, for example a small calibrated location comparison on 123 that distinguishes a local observation from a regional claim. Supply its matching response form, model, item and minutes. Record the actual review day in the ledger and materials. |
| `sources-126.md:16` | FIRM | content | The piece prints a direct quotation from section 7. The governing source record, `sources.csv:617` (`U8-3`), expressly says “paraphrase only.” This also conflicts with the original-source research promise in `u08-1.md:126` if the quotation is simply removed without replacing the original. | Establish and record the permitted use of the original statutory text before retaining the excerpt. Make the printed rights statement agree with that record. Preserve an actual original for the research task, and identify which choices are original excerpts and which are summaries. |
| `sources-127.md:10`, `dossier.md:10-28` | FIRM | handoff | The source sheet directs students to record a pattern “from A to D on the policy sheet.” *Policy study* has two selected evidence entries, A and B. The four choices are on *Powers and problems*, where only C contains the numbered judgment examples. `d127.md:48,64` instead calls for the early notices and the four evidence spaces on today's sheet. A student receives conflicting instructions about both the records and where to write. | Replace the instruction with “Use the first and thousandth notices in C on Powers and problems. Record their dates and the pattern of enforcement in Use below.” Keep the two-period paragraph on *Policy study*. |
| `u08-1.md:20`, `case-123.md:10`, `case-125.md:10` | FIRM | lost | The section expressly promises that each exit slip prints its evidence, maker, date, audience and gloss. The invented petition and warehouse account lack a date and a complete source context. The latter needs to preserve the unknown identity that the verification task tests. | Give each invented document a short source heading with an invented date, document type and intended recipient. Identify the petitioners collectively and the warehouse writer as unidentified. Retain the invented-case labels and all relevant uncertainty. |
| `ledger.csv:899,902,904` | SOFT | other | These written rows describe the 13th through 15th Amendments, the early women's rights campaign and Owen's proposals. The pages use a narrower amendment contrast, shorter-hours reform and generic cooperative ownership. The ledger overstates the specific review a later writer can assume. | Record the precise portions reviewed, or explicitly retrieve the additional named material on 123 and 124. Do not count a reference on an unopened part of an earlier sheet as taught review. |

Counts: 7 FIRM, 1 SOFT

Data fixes for the lead:

- `handbacks.csv` needs the conditional day 123 to 125 industrial-reform retrieval route, five minutes in Warm-up. Amend row 258 to route N to the first five independent minutes when that retrieval occupies the opening.
- Add the second-attempt routes for E123 through E128 after reserving actual receiving minutes. Record distinct B and L routes for a double miss.
- In `materials.csv:302`, add 125 to `used_days` for *Reform survey and ideas chart*. Include the day 55 reform survey teacher copy for both 123 and 125.
- In `ledger.csv:890-891`, replace the undated planned records with the actual review day and status once taught. Reconcile rows 899, 902 and 904 with the exact review supplied.
- Reconcile `sources.csv:617` with the intended original excerpt. Add the new repair and map-review practice items and their corresponding wrong-answer rows. Preserve existing published IDs.

For the layer above: none. The day 125 retrieval assignment can be honored by reallocating the section's repair paths.

For the layers below: Restore the saved Triangle question, second-source corroboration, planned teacher questions, the day 127 finance connection, student sentence frames and the alternative-room instructions. Preserve distinct retry cases and record the actual handback minutes. Details follow in the days report.

Checked / not checked:

- Read `lessons.txt` first, then the complete section, pieces, unit plan, relevant frame and scope lines, defaults, engine and lesson rules, and applicable CSV records.
- Checked every planned part against its day heading, minutes, `Show:` and `drop_first`. All six day blocks match mechanically.
- Both day-shape reports returned no target findings. Their reported exceptions concern Unit 5.
- The ordinary lesson check stopped because the read-only sandbox provided no usable temporary directory. The course-specific text-only check reported zero failures across six days and 18 pieces. The full text-only rerun had not completed. `frame.py check us-history-i` reported zero failures.
- Checked internal source-use and attribution promises. No external historical or legal determination is made here. No finding rests on memory.
- Day 135 and days 136 to 139 were checked against their available receiving plans, pieces and data. Their day pages were not yet present. Rendered print fit, independent timing and blind answer solving were outside this assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:us-history-i:8.1": {"courses/us-history-i/u08-1/case-123.md": "f62267fd29f265f5", "courses/us-history-i/u08-1/case-124.md": "237cd75269180e93", "courses/us-history-i/u08-1/case-125.md": "6e8ffdca44dd318a", "courses/us-history-i/u08-1/case-126.md": "0f41464e74e62b57", "courses/us-history-i/u08-1/case-127.md": "eb528d7245d788c6", "courses/us-history-i/u08-1/case-128.md": "b5dfb33e23cedce9", "courses/us-history-i/u08-1/comparison.md": "c78d574c27e0a988", "courses/us-history-i/u08-1/dossier.md": "0d3908ceeff5a79f", "courses/us-history-i/u08-1/family.md": "a1d7c394d9514843", "courses/us-history-i/u08-1/key.md": "f52ba4946eaa0510", "courses/us-history-i/u08-1/opener.md": "b748f089ddab71f0", "courses/us-history-i/u08-1/record.md": "a65c1ae4471fbf28", "courses/us-history-i/u08-1/sources-123.md": "ff278a77dea25789", "courses/us-history-i/u08-1/sources-124.md": "36e1b8775675f17e", "courses/us-history-i/u08-1/sources-125.md": "b3e02eada06aa589", "courses/us-history-i/u08-1/sources-126.md": "9dcb466a1d0b6e03", "courses/us-history-i/u08-1/sources-127.md": "e1bf2f9bced2c678", "courses/us-history-i/u08-1/sources-128.md": "08a32ddbe0acad60", "docs/courses/us-history-i/u08-1.md": "1923a11b47039346"}} -->
