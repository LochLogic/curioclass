STATUS: FAIL  
Line: days english-language-arts-grade-7 61-63

I read days 61, 62 and 63 in order, including their teacher and student pages, home versions, shorter routes, all thirteen item rows, the matching wrong-answer rows, the anchor passages and the relevant adjacent-day instructions. All three classroom lessons follow the text engine and have credible independent-work and exit blocks. Two home routes lose necessary instructions or materials. The section-level faults identified above are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d061.md:65–74 | FIRM | lost | The home reader is told to read with “the pauses above.” The generated home view contains only the At home block and named items (`scripts/lesson.py:2556–2560,2599–2606`). The pauses identifying the danger to James, deaths and enslavement are absent. The home route also omits the compelling question required by `s03.md:11–12` and the day 61 goal. | In Start, ask the unit credit question after the leads. In Read, name Rowan 3 and 5 and Arden 2 and 5, with the risk, deaths, enslavement and Boston cues. Allocate ten minutes to reading, five to those pauses and one to P61-2 within the existing sixteen minutes. |
| d063.md:69–77 | FIRM | lost | The parent must give “the edit and assigned lines” and reveal a storage entry. The generated home view supplies the question and answer but neither the editorial sentences nor the exact delayed definition or sentence restriction. The classroom print instructions at line 15 do not appear in that view. E63 cannot be administered as prescribed from the home instructions. | Name the Proposed edit and Delayed entry sheets in Swap. Direct the parent to prepare the edit on the slip, open Arden 10 and only Rowan 9 sentence three, keep the entry out of sight, preserve the first guess, and reveal the exact entry after four minutes. Include the wording in the parent-only directions if the pieces cannot accompany the home page. |
| d061.md:45 | SOFT | content | The fifteen-second chart model names five headings but supplies no completed comparison. The unit's retrieval response at `s03.md:50` calls for a two-column comparison model when a reader misses. | Prepare a separate two-column example using the previous day's sources. Reveal it briefly and trace one selection to its location in each column. Keep both current leads available for independent charting. |
| d062.md:33 | SOFT | content | The review definitions paraphrase the ledger entries for selection and context, despite the brief's word-for-word agreement requirement. The meanings remain sound. | Use “what an author chooses to include” and “nearby words that help settle a meaning,” matching ledger rows 842 and 848. |
| d063.md:45 | SOFT | content | The exposure model successfully links a definition to the summer example. It leaves the wrong side of error W's planned contrast implicit (`s03.md:210`). | First show the definition alone and ask what remains unexplained. Then add the existing sentence about why a summer without illness might establish little. |
| d063.md:61,91 | SOFT | key | The unit's E63 answer requires the abundant force of “lavish.” The item sample says only that the praise sounds enthusiastic, which could encourage credit for naming enthusiasm without explaining intensity. | Add “abundant” or “generous in amount” to the meeting sample and distinguish intensity from positive attitude in the marking cue. Accept equivalent supported interpretations. |

Counts: 2 FIRM, 4 SOFT

- Day 61: 1 FIRM, 1 SOFT
- Day 62: 0 FIRM, 1 SOFT
- Day 63: 1 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv:332`, `s03-X63`: In both `answer` and the meeting portion of `samples`, replace “Lavish praise sounds as enthusiastic as extraordinary” with “Lavish suggests abundant praise and sounds enthusiastic, like extraordinary.” Preserve the existing practical clarification, alternate supported effects and item ID.
- The wordlist and repair-routing changes are recorded in the section report.

For the layer above: See the section report for the competing repair directions and the E63 invented-stimulus rule. No additional change to the three `days.csv` goals is needed.

Checked / not checked:

- **Day 61 engine.** Retrieval at lines 29–33, `Show: mark the page` and teacher response at 45, independent reading and the day 60 group at 47–49, individual E61 at 55–57, and return instructions at 88–90. Day 62 receives the slips at lines 25–33.
- **Day 62 engine.** Retrieval at lines 29–35, `Show: jot` and response at 47, reading and deferred group at 51–53, E62 at 61–63, and the handoff at 90–92. Day 63 receives both named error priorities at lines 29–33 and 51.
- **Day 63 engine.** Retrieval at lines 29–33, `Show: jot` and response at 43, independent note and sentence work at 49–53, E63 at 59–61, and return at 89–91. Day 64 lines 31 and 51 provide the A, B and W repair opportunities.

**Timing and one-adult check**

| Day | Full route | 40-minute route | One-adult arithmetic |
|---|---|---|---|
| 61 | 4 + 3 + 19 + 15 + 5 + 4 = 50 | 3 + 2 + 2 + 15 + 12 + 3 + 3 = 40 | The chart check takes 15 + 30 + 60 + 15 = 120 seconds. Reading-group work, conferences and movement take 5 + 8 + 2 = 15 minutes. Fifteen pairs work concurrently. |
| 62 | 6 + 4 + 8 + 15 + 13 + 4 = 50 | 6 + 3 + 6 + 15 + 6 + 4 = 40 | The teacher scans thirty labels in thirty seconds and thirty short phrases in ninety seconds. The reading block allows 5 + 7 + 3 = 15 minutes. Paired work takes 5 + 2 + 2 + 4 = 13 minutes. |
| 63 | 8 + 3 + 10 + 17 + 6 + 6 = 50 | 8 + 3 + 8 + 15 + 6 = 40 | The guided group leaves twelve solo minutes, or ten on the shorter route. Thirty completion checks at two seconds take sixty seconds during annotation. The exit takes 2 + 2 + 1.5 + 0.5 = 6 minutes. |

- The day 61 short route leaves ten minutes for 1,200 words after the five-minute group, exactly the course's 120-word-per-minute planning allowance. The two-minute day 63 read-aloud contains 224 counted words. These estimates leave little margin but do not demonstrate an impossible schedule.
- The day 61, 62 and 63 home totals are 40, 36 and 36 minutes. The proposed home fixes fit their existing allocations. Marking is thirty slips at twenty seconds each, ten minutes per day. Preparation is listed at ten, eight and eight minutes. Copier speed, physical transitions and actual marking speed remain untested.
- `lesson.words()` gives student frames plus all practice and exit stems of 79, 92 and 97 words respectively. Including the applicable blank sheets, delayed entry, reference headings and makeup prompts still leaves each below 400. Long anchor readings are governed separately by LESSON-DAY.md:21.

**Exit teaching and answer inspection**

| Item | Where taught | Where checked for a supplied answer | Result |
|---|---|---|---|
| E61, `s03-X61` | d061.md:31–39,45,53. The leads introduce selection, credit and interpretation. The chart locates evidence. | Both articles, especially their paragraph 11 endings, the lead prompts, chart, spoken model, supports and home directions. | The endings supply the evidence. Students must construct the contrast. No prior worked answer to the paired question was found. |
| E62, `s03-X62` | d001.md:40–46, d061.md:37–39, d062.md:39–49,57–59. Students distinguish direct statements from inference and locate supporting details. | Both paragraph 7s, the summer model, tapping example, previously retained chart, partner directions and exit prompt. | Arden explicitly discusses organization. Students still have to infer the authors' differing priorities across both accounts and select several details. No complete comparison is supplied. |
| E63, `s03-X63` | d063.md:33,37,41–45,51–57,87. The lesson teaches contextual medical senses, figurative language, attitude, substitution and reference use. | Arden 10, Rowan 9 sentence three, Proposed edit, Word notes, practice glossary, delayed definition and teacher language. | The classroom route preserves the first inference before the entry. The student must explain the practical effect of storage without cooling. No worked answer to the same edit was found. The home administration defect is listed above. |

- Checked all ten practice questions against their cited passages and teaching sequence. No key was found that excludes a defensible correct answer.
- Verified the protection senses against the [CDC Vaccine Glossary](https://www.cdc.gov/vaccines/glossary/), storage history against the [WHO vaccination history](https://www.who.int/news-room/spotlight/history-of-vaccination/history-of-smallpox-vaccination), and the delayed entry against the [refrigeration dictionary entry](https://www.merriam-webster.com/dictionary/refrigeration). The remaining historical checks are linked in the section report.
- Confirmed that no classroom task requires disclosure of family vaccination choices, reenactment of illness or handling of medical materials. No instructional picture required factual correction.
- Both requested `dayshape.py` reports completed with no findings for days 61–63. `frame.py check` returned zero failures.
- `lesson.py check` stopped with `FileNotFoundError: No usable temporary directory found` in the read-only sandbox. Direct `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` checks returned no failures for these files. The three day checks produced only informational notes concerning kit number 21. Printed fit was not checked.
- All conclusions rest on the current files, the linked sources and the stated planning arithmetic. No classroom performance claim rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:61": {"courses/english-language-arts-grade-7/u03-1/d061.md": "980cc4e1ca68d556"}, "day:english-language-arts-grade-7:62": {"courses/english-language-arts-grade-7/u03-1/d062.md": "a69dd383417d41a1"}, "day:english-language-arts-grade-7:63": {"courses/english-language-arts-grade-7/u03-1/d063.md": "d1479fe6630891fc"}} -->
