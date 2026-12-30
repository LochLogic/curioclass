STATUS: FAIL  
Line: days english-language-arts-grade-7 52,56

I read both day files in full, including the teacher, student and home directions, and traced the incoming and outgoing work. Both days have appropriate goals, individual evidence and a plausible full-period engine. Day 52's shortened schedule loses protected reading time. Day 56's route check has no time for its promised correction and recheck. The section-level rereading and written-repair faults are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d052.md:85 | FIRM | timing | The 40-minute path sends five independent-reading minutes outside the period. `days.csv:53` requires 15 minutes within the period, and `scope-and-sequence.md:255` protects all 15 on the short reading day. The specified 45-minute path uses 4 + 4 + 16 + 18 + 3 = 45 minutes. Cutting reading produces 40 but leaves only 10 reading minutes within class. Retaining the promised reading produces 45. The supposed extra definition example is not a separate five-minute activity in lines 45-53. | Provide an explicit 11-minute Partners path for a 40-minute class. Use two minutes for the returned editing cue and three one-minute opening turns integrating the correction, cited probe and listener's written cue. Give one minute to exchange cues and read requirements, six 45-second later turns, and 30 seconds for progress notes. That gives 2 + 3 + 1 + 4.5 + 0.5 = 11. Retain 4 + 4 + 11 + 18 + 3 = 40, including all 15 reading minutes. Update the cut description in the section plan and day to identify the actual reduced rehearsal. |
| d056.md:30-34 | FIRM | timing | The five-minute opening allocates 60 seconds for folder return, 60 for the reader question, 60 for route verification and 120 for vocabulary. The first scan alone consumes 30 × 2 = 60 seconds. That leaves zero seconds to redirect anyone. With the smallest more-than-a-third case, 11 missed signals require at least another 11 × 2 = 22 seconds to recheck, even before explaining the correction. Repeating the whole scan requires another 60. This defeats the named I2 response on every schedule. | Keep one minute for the folder and one for the reader question. Give two minutes to the route check, with 60 seconds for the initial scan, 15 for correction and 45 for a simultaneous second signal scanned by row. Give one minute to the prepared eight-word review. State this split on the teacher page and preserve it on both short paths. |
| d052.md:39-41 | SOFT | engine | The plan at `u02-6.md:184` asks the teacher to scan for a historical link. The day checks two citation locations, which can both be present when the claimed relationship is wrong. The teacher does act on the show, so I2 is present. | Have students underline the historical effect in the short claim and point to its matching definition location. Scan that single relationship cue, then use the present redirection time to correct an unsupported link. |
| d052.md:14-17, 33 | SOFT | other | The feedback card is listed in materials and available from earlier work, but the corresponding piece is missing from `leans_on`. The teacher can run the task with the existing card. | Add `courses/english-language-arts-grade-7/u01-2/feedback.md` to `leans_on`. |
| d056.md:13-16, 55 | SOFT | other | The idea chart is listed in materials and retained according to `materials.csv:30`, but its source piece is absent from `leans_on`. | Add `courses/english-language-arts-grade-7/u02-1/idea-chart.md` to `leans_on`. |
| d056.md:30 | SOFT | handoff | The return directions name all the relevant packets in words but omit the item IDs requested by the kit's check-day return guidance. `handbacks.csv:86-88,103` supplies the complete mapping, so no packet has actually been lost. | Identify the combined return as `s02-X52`, `s02-A6` through `s02-A21`, `s02-A22` through `s02-A26` and `s02-A27` through `s02-A31`. Keep the statement that nothing goes home. |

Counts: 2 FIRM, 4 SOFT

- Day 52: 1 FIRM, 2 SOFT.
- Day 56: 1 FIRM, 2 SOFT.

Data fixes for the lead: none beyond the section-level practice repair already listed.

For the layer above: none. Both timing repairs can preserve the existing goals, handbacks and full-period allocations.

Checked / not checked:

- Both verbose day-shape reports completed with no finding naming these days or this section. The filtered lesson check stopped with `FileNotFoundError: No usable temporary directory found`. The fallback frame check returned 0 failures. Direct `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` checks found zero failures. Day 56 produced informational notes about the unwritten days 57 and 58.
- Applied the current kit 21 teacher-prose ceiling in `scripts/lesson.py:602-606` and `voice.txt:4`. The checker counted 977 and 1,107 teacher words, under the kit's 1,200-word ceiling for 50 minutes. The two home blocks each total 40 minutes.
- Checked student reading loads using `lesson.words()`. Day 52 has 86 student-page words, a 24-word exit stem, 112 words on the exchange record, 44 words in F1 and F3, and 48 source words on the exit. The 47 words of later discussion requirements are read aloud. Day 56 has 99 student-page words, a 20-word exit stem and at most 113 words for the longest combined assigned note and feature selection. The assigned practice row and passages fit with the specified read-alouds. The choice books are governed by their allocated reading minutes.
- No print layout, live classroom timing or individual reader performance was verified.

**Day 52**

- **I1.** Lines 29-33 retrieve the eight meanings before revealing them and produce a written elaboration question. The separate weekly rereading failure is recorded in the section report.
- **I2.** Lines 35-41 use `Show: jot` before the trio discussion. The 30-second review, two-minute preparation, 60-second scan and 30-second correction total four minutes. The scope of the scan is noted above.
- **I3.** Lines 55-59 provide three minutes of individual reflection and 15 minutes of reading and logging. The `text` engine's minimum is 10 minutes. The teacher checks the day 51 editing group during reflection and holds seven one-minute conferences during reading. The other students have named individual work.
- **I4.** Lines 61-63 and 91-93 give every student the reserved exit. Thirty slips at 20 seconds each require ten minutes after class. Error P and the combined day 56 return are recorded.
- **Engine and time.** The section's `text` override is justified by source discussion. Partners precede reflection because the reflection depends on new evidence. The full schedule is 4 + 4 + 21 + 18 + 3 = 50. Inside Partners, 5 minutes of editing + 4.5 opening turns + 1.5 feedback + 9 later turns + 1 progress = 21. Ten trios work simultaneously. The teacher observes selected trios and uses individual witness records for the rest.
- **Incoming work.** `d042.md:89`, `d044.md:32`, `d051.md:96-98` and `handbacks.csv:83,99` establish the discussion cue, one editing priority and drought-word retrieval. Lines 25-49 receive those records. The later exchange and reflection are retained for day 53, separate from the formative attempt.
- **Practice.** P52-1 draws on `d009.md:35` and `d036.md:35-42`. P52-2 uses `d033.md:40-42`, `d035.md:38` and the definitions at `g7-u2-05.md:23-27,47-51`. P52-3 draws on `d036.md:44,52` and `d042.md:50`. The exchange record contains the requirements and blank evidence fields without a completed response.
- **X52.** `d039.md:39` teaches the limit of a single observation. `d052.md:39,49` extends that reasoning to a crop report and a weather definition. I checked the open selections, rehearsal language, exchange record, day 51 wording, history A3 and the exit pairing. The withheld F2 supplies the new water indicator. Neither the stream claim nor a completed qualification occurs in the preceding instruction. The key correctly requires the historical link, a water indicator and the evidential limit, consistent with the [National Weather Service definitions](https://www.weather.gov/safety/drought).

**Day 56**

- **I1.** Lines 28-32 use the Respond opening and retrieve the reader-question strategy through an individual written question.
- **I2.** Line 34 uses the permitted private finger signal and names the teacher's response. The time needed for that response is the FIRM above.
- **I3.** Lines 51-59 provide 12 minutes for application and 15 for reading and logging. Removing the one-minute teacher reading still leaves 26 minutes, above the Respond minimum of 13. The teacher checks the largest group while the others mark independently, then holds eight one-minute conferences.
- **I4.** Lines 61-63 and 90-92 provide one assigned independent written exit, preserve the original score and identify the private return after day 57. Thirty slips at 20 seconds each require ten minutes.
- **Engine and time.** The full schedule is 5 + 10 + 5 + 27 + 3 = 50. Dropping the independent extra comparison gives 45. Reducing the 12-minute transfer to 7 gives 40 while protecting reading and the exit. The discussion pair's two question-and-reply exchanges take four minutes, leaving one minute for the clue. The missing written practice contrasts are counted in the section report.
- **Incoming and outgoing work.** Lines 24-38 receive the combined folder, including E52 and all three assessment records. Lines 67 and 92 preserve makeup time, the separate day 57 check and reuse of day 54 interaction and day 55 ideas and language evidence on day 58. The latter receiving pages are not yet written. Their obligations are confirmed by `handbacks.csv:104`, `days.csv` and `scope-and-sequence.md:245` only.
- **Practice.** P56-1 is supported by `d050.md:34-40`. P56-2 draws on `d033.md:40-42`, `d044.md:38-48` and the applicable earlier writing or discussion instruction. P56-3 uses feature 36-37 and A1, with the relationship previously taught at `d033.md:40-54`. The independent writing and language routes have additional support in `d040.md:39-43`, `d046.md:42` and `d050.md:46-56`.

**X56, individual assigned versions**

I checked each note against its actual paragraph assignment, the earlier teaching, the four-row practice display, restored model, returned papers and the directions spoken on day 56. Feature paragraphs 44 and 45 were previously available for silent reading at `d032.md:50`, but were excluded from the earlier cost discussion at `d036.md:48`. The assigned flawed notes and their explanations are fresh. The following locations establish the teaching for each version.

| Version | Teaching line | Answer-exposure check |
|---|---|---|
| A, topic | d032.md:30-36 | Paragraph 45 supplies the comparison. The student must formulate its point. |
| B, opinion | d032.md:32-36 | Paragraph 44 reports the lost crop without the note's judgment. |
| C, influence | d033.md:40-42, d035.md:38 | Paragraph 44 supplies the sequence. The false causal link still needs correction. |
| AA, citation | d033.md:42,54 | The numbered passage is available. The student must replace the vague reference and explain its value. |
| D, function | d034.md:38-40 | The practice phrase differs from the assigned time phrase. |
| E, form | d040.md:39-43 | The note supplies the form label. The conditional relationship remains to be explained. |
| F, placement | d042.md:38,44 | The intended attachment is supplied. The corrected sentence is absent. |
| G, actor | d042.md:40 | The note identifies the intended actor without supplying the repair. |
| H, preview | d046.md:42, d050.md:56 | The available model concerns grain movement. The new cost comparison requires its own preview. |
| I, support | d047.md:35-43 | The student must locate and explain the relevant cost in paragraph 44. |
| J, cohesion | d048.md:37-39 | Earlier examples use machinery and payment. The new relationship must be selected. |
| K, meaning | d048.md:39 | Paragraph 45 provides context for the unit of grain. No completed definition is supplied. |
| L, style | d049.md:38-44 | The formal model addresses a different historical observation. |
| M, close | d049.md:40,50 | The student must connect the ending to paragraph 45's unresolved question. |
| N, invention | d037.md:40 | The invented speech must be distinguished from the author's question. |
| O, preference | d038.md:36,46-48 | Neither the interpretation nor a comparison of these voices is supplied. |
| P, scope | d039.md:39, d052.md:49 | The earlier limits concern different evidence. The student must apply the limit to one imagined strip. |
| Q, agreement | d036.md:42-44 | The earlier discussion covers machinery payments. The assigned lost sale requires a separate citation. |
| R, effect | d038.md:36 | The earlier model concerns a shared grip. The effect of the invented hesitation remains open. |
| S, revision | d050.md:34-40 | Earlier revision models clarify other referents. This note requires the specific object of the loss. |
| T, dialogue | d022.md:40,48, d045.md:52 | The note leaves the consequential speech and resulting action to the writer. |
| U, shift | d023.md:36,50 | No completed revision is supplied. The existing time signals weaken the diagnostic, as noted in the section report. |
| V, reflection | d024.md:37-49 | The ending must grow from this writer's counting of costs. |
| W, role | d036.md:44, d042.md:50 | The role rules are known. The student must repair the chair's action and justify it. |
| X, probe | d009.md:35, d042.md:50 | The practice question concerns another passage. The new probe must pursue wheat costs. |
| Y, response | d036.md:52, d044.md:32 | The note gives a partner's evidence. The writer must reconsider the claim and give a reason. |
| Z, authority | d032.md:44, d033.md:32 | The future-yield question is evidence to evaluate. Its sufficiency judgment is absent. |

- No additional same-question answer giveaway or key that necessarily rejects a correct response was established. General definitions and earlier models used on different examples were treated according to the daily-check rule.
- The original scores, private feedback, permitted public-talk alternatives and prohibition on personal disclosure are preserved.
- No evidence in this report depends on unverified personal memory. Anticipated errors remain the curriculum's explicitly memory-based predictions.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:52": {"courses/english-language-arts-grade-7/u02-6/d052.md": "e283ab312926bb3d"}, "day:english-language-arts-grade-7:56": {"courses/english-language-arts-grade-7/u02-6/d056.md": "a45d1ebbb6e96d5a"}} -->
