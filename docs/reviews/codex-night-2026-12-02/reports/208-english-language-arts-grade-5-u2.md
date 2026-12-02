STATUS: EXPOSED
Run: english-language-arts-grade-5-u02-20261201-2
Course: english-language-arts-grade-5  Unit: 2

All 24 answers and methods were locked before reveal. The item comparison has 14 PASS and 10 FAIL. Four heading answers appeared in the packet’s reader-facing source locators before I opened the readings.

## Opened before reveal

1. Ran the specified pack command for the 24 requested IDs.
2. Opened `_scratch/keyread/english-language-arts-grade-5-u02-20261201-2/packet.md`. Its first embedded page was `courses/english-language-arts-grade-5/u02-3/cold-e-discussion-responses.md` (packet line 217).
3. The same packet next showed `courses/english-language-arts-grade-5/u02-3/cold-e-responses.md` (packet line 229). Both embedded pages contained item placeholders.
4. Read the packet’s list of available pages and texts. The following entries give the views in execution order. Each used `python -X utf8 scripts/keyread.py` followed by the arguments after `keyread`.
5. `keyread view english-language-arts-grade-5-u02-20261201-2 courses/english-language-arts-grade-5/texts/g5-u2-03.md --for s02-X52,s02-X52b`
6. `keyread view english-language-arts-grade-5-u02-20261201-2 courses/english-language-arts-grade-5/texts/g5-u2-02.md --for s02-X52c,s02-X52d,s02-X52e,s02-A53B1,s02-A53B2,s02-A53C1,s02-A53C2,s02-A53C3,s02-A53C4,s02-A54E,s02-A54F`
7. `keyread view english-language-arts-grade-5-u02-20261201-2 courses/english-language-arts-grade-5/texts/g5-u2-packet-e.md --for s02-A53A1,s02-A53A2,s02-A53A3,s02-A53A4,s02-A53B1,s02-A53B2,s02-A53C1,s02-A53C2,s02-A53C3,s02-A53C4,s02-A54A,s02-A54C1,s02-A54C2,s02-A54D1,s02-A54D2,s02-A54E,s02-A54F,s02-A54G`
8. `keyread view english-language-arts-grade-5-u02-20261201-2 courses/english-language-arts-grade-5/u02-3/question-and-note.md --for s02-X52,s02-X52b,s02-X52c,s02-X52d,s02-X52e`
9. `keyread view english-language-arts-grade-5-u02-20261201-2 courses/english-language-arts-grade-5/u02-3/aspect-sort.md --for s02-A53B1,s02-A53B2,s02-A54E`
10. `keyread view english-language-arts-grade-5-u02-20261201-2 courses/english-language-arts-grade-5/u02-3/discussion-record.md --for s02-A54A,s02-A54B,s02-A54C1,s02-A54C2,s02-A54D1,s02-A54D2,s02-A54G` returned blank output.
11. `keyread view english-language-arts-grade-5-u02-20261201-2 courses/english-language-arts-grade-5/u02-2/discussion-roles.md --for s02-A54B,s02-A54C1,s02-A54C2,s02-A54D1,s02-A54D2`
12. `keyread view english-language-arts-grade-5-u02-20261201-2 courses/english-language-arts-grade-5/u02-2/heading-tabs.md --for s02-X52,s02-X52b,s02-X52c,s02-X52d,s02-X52e`
13. Opened the run’s `answers.csv`, filled its 24 rows, then reread it with `Import-Csv` to verify that all 24 distinct items had an answer and a method. Next ran reveal.

## Exposed before reveal

The following line numbers refer to `_scratch/keyread/english-language-arts-grade-5-u02-20261201-2/packet.md`. The exposure came from the item-level `text_ref` field. Merely seeing a heading in the assigned reading is part of the task.

| Item | File line and what it disclosed |
|---|---|
| s02-X52 | Packet line 13 pairs “When a wild population has fallen” with “Río Abajo paragraph.” The locator repeats on lines 21, 29, 37 and 45. |
| s02-X52c | Packet line 13 identifies the frog entry as “Coquí frogs p. 18.” The same locator appears under this item on line 29 and on lines 21, 37 and 45. |
| s02-A53A2 | Packet line 53 pairs the print format with “E3 Covered markers.” Lines 62, 71 and 80 repeat the pairing. |
| s02-A53A4 | Packet line 53 pairs the digital format with “E2 Two spots.” Lines 62, 71 and 80 repeat the pairing. |

## Item comparison

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s02-X52 | When a wild population has fallen. | When a wild population has fallen. | PASS | The Río Abajo paragraph is under that heading. The packet locator had already identified it. |
| s02-X52b | Puerto Rico’s Department of Natural and Environmental Resources led the Río Abajo work. | Puerto Rico’s Department of Natural and Environmental Resources. | PASS | The passage names the local department and distinguishes it from the federal staff at El Yunque. |
| s02-X52c | Coquí frogs, page 18. I also found the same result under When a count leaves questions. | Coquí frogs, page 18. | FAIL | The stem gives no menu or source limit. Both headings in the assigned readings lead to the requested finding. |
| s02-X52d | Tree-hole coquí. | Tree-hole coquí. | PASS | The entry distinguishes this species from ground coquí. This stem does cue the next item. |
| s02-X52e | “Possible.” The surveys leave the decline uncertain. | “Possible” or “possibly.” | FAIL | Gives the answer away. The two preceding stems contain both accepted answers verbatim (items.csv, lines 258 and 259). |
| s02-A53A1 | The markers identify the stones so readings stay with the right place. | Identify the study places and avoid mixing up locations. | PASS | Both readings about marked stones support this use. |
| s02-A53A2 | E3. Covered markers. | Covered markers. The key expressly rejects Repeat visits. | FAIL | E1 is also supplied in print. Its marked stones let the team compare the same places across visits. A student could truthfully name E1. |
| s02-A53A3 | The mossy spot stayed damp. The bare ledge dried quickly. | Moss stayed damp and the bare ledge dried quickly. | PASS | The comparison reports both observations in E2. The stem does cue the next item. |
| s02-A53A4 | E2. Two spots. | Two spots. Record the format actually consulted. | FAIL | Gives the answer away. “Two spots” appears in the preceding question (items.csv, line 295). The stem also assumes digital use even when the student uses the identical print copy. |
| s02-A53B1 | The stone team measured beside the same stones in March and August. The hurricane study compared treetops before and after the storm. | Use the repeat visit and storm records. Distinguish invented from historical evidence. | FAIL | A student can fully explain how the stone visits compare and miss the federal comparison and the distinction the key scores. |
| s02-A53B2 | Use the posts and map to keep readings with their place. Preserve species, dates and the report’s uncertainty during longer frog surveys. | Relate markers and mapping to the study places and longer coquí surveys to the records. Use the invented text and both federal selections across the two sections. | FAIL | The printed directions never tell the writer that both federal selections must appear across the two sections. Protecting a place also suggests preventing damage, while E3 describes identifying a place. |
| s02-A53C1 | Check the stone on the map before recording a reading when leaves hide its marker (Marking Study Places, E3). | Faithfully paraphrase a print idea and give the title. | FAIL | The printed stem asks only for the paraphrase. The key treats a missing title beside that note as an error even if the student lists the source in C4. |
| s02-A53C2 | The mossy place held moisture longer than the uncovered ledge (Marking Study Places, E2). | Faithfully paraphrase a digital idea and give the title. | FAIL | The title requirement is absent from the printed stem. A student using the supplied paper copy also needs a way to report the format honestly. |
| s02-A53C3 | Wetness can change with location. The moss stayed damp longer than the ledge. A map check keeps later measurements comparable. | Give a supported finding, label its source, and distinguish invented or personal observations from historical evidence. | FAIL | My paragraph used both labeled notes. The printed stem never asks for attribution within the paragraph, which the key scores. |
| s02-A53C4 | Marking Study Places, E3 (print) and E2 (digital), for the notes and finding. E1, the hurricane study and the monitoring report for my notebook sections. | List the actual titles or headings, connect them to the notes and identify the format used. | FAIL | A list of the right titles answers the printed question. Matching each to a note and identifying its format are additional scored requirements. |
| s02-A54A | My E3 note says the team checked its map. Let’s check our stone before recording a reading. | Use prepared source evidence to propose protecting the records. | PASS | The proposal identifies the source, action and reason. |
| s02-A54B | As facilitator, invite Maya to speak, then wait for her turn. | Perform the agreed role and yield the turn. | PASS | The facilitator example meets both criteria. Scoring a student requires observing the turn. |
| s02-A54C1 | After a partner mentions hidden markers, ask how to make sure it is the same stone. | Ask a question that follows from the partner’s contribution. | PASS | The question picks up the specific problem the speaker raised. |
| s02-A54C2 | In reply, find the path post and check the stone against the map before writing. | Give a relevant answer that develops the partner’s question. | PASS | The reply explains how to make the check the partner asked about. |
| s02-A54D1 | One speaker said leaves can hide markers. Another suggested checking the post against the map. | Record two ideas from the actual discussion. | PASS | The modeled exchange contains two distinct contributions that a listener could record. |
| s02-A54D2 | Check the map when a marker is hidden so later visits can still be compared at the same stone. | Draw a conclusion grounded in the contributions about identifiable places and comparison. | PASS | The conclusion connects the first speaker’s problem with the second speaker’s proposed check. |
| s02-A54E | Leave the space blank. Check the saved, corrected notebook for two sections with evidence from multiple sources. | Apply the day 53 two-aspect, multiple-source criteria after independent correction. | PASS | The key directs the teacher to the correct work. The day 53 directions need the repairs below. |
| s02-A54F | Leave the space blank. Check the saved notes, explanation and source list against one another. | Apply the day 53 paraphrase, attribution and source-list criteria after independent correction. | PASS | The key identifies the existing work to assess. The original directions for producing it are addressed below. |
| s02-A54G | Checking the map ties a reading to the correct stone even when its marker is hidden. | The map check connects the record to the right place. | PASS | The answer explains the effect on the record without claiming the map prevents every error. |

## Blocking faults

All numbered CSV lines below are in `data/plans/english-language-arts-grade-5/items.csv`. Each quoted replacement is for the student stem. The Day 53 stems print in sequence at `courses/english-language-arts-grade-5/u02-3/cold-e-responses.md`, lines 14 through 32.

1. **s02-X52e and s02-X52c, lines 258 to 260.** Line 258 gives “possible” and line 259 gives “possibly” before line 260 asks for the certainty word. Line 258 also leaves the choice of headings unrestricted. The alternative in my blind answer appears in `courses/english-language-arts-grade-5/texts/g5-u2-03.md`, lines 35 and 39. The keyed entry appears in `courses/english-language-arts-grade-5/texts/g5-u2-02.md`, lines 47 and 51. Replace the stem on line 258 with “Which heading on the menu would help you find what the monitoring report says about frog numbers?” Replace the stem on line 259 with “For which frog are the researchers less sure that its numbers fell?” These two edits preserve the word-finding task on line 260.
2. **s02-A53A2, line 294.** The key rejects “Repeat visits,” although E1 explains that marked stones let the team return to the same places. Both E1 and E3 are distributed in print, as specified in `courses/english-language-arts-grade-5/texts/g5-u2-packet-e.md`, lines 21 to 23 and 36. Narrow the question to the event specific to E3. Replace the stem with “Which print heading explains what can go wrong when leaves hide a marker?”
3. **s02-A53A4, lines 295 and 296.** The question at line 295 contains the complete heading requested at line 296. The packet text also provides for an identical paper copy of E2 (`courses/english-language-arts-grade-5/texts/g5-u2-packet-e.md`, line 36). Replace the line 295 stem with “How did wetness differ between the mossy ground and the bare ledge?” Replace the line 296 stem with “Which heading helped you answer the wetness question? Write whether you read that section on paper or on a screen.”
4. **s02-A53B1, line 297.** The printed assignment leaves out the federal comparison and the distinction between the invented and historical teams. Replace the stem with “How did each team make its measurements easier to compare? Build a notebook section with one detail from the invented study and one from the Forest Service hurricane study. Make clear which team did each thing.”
5. **s02-A53B2, line 298.** E3 describes keeping track of a place when leaves cover its marker. The key also counts three readings across the two sections. Replace the stem with “Build a second section on keeping track of study places and protecting their records. Explain how each detail fits. Across your two sections, use the invented study, the hurricane study and the forest monitoring report.”
6. **s02-A53C1, line 299.** A faithful print paraphrase can lose credit for omitting the title beside it. Replace the stem with “Write one idea from your print reading in your own words. Beside your note, write the title or heading it came from.”
7. **s02-A53C2, line 300.** The digital note has the same unannounced title requirement, and E2 has a paper option. Replace the stem with “Write one idea from the digital reading in your own words. Beside your note, write its title or heading. If you used the paper copy of that reading, say so.”
8. **s02-A53C3, line 301.** The key scores the source of the finding in the paragraph. A student could reasonably place that information only in the adjacent notes or source list. Replace the stem with “Use your notes to explain one finding in a short paragraph. Name the reading it comes from. If you include an invented example or something you saw yourself, tell the reader which it is.”
9. **s02-A53C4, line 302.** The key requires a match to notes and the format consulted. Replace the stem with “List each source you used by title or heading. Beside each one, tell which note or finding it supports and whether you read it on paper or on a screen.”

## Small faults

None beyond the wording that affects scoring above.

## Refused by keyread

None. The view of `u02-3/discussion-record.md` returned blank output with no refusal message.

## Held back

None listed in `reveal.md`.

## Not checked

I evaluated the printed stems and the source material shown. I did not observe oral directions, device use, a live group, or a student's independent corrections. The day 54 discussion answers model one possible exchange. The saved-work answers identify what a teacher would inspect. No individual student was scored.
