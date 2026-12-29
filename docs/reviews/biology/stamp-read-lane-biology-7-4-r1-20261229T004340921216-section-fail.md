STATUS: FAIL
Line: section biology 7.4

## Reader: clock (its own verdict: fail)

I read the complete section plan, all five pieces, the unit plan, the applicable course rules and the relevant ledger rows. I walked the schedule for 30 students with one teacher, including the combined day 109 and 110. The six speaking rounds fit. The plan leaves no collection time after drafting, and the combined schedule needs a workable arrangement for the private comparison and the denominator repair.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u07-4.md:192, 62, 184 | FIRM | timing | The fold-in leaves no student time for the day 109 denominator repair. The full receiving day uses 5 + 4 + 5 + 31 + 5 = 50 minutes. E109 comes last. The extra 30 × 20 seconds = 10 minutes after class cover teacher marking only. The five-minute G repair in `handbacks.csv:154` still needs students present before independent transfer. | Use the 45-minute receiving schedule with both timeline repairs, 30 minutes of uninterrupted talks and five minutes for E109. Reserve the remaining five minutes for everyone to attempt P110-1 privately and check the denominators against a covered comparison after submitting E109. Give the individual marked slips back in closed folders before the sitting. Specify this alternate route in the ledger and both day pages. |
| docs/courses/biology/u07-4.md:192; courses/biology/u07-4/private.md:9-19 | FIRM | one-adult | The folded route gives each group one comparison. In rounds 1 and 2, four groups totaling 20 students need individual originals followed by private comparisons. In rounds 3 and 4 another ten do. The teacher is occupied for 6 × 5 × 60 = 1,800 of 1,800 seconds. There is no available collection or distribution interval, and the individual comparison requires the original to be submitted first. Day 109 stages only one blank half sheet per student, needed for E109. | Before class, stage 30 numbered E110 sheets, 30 individually folded comparisons, separate correction paper and sealed original pockets alongside E109. Give students a silent submission procedure at the round boundary. Include the procedure and the replacement for the displaced source-check rounds on day 109. Keep the posted question and listening schedule unchanged. |
| docs/courses/biology/u07-4.md:123; courses/biology/u07-4/d107.md:57-59 | FIRM | timing | On the repair path the five-minute group and the protected thirteen minutes of drafting consume 300 + 780 = 1,080 seconds of 1,080. Collecting afterward, even at five seconds for each of six rows, requires another 30 seconds. Dropping Share on the short day leaves the same problem. | Have students close the numbered drafts in their folders as they finish. During the first minute of independent E107 writing, have the teacher collect the closed folders by row. Keep the exit slips separate and preserve all thirteen drafting minutes. |
| docs/courses/biology/u07-4.md:165-169; courses/biology/u07-4/listening.md:11-44 | SOFT | timing | The speaking schedule has zero transition allowance. Thirty consecutive 60-second turns occupy all 1,800 seconds. The seated order and prepared grid make this possible, provided the teacher records the phrase and three judgments within each turn. | Specify a visible turn signal, have the next speaker ready and use a pre-numbered grid with the three quick marks. Separate the individual rows for filing after class. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead:

- `data/plans/biology/handbacks.csv:154`, row `109,110,s07-X109`. Add the combined-day exception to `note`, specifying the five-minute private denominator comparison after E109 and the closed-folder return before day 111.
- `data/plans/biology/materials.csv:147`, `Private comparison`. Add day 109 to `used_days` for the fold-in. Specify one individually folded copy per student, with a separate original and correction.
- `materials.csv:131`, `Evolution notebook`. Add the second numbered half slip and separate original and correction pockets for the combined day.

For the layer above: none. The unit and scope and sequence protect the communication performance and permit a brief reconciliation in the receiving day. Those requirements can be met without borrowing assessment minutes.

For the layers below: Carry the three section fixes into days 107, 109 and 110. The additional day-level timing faults are listed below.

Checked / not checked:

- Checked all five section pieces, all five day budgets, the six groups' round assignments, conditional repairs, paper availability and the combined schedule.
- Checked the applicable unit, course, lesson and engine rules against the materials and hand-back rows.
- The fold-in assigns each group a speaking round, two uninterrupted E110 rounds and a separate reconciliation round without a collision.
- Mechanical gates, independent answer checks and the wider hand-off review were left to the other readers as directed. No outside research was required for this timing and materials read.
- Timing estimates are desk calculations using the brief's rates, with no classroom trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all five supporting pieces, the unit plan, the relevant course rules and data, and the earlier teaching and student records needed to solve the questions. The section is not ready for the final read. Two exit questions disclose or omit part of what their keys demand. The retained oral assessment also allows later speakers to reproduce another student's answer to the same scored question.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u07-4.md:30-32` | FIRM | key | E107 requests a quantitative inference. The key in `items.csv:607` requires a supported branch. “D and F differ at eight fewer sites than D and J” is a correct quantitative inference replacing the unsupported sentence, but fails that requirement. This breaks lessons.txt 41 and 57. | Replace the final instruction with “Replace the unsupported sentence with an inference about shared ancestry. Use a numerical comparison to support it.” Keep the existing scoring requirement. |
| `docs/courses/biology/u07-4.md:54-58` | FIRM | key | E110 supplies the measurement design it claims to assess. The stem names repeated trait distributions and supplied gene frequencies across surfaces. Repeating those words satisfies the measurement requirement in `items.csv:610`. Unit plan `s07.md:122` asks students to devise a measurable test and reserves those measures for the key. This breaks lessons.txt 55. | End the stem with “Build one labeled model connecting ancestry to the four factors. Include a measurable test of adaptation across the two surfaces.” Retain both measures and the repeated comparison in the key. Clarify that students propose measurements without calculating gene frequencies. |
| `docs/courses/biology/u07-4.md:42-46,169` | FIRM | key | The question about mapping and a matched pressure test earns a separate point under `s07.md:94`. All five speakers answer the identical posted question while the other four listen. Speakers two through five can repeat an earlier speaker's complete answer. Holding teacher feedback does not prevent this. The listening grid records the spoken response but no independently committed answer. This breaks the same-question rule and lessons.txt 39. | Before anyone speaks, have every learner independently record the proposed comparison and the mapping limitation on their numbered draft. Secure that answer before the first talk. Require each speaker to explain their own recorded proposal. Add a field to `listening.md:13` for agreement with the prior response and retain both records together. |
| `docs/courses/biology/u07-4.md:48-50` | SOFT | key | E109 explicitly requests both fractions, but the section's sample gives only percentages. The data key correctly supplies both fractions. The section allows equivalent comparisons, so this does not establish a wrong scoring decision. | Give the sample as “The shared support suggests common ancestry. The curved share fell from 9/15 (60%) to 16/32 (50%) even though the count rose.” |

Counts: 3 FIRM, 1 SOFT

**Data fixes for the lead**

- `items.csv:607`, `s07-X107`, replace the final sentence of `stem` with the wording above.
- `items.csv:610`, `s07-X110`, replace the final sentence of `stem` with the wording above. In `steps`, require an explanation of what pattern across generations would support the proposed adaptation.
- `items.csv:630-631`, `s07-P107-1` and `s07-E5`, specify that the spoken pressure response must explain the learner's independently recorded comparison. Preserve both existing points. The developmental-record correction is detailed in the days report.
- `materials.csv:145-146`, add the independent pressure response to the records retained with each portfolio and listening row.

**For the layer above**

None. The unit plan already requires a quantitative revision supporting ancestry, a student-designed measurable test and an individual spoken response. The fixes preserve those demands.

**For the layers below**

The days report identifies repeated answers in practice, a developmental-record error in the portfolio key, a missing diagram for a repair, and a home question missing its evidence. Apply the three section corrections to the corresponding day and home activities too.

**Checked / not checked**

- Checked `u07-4.md`, `opener.md`, `report.md`, `portfolio.md`, `listening.md` and `private.md` in full. Checked the drawing code and the report's nine and three blocks, which correctly represent 27 and nine surviving young.
- Checked the assigned sequence and joint records against `s07.md:186-189`. The DNA difference counts are 1, 2 and 3. The amino acid difference counts are 0, 2 and 2.
- Verified the fish evidence against [Colosimo and colleagues, 2004](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020109). The reported inheritance association does not establish a particular lake pressure.
- Verified the scientific distinctions against [A Framework for K-12 Science Education, chapter 6](https://www.nationalacademies.org/read/13165/chapter/10). The specific [Evolution Resources](https://www.nationalacademies.org/evolution-resources) page in source row B7-3 appeared in search results but could not be opened directly. Browser check remains for that page.
- The invented cases rest on the supplied records. The section's anticipated misconceptions are marked from memory in the plan. No FIRM finding relies on memory.
- Ran the read-only course shape command. Mechanical gates, timing and handoff audits were excluded by the narrowed assignment. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

Read the complete section plan, all five pieces, the unit plan, the relevant course rules and ledger rows, and the sending and receiving pages. The section preserves the main communication performance and its scoring sequence. Four FIRM findings remain, involving the day 106 engine order, an incoming retry, separate second attempts and the shorter calendar. The section is not ready for the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u07-4.md:98-101` | FIRM | mechanical | 1. Both verbose shape reports flag day 106. Share precedes On your own in the plan and `d106.md:57-63`. The investigation order in `DEFAULTS.md:6` puts Share afterward. Simply moving the repair would break the incoming promise in `u07-3.md:67,172`. | Combine the nine-minute Together and the five-minute guided contrast into a 14-minute Together, with the contrast in its final five minutes. Keep the optional heading exchange when F is clear. Update the day, drop instruction, sending references and handback location together. Preserve all 14 independent minutes. |
| `docs/courses/biology/u07-4.md:96-97` | FIRM | handoff | 2. `u07-3.md:172`, `d105.md:95` and `handbacks.csv:189` explicitly send unresolved H to the first two minutes of day 106 Launch on both paths. The receiving plan and `d106.md:43-49,87` omit `s07-P105-6`. The five-minute initial H contrast is present, but its promised second attempt has zero allocated minutes. | Insert the existing spoken choice from the day 105 folder at the start of Launch on both paths. Allow 30 seconds to choose and 90 seconds to scan. Others preview nectar counts. Supply the prepared headings during the subsequent model, as the sending page specifies. Keep F separate. |
| `docs/courses/biology/u07-4.md:162-165` | FIRM | handoff | 3. E108 can show C and D separately (`wrongs.csv:665-666`). The plan provides their first repairs separately, but the only subsequent provision is one shared minute checking the repaired timeline. `d109.md:56` checks dates, with no distinct second attempt testing transmission under common care. A learner still missing both has no separate second opportunity for each, contrary to `lessons.txt:9,26`. | Give each unresolved letter a separate independent follow-up with a named interval on both paths. For C, check whether a new form was present before a shortage. For D, check transmission using a different inherited feature and an acquired change under common care. Record each result separately. Preserve the speaking rounds and exit. |
| `docs/courses/biology/u07-4.md:192` | FIRM | handoff | 4. The fold-in protects the talks and assigns the snail task, but loses the complete G handback promised in `handbacks.csv:154` and `u07-4.md:184,187`. Its ten minutes are teacher marking time, 30 × 20 seconds. “Return privately before the sitting” allocates no student minutes to compare denominators or retry. The regular receiving lesson disappears. The fold-in also gives one folded comparison per group where `materials.csv:147` specifies one per student. | Specify a supervised five-minute denominator return and a separate retry opportunity before the sitting on the folded calendar, with the actual interval and receiving location named. Protect all 50 assessment minutes. Prepare one covered comparison per student. Carry the complete alternate schedule into the receiving teacher pages, including the two exits and separate filing. |

**Counts:** 4 FIRM, 0 SOFT.

**Data fixes for the lead:**

- `handbacks.csv:149` change `where` from `Share` to `Together` for the five-minute F contrast if adopting finding 1. Change the final sentence of the note at row 189 to “Leave the last five minutes of Together for F.” Retain its two-minute Launch retry.
- `handbacks.csv:152-153` retain the separate five-minute C and D repairs. Record the separate follow-up locations and minutes established by finding 3. Add the corresponding fresh practice rows to `items.csv` and `wrongs.csv`.
- `handbacks.csv:154` retain the normal day 110 return and add the alternate-calendar return and retry arrangements to the note. Preserve the canonical day numbering.
- `materials.csv:147` retain `per=student`. Add the alternate-calendar use to its note.

**For the layer above:** None. The scope's fold-in at `scope-and-sequence.md:269,274` and the unit's protected communication time at `s07.md:28,212` can stand. The section must describe the missing alternate handback. Coordinate finding 1 with the sending references in `u07-3.md:172` and `d105.md:95`.

**For the layers below:** Carry findings 1 and 2 into day 106, finding 3 into day 109, and finding 4 into the folded schedule for days 109 and 110. The days report identifies additional receiving-page faults. Shared findings are counted once here.

**Checked / not checked:**

- Read `u07-4.md` and the opener, report, portfolio, listening grid and private comparison in full. Traced the unit's retained evidence, section commitments, paper routes, alternate schedules and error letters against the relevant CSV rows.
- Verified that the five exit stems agree with their section-plan wording apart from the practice label. The retained question matches `portfolio.md:15` and `items.csv:630`. The three private comparison prompts match their item rows.
- Both verbose shape reports flagged day 106. The frame check passed with zero failures.
- The ordinary lesson check encountered an unavailable temporary directory. The read-only rerun without browser printing returned zero failures for all five pieces and five days. The section-specific checker independently returned zero failures. Printed pagination and slip fit remain unchecked.
- This was a cold promises and handoffs read. No outside factual research or memory-derived claims were needed. The separate timing and question-quality reviews were outside this assignment.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:7.4": {"courses/biology/u07-4/listening.md": "a7a3b3837ea684eb", "courses/biology/u07-4/opener.md": "1f5594a722828d86", "courses/biology/u07-4/portfolio.md": "1e648a5dfc3ab2ea", "courses/biology/u07-4/private.md": "3e45b2ee6e9ad799", "courses/biology/u07-4/report.md": "51edc59e2d64f3bd", "docs/courses/biology/u07-4.md": "e9e1f39819a0b596"}} -->
