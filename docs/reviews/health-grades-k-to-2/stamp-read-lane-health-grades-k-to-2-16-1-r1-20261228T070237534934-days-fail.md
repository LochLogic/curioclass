STATUS: FAIL
Line: days health-grades-k-to-2 80

## Reader: clock (its own verdict: fail)

I read day 80 in full against section 16.1, its pieces, unit 16 and the applicable course rules and ledger rows. I traced the full and shortened schedules for 30 children, including the separate activity, delayed assessments, repairs and private returns. Two timing faults remain on both classroom schedules. The assessment tally also has a tight but workable alternative.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/health-grades-k-to-2/u16-1/d080.md:34-46` | FIRM | timing | The Warm-up gives 30 seconds to scan everyone and retrace misses. At three seconds per child's indication, the first scan alone takes 30 × 3 = 90 seconds. Even without retracing, the return, model, two rounds, scan and hiding take 30 + 50 + 180 + 90 + 10 = 360 seconds against 300. The short schedule moves this same block before class. | Keep the 30-second return and 50-second model. Give each partner 20 seconds each way in both rounds. Allow 90 seconds for the first scan, 10 to retrace and 30 to recheck up to ten misses. Above a third, lead everyone through the correction together. Children already checked vary the listener's position. Keep 10 seconds to hide aids. Total 30 + 50 + 40 + 90 + 10 + 30 + 40 + 10 = 300 seconds. |
| `courses/health-grades-k-to-2/u16-1/d080.md:18,50-52,59` | FIRM | one-adult | Item 1 sends the teacher first to children whose pencils are down. A child ready after the initial 45 seconds and checked first has 150 − 6 = 144 seconds before covering, with no assigned work. An explicit pass checked first leaves 147 seconds. The quiet drawing starts only during Clean-up. This exceeds the two-minute threshold on both schedules. Holding a continuation for unfinished work can extend the same gap. | After private verification, have each finished child cover that answer immediately and begin a quiet, unrelated drawing on the scrap already supplied. Continue or revise it until the next signal, including during any hold for unfinished answers. Keep later spaces and settings hidden. Resume the same drawing during Clean-up. |
| `courses/health-grades-k-to-2/u16-1/d080.md:18,30,50` | SOFT | timing | Item 1's maximum tally uses all 150 seconds at the printed rates, 30 × 3 + 20 × 3. Three additional seconds is tight for distinguishing the listener, event and need and recording a gap. The words “up to” allow a smaller tally. | Budget five additional seconds per answer for a first tally of up to 12 ready responses. The 30 verifications and 12 tallies take 90 + 60 = 150 seconds. Keep the remaining answers for the existing scan and later marking. |

**Counts:** 2 FIRM, 1 SOFT. Day 80: 2 FIRM, 1 SOFT.

**Data fixes for the lead:** None. The proposed changes preserve the existing `days.csv` block minutes and use materials already listed in `materials.csv`.

**For the layer above:** Revise `docs/courses/health-grades-k-to-2/u16-1.md:64,91` to make day 80's Warm-up an exception to the 45-second partner turns and carry the revised scan allocation above. Line 92 should allow verified children to cover early and begin the quiet drawing. The five-minute Warm-up and 13-minute assessment in `s16.md:69` can stand.

**Checked / not checked:**

- Checked the 30-minute weekly and twice-weekly schedules, the 20-minute period with adjoining five-minute blocks, the one-child home schedule and the separately supervised ordinary sort.
- Checked the assessment intervals, collection, folds, 40-answer scan, face check, partner response, private retry and 38-minute marking allocation.
- Checked the B, D and E repairs from day 79, all five post-assessment error branches, persistent misses, delayed sittings and private returns. The first return fits 30 + 30 + 90 + 30 + 60 + 60 = 300 seconds.
- Checked named materials against the ledger and existing source pages, including reused pieces. No additional physical safety fault identified.
- Ran the read-only course shape command. Mechanical gates, question and key review, and independent hand-off review were outside this reader's assignment. Timing estimates use the brief's rates and the printed schedules. No classroom trial or external factual review was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: pass)

I read Day 80, the section pieces, the plans above it, the relevant ledger rows and Day 79’s teaching. All four assessment items use new situations, have identifiable prior teaching and accept equivalent correct responses. The staged reveals protect earlier answers. I found no FIRM question, key, source or safety fault. The day is ready for the final read within my assigned scope.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/health-grades-k-to-2/u16-1/d080.md:88-89` | SOFT | key | The home retry says “Try Jo's step.” followed by “Expect it.” The adult gets no observable example of a successful retry. This is unscored rehearsal, so the omission does not invalidate the assessment. | Replace “Expect it.” with “Look for the step you modeled, such as moving Jo to another trusted adult.” |

Counts: 0 FIRM, 1 SOFT. Day 80: 0 FIRM, 1 SOFT.

Data fixes for the lead: none

For the layer above: none

Checked / not checked:

- Checked the scripted Warm-up, signal response, four independent assessment items, private face check, partner response, private retry, home equivalents and ordinary alternative activity.
- Traced `s16-E1` to `d079.md:48-60`, `s16-E2` to `d079.md:42-54`, `s16-E3` to `d079.md:38` and `s16-E4` to `d079.md:54-60,99`. Checked the corresponding home teaching at `d079.md:88-90`.
- Compared the prompts with `items.csv:852-855`, `wrongs.csv:725-730` and `parts.csv:71-74`. Checked the titles, spoken setups, scripts, prior responses, answer spaces, adult-only keys and SVG drawing code for answers given away.
- Verified the instructional claims in source rows 16A to 16C against [NHES 2024](https://shapeamerica.org/standards/health/new-he-standards/), [CDC HECAT 2021, CHE-11](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_che.pdf#page=11) and [Utah elementary prevention standards, point 7](https://schools.utah.gov/prevention/_childsexualabuseandhumantraffickingprevention/Minimum%20Standards%20for%20Elementary%20Student%20Instructional%20Materials.pdf#page=4).
- Cross-checked disclosure and support guidance against [AIFS](https://aifs.gov.au/resources/practice-guides/responding-children-and-young-peoples-disclosures-abuse), [Child Welfare Information Gateway](https://artifacts.childwelfare.gov/public/documents/what-is-child-abuse-neglect-recognizing-signs-symptoms.pdf?VersionId=09Onrqkk1hD1tkCnyOFJs4EZDRjNHdTZ#page=5), [educator reporting guidance](https://www.nea.org/nea-today/all-news-articles/understanding-your-duty-mandatory-reporter), [Childhelp](https://childhelphotline.org/) and [988 Lifeline](https://988lifeline.org/). Local procedures remain unverified. No finding rests on memory.
- Read the course shape. Mechanical gates, timing and handoff audits were left to the other readers as assigned. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

Read Day 80 against the complete section and unit plans, all ten section pieces, the relevant course rules and CSV rows, and the handoffs from Day 79 and into Day 81. The classroom assessment, private returns and separate repair windows carry the planned work. The home version loses the requirement to retry the particular step the child missed. One FIRM remains.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/health-grades-k-to-2/u16-1/d080.md:87-89` | FIRM | handoff | `s16.md:71` requires the adult teaching one child to read the response privately and retry its missed step. `u16-1.md:121` repeats that promise after all four items. The home instructions say only “Model a pickup step” and “Expect it.” A child who missed only the no-blame item could rehearse the printed request for help in `lines.md:41` and finish without addressing that miss. The home view supplies the assessment answers but omits the classroom repair directions. | Replace the retry directions with “Model one missed step at pickup (3).” and **Say.** “Try again.” Expect that step. In line 87 replace “using panel 2” with “(panel 2)” and “Read aloud (20 minutes)” with “Read aloud (20).” The revised block counts 170 words using `lesson.words()`. |
| `courses/health-grades-k-to-2/u17-1/d081.md:30` | SOFT | handoff | The receiving page acknowledges the private return outside Unit 17 but omits its allocation and item IDs. `d080.md:103-109` and `handbacks.csv:389-392` preserve the actual appointment and repair minutes, so the return has a place. The Day 81 reminder alone gives a teacher less information than those records. | Replace the reminder with “Return day 80's assessment (s16-E1 through s16-E4) privately the school day after the check, outside this unit. Allow one minute if secure, otherwise five minutes per remaining gap, up to four windows. Repeat persistent letters separately the next school day.” Preserve the existing leave-out and boundary preparation directions. |

Counts: 1 FIRM, 1 SOFT. Day 80: 1 FIRM, 1 SOFT, including its receiving-page reminder.

Data fixes for the lead: none.

For the layer above: `docs/courses/health-grades-k-to-2/u16-1.md:24` says to mark help only on a successful prompted retry. `s16.md:45`, `frame.md:73-74`, `record.md:27` and `d080.md:101` also include an inconsistent step. Replace the section plan's last scoring instruction with “Mark shown with help for an inconsistent step or a successful prompted retry. Keep the independent evidence separately.” The day follows the higher rule correctly.

Checked / not checked:

- Traced all six classroom parts, their minutes, the assessment exception, the written rehearsal, the pressure card, the help-card withdrawal, the private face check and the unscored retry. The section plan and day agree on the part sequence and `drop_first`.
- Matched `s16-E1` through `s16-E4` across the teacher, student and home pages, assessment rows, response spaces and record. The section's wording for items 2 and 3 differs slightly from the unit's wording but preserves the assessed moves.
- Traced Day 79 errors B, D and E into the rehearsal and separate preceding windows. Traced assessment errors A through E into the immediate response, separate remaining-gap windows and next-school-day retries. Checked delayed completion, absences, covered returns and separation from Units 17 and the Day 84 groups.
- Checked the materials, supervised alternative activity, short schedule, twice-weekly schedule and shifted return when Unit 17 is omitted.
- Both requested `dayshape.py` reports completed with zero exceptions. The Check engine has its own exemptions under `ENGINES.md:107`.
- The filtered `lesson.py check` stopped because the sandbox supplied no usable temporary directory. `frame.py check health-grades-k-to-2` passed with zero failures. The equivalent section-only `lesson_course.py` check with Chrome disabled reported zero failures across both days and all ten pieces. Printed side counts remain unchecked.
- The lesson check's Day 84 NOTE is informational. Day 80 explicitly excludes its repairs from Day 84.
- Independent timing and question-quality reviews belong to the other readers. No outside factual determination was needed for this handoff read. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:health-grades-k-to-2:80": {"courses/health-grades-k-to-2/u16-1/d080.md": "f88084a74adc31bc"}} -->
