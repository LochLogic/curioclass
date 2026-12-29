STATUS: FAIL  
Line: days us-history-i 60-64

I read days 60 through 64 in full and in order, followed their item references, checked the incoming work from days 53, 55, 56 and 59, and traced the outgoing promises into days 65, 68, 70 and 71. All five days run the sources engine in substance. One named repair is lost at the section boundary. The two assessment faults originating in the section materials are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d064.md:86`, receiving `u04-5/d065.md:34,50` | FIRM | handoff | Day 64 promises a five-minute draft contrast for V or H and one changed lodging retry. `handbacks.csv:157,176` explicitly routes the room request for V and wet coats for H. Day 65's warm-up gives only the actor-and-condition branch. Its independent part names V and H, but `s04-P65-6` asks about the original log and supplies neither changed detail. Day 65's materials and references also omit the day 64 teacher page containing the two variations. This breaks `LESSON-DAY.md:145–158` and the named-repair rule. | On day 65 retain the two-minute return, one-minute retrieval and five-minute repair. Branch the repair between linking an action to a reason for V and rejecting an unsupported intention for H. In chart minutes 1 to 5 deliver exactly one assigned room-request or wet-coats retry from `s04-P64-6` or `s04-P64-7`. Explicitly retain the day 64 teacher page and reference it in the receiving instructions. Use the existing chart work for peers. Replace the generic retry rather than adding a second one. |
| `d060.md:58`, `sources-60.md:18` | SOFT | key | The partner question asks whether the volume date establishes Adams’s interview year. The source summary already says “Exact year unknown.” Students still have to explain the different headings, so the reasoning remains assessable. | Remove the editorial sentence from the student summary. Keep the collection range, volume date and actual interview heading, and retain the explanation in the key. |
| `d061.md:50–54`, `items.csv:726` | SOFT | content | The AB retry says the editor shortened a memory of sharing a book and asks what evidence remains. It never presents the shortened account itself. The keyed answer largely repeats the description. A reader can reasonably ask which detail actually survived. | Give a short surviving sentence attributed to the narrator, identify it as an edited extract and ask what limited claim it supports and what remains uncertain. Keep the changed case within the existing retry interval. |
| `d061.md:38,50–54` | SOFT | timing | The longest route needs an explicit reading allocation. The eleven-minute planning interval includes four candidates, scholarly context, a gap, a search lead and three additional comparisons on d, with a retry for flagged readers. The arithmetic leaves little margin, although the directions permit phrases and the ten writing minutes require a beginning. | Read the common directions aloud as specified in the section report. Tell flagged readers to enter compact phrases directly in the retained four-row grid, treating the comparison of the fourth candidate as a selection decision. Keep the eleven planning minutes and ten writing minutes. |
| `d062.md:76–79` | SOFT | ladder | The classroom explicitly defines resistance and the imposed restriction at lines 40–42. The home explanation moves from surveillance and the inch comparison to the errand without explicitly connecting literacy to resistance. The saved texts and parent key still make the task possible. | Add “His enslaver’s household tried to stop his learning. A choice that challenged that restriction could be resistance.” Keep the shipyard strategy for the exit. |
| `d063.md:44–46`, `sources-63.md:12–18` | SOFT | engine | The Together check asks students to distinguish reporting voices, but all five survey entries are historical summaries under the same credit. Classifying the remaining four cannot reveal much about distinguishing an official's words from a participant’s testimony. Every student does show a response and the teacher acts on it, so I2 holds. | Have students also mark which of the two covered-after-use Lowell summaries represents a participant and which comes from the employer's side. Check those marks before covering the worked comparison and starting the independent file. Preserve the full survey and fresh ticket pairs. |

**Counts:** 1 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 60 | 0 | 1 |
| 61 | 0 | 2 |
| 62 | 0 | 1 |
| 63 | 0 | 1 |
| 64 | 1 | 0 |
| **Total** | **1** | **5** |

**Data fixes for the lead:**

- Preserve `handbacks.csv:157,176`. Their routing is correct. Align the receiving day with those rows.
- `items.csv`, `s04-P65-6`, row 693. Retain its stable ID. Make the teacher-directed retry use the assigned variation from day 64, with V requiring an inference about actively seeking shelter from the request and H distinguishing wet clothing from evidence of the reason for flight. Align its `stem`, `answer`, `steps`, `samples` and corresponding `wrongs.csv` entry, or retain the generic item as the draft contrast and explicitly route the two existing changed items during chart work.
- If taking the AB improvement, update `s04-P61-10` in `items.csv:726` and the matching `wrongs.csv:751` correction to match the actual surviving sentence.
- No changes to `days.csv`, `parts.csv` or the day 64 draft handbacks.

**For the layer above:** none beyond the two findings already reported against section 4.4. The unit's required practice, written feedback, revision and eventual scoring fit the existing days.

**Checked / not checked:**

- `dayshape.py shape --course us-history-i` gives the sources engine, a 50-minute block, `Show:` in Together and a 13-minute independent floor. Both verbose shape reports passed. The section blocks and day headings agree on roles, minutes, engine and first cut.
- `lesson.py check` initially stopped for lack of a writable temporary directory. Its no-browser rerun reported zero failures on all five days and 26 pieces, with a global exit of 1. The four local NOTE lines concern header numbers 21 and 70. The headers agree. `frame.py check us-history-i` passed. Physical print fit was not checked.
- Teacher prose counts were 739, 746, 711, 750 and 711 words. Home blocks were 119, 137, 98, 94 and 118 words, with 36, 40, 37, 39 and 40 minutes respectively. All meet `DEFAULTS.md`.
- The following arithmetic includes the normal day and the short route. Every short route removes the five-minute Partners block and retains the exit and repair.

| Day | Parts in order, minutes | Full / short | Independent work | Retrieval and Together checks |
|---|---|---|---|---|
| 60 | 10 + 7 + 6 + 15 + 5 + 7 | 50 / 45 | 15, including one individual retry where needed | Attendance comparison, 30 × 5 seconds = 150 seconds. Interview roles, 30 × 3 = 90 seconds. Reread the instruction or cue individual readers. |
| 61 | 9 + 3 + 5 + 22 + 5 + 6 | 50 / 45 | 1 swap + 11 planning + 10 writing | Sponsor and outside check, 30 × 5 = 150 seconds. Source entries, 30 × 3 = 90 seconds. Retrace the author credit or cue individual readers. |
| 62 | 9 + 7 + 6 + 16 + 5 + 7 | 50 / 45 | 5 reading and retry + 11 writing | Claim and reason, 30 × 3 = 90 seconds. Initiated action, 30 × 3 = 90 seconds. Reread the sentence or check its subject. |
| 63 | 8 + 5 + 6 + 19 + 5 + 7 | 50 / 45 | 1 swap + 8 reading + 10 notes and opening | Audience clue, 30 × 3 = 90 seconds. Survey attribution, 30 × 3 = 90 seconds. Retrace the credit or cue the heading. |
| 64 | 6 + 4 + 30 + 5 + 5 | 50 / 45 | 5 context + 20 evidence + 5 conclusion and marking | Unsupported motive, 30 × 2 = 60 seconds within the repair. Maker labels, 30 × 3 = 90 seconds. Retrace a source heading or prompt individual readers. |

- Fifteen simultaneous pairs have 1 + 1 + 3 = 5 minutes. The maximum private retry scan takes 30 × 6 seconds = 180 seconds in minutes 3 to 5. Main-task scans take 180 seconds on days 60 to 63 and 300 seconds on day 64. They occur during separate writing intervals. There is little slack at maximum retry participation, but no demonstrated impossible one-adult interval.
- Exit distribution, individual response and collection take 1 + 5 + 1, 1 + 4 + 1, 1 + 5 + 1, 1 + 5 + 1 and 1 + 3 + 1 minutes respectively. Daily sorting is 30 × 20 seconds = 10 minutes. Day 64 adds 30 × 2 = 60 minutes for written draft feedback, giving the stated 70 minutes. The first two minutes of day 65 return both papers. Day 68 protects eight revision minutes, and day 70 scores the revision alone.
- Checked incoming certificate 8, lender risk, day 56's question and menu, the day 53 chronology and the saved day 62 passages. The numbered folders, separate tickets, retained evidence, alternative files and ordinary paper supplies support the work. The cutter is a preparation tool. No required student disclosure, reenactment or unsafe movement was found.
- The following traces cover each scored exit and the collected draft. I checked the student-facing files, spoken teaching, home directions, retained materials and relevant earlier unit examples for supplied answers.

| Item | Where taught | Answer search and result |
|---|---|---|
| `s04-X60` | `d060.md:38–48,52–54` teaches recollection, recording, segregation, editorial influence and a way to check a claim. | `sources-60.md:10–20`, `d060.md:70–77,99–113`, `ticket-60.md:10–14`. Byrd and Adams provide practice. Everette’s task and the recorder's specific framing remain fresh. |
| `s04-X61` | `d061.md:32,38–46,50–54` teaches outside checking, shared origins, usefulness, provenance and missing perspectives. | `sources-61.md`, all five reform files, the saved menu and surveys, `d061.md:70–77,99–111`, `ticket-61.md:10–14`. The speaker transport decision is new. The diary supplies evidence without supplying the requested judgment or missing witness. |
| `s04-X62` | `d062.md:38–48,52–54` teaches restriction, initiative and citation. `d060.md:40–54` teaches the limits of a personal account. | Both teaching passages, `d062.md:72–79,101–113`, `ticket-62.md:10–12`. The marked timber and copying strategy remain unseen until the ticket. |
| `s04-X63` a | `d063.md:38–46,50–54` teaches corroboration, attribution and limits. | `sources-63.md`, `research-a.md`, `ticket-63-a.md:10–14`. Mobilization practice leaves seizure of arms fresh. The scoring omission is counted in the section report. |
| `s04-X63` b | Same teaching, with opposing positions in `research-b.md:10–14`. | The declaration and Leclerc comparison do not supply the northern proclamation's specific date, terms or enforcement gap. Checked `ticket-63-b.md:10–14`. |
| `s04-X63` c | Same teaching, with the distinction between planning and compelled participation in `research-c.md:10–14`. | The Travis house evidence does not answer the Dr. Blunt question. Checked `ticket-63-c.md:10–14`. |
| `s04-X63` d | Same teaching, with source dependence and arrival in `research-d.md:10–14`. | The teaching account stops before the knocking incident. Checked `ticket-63-d.md:10–14`. |
| `s04-X63` e | Same teaching, with motive and source interest in `research-e.md:10–14`. | The literacy records do not disclose the Johnson and Williamson comparison. Checked `ticket-63-e.md:10–14`. |
| `s04-P64-3`, practice Component R | `d063.md:38–54` supplies the question, evidence and opening. `d064.md:39–51` teaches the contextual claim, agency, relationship of sources and limitation. | `sources-64.md:12–26`, the five research files, retained notes and blank frame. Students produce their own analysis. Feedback is required, with scoring deferred to the revision. |
| `s04-X64` | `d063.md:38–40` and `d064.md:33–35,47–51` teach corroboration, unsupported intention and narrowing a conclusion. | `sources-64.md`, the retained files, `d064.md:67–74,96–106`, `ticket-64.md:10`. The supplied narrow conclusion is counted in the section report. |

- External historical checks are linked in the section report. The daily timings are desk calculations, not classroom observations. No finding relies on an unverified historical recollection. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:us-history-i:60": {"courses/us-history-i/u04-4/d060.md": "75be9b1116ad390c"}, "day:us-history-i:61": {"courses/us-history-i/u04-4/d061.md": "1aa1ca674ab530a6"}, "day:us-history-i:62": {"courses/us-history-i/u04-4/d062.md": "e8ee08ee3f3db22b"}, "day:us-history-i:63": {"courses/us-history-i/u04-4/d063.md": "f2390d2d29941a3e"}, "day:us-history-i:64": {"courses/us-history-i/u04-4/d064.md": "8923be006de98eee"}} -->
