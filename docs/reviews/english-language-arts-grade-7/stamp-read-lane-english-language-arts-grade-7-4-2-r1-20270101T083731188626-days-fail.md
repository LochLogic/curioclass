STATUS: FAIL
Line: days english-language-arts-grade-7 93-95

## Reader: clock (its own verdict: fail)

I read all three day pages in order and traced the classroom, shortened, repair, retry and home paths for one adult. The most serious additional problem is the time reserved for checking every student's work during Together. Day 94 also omits preparation time for a required set of printed materials. The repeated faults originating in the section plan are counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d094.md:42–44; d095.md:41–45 | FIRM | one-adult | The Together checks exceed their assigned windows. Day 94 allows 120 seconds for the jot, scan and response. Reading 30 written notes at five seconds each takes 150 seconds. Even scanning only the level marks takes 90 seconds, leaving 30 seconds for everyone to jot and for individual coaching of up to 10 readers. At the allowed playback maximum, 480 seconds of film + 120 seconds of partner turns + 150 seconds of note checks = 750 seconds before writing or correction, against 720 available. Day 95 explicitly assigns the scan its final 60 seconds. Thirty marks at three seconds take 90 seconds. Even the printed two-second allowance uses all 60 seconds, leaving the teacher to lead or redirect while still scanning. The maximum path takes 420 + 240 + 90 = 750 seconds before correction. | On day 94 cap each film pass at three minutes. Reserve two minutes for partner turns and four for jotting, checking and correction. On day 95 cap opening, playback and replay together at five minutes and 30 seconds. Protect the four partner minutes. Reserve the remaining 150 seconds for a 90-second scan and 60 seconds of correction after the scan. Confirm the media fit those caps and synchronize the section plan. |
| d094.md:7–8,15–16,26 | FIRM | timing | Preparation allocates 6 minutes to slips, 3 to ordering and returns, and 6 to equipment, using all 15 minutes. The print line also requires 30 sets of five matched stills bound with the shot list. At the section's allowance of six minutes for 30 copies, even a single additional prepared sheet per reader brings preparation to 6 + 6 + 3 + 6 = 21 minutes before any separate binding. | Prepare one duplex master with the five numbered stills on one side and the shot list on the other. Allow 6 minutes for those 30 copies, 6 for the slips, 3 for ordering and preplacing, and 6 for equipment. Set `prep_min: 21` and update `prep_why` on day 94 and its section-plan entry. If separate binding remains necessary, add its measured time. |
| d093.md:32,44; d095.md:31 | SOFT | timing | These remaining scans use two seconds per reader. A three-second glance changes each 60-second estimate to 90 seconds. The two-minute windows can still work with simultaneous student activity, but leave only 30 seconds for redirects, movement or collection. Day 93's speaker-change replay also needs part of that margin. | Budget 90 seconds for each scan. Preplace returns, use a single visible mark, collect the day 93 revisions by row, and reserve the remaining 30 seconds for the specified correction or replay. |
| d093.md:15,32; d094.md:15,32,54; d095.md:14,31; materials.csv:121–124,138,165–166 | SOFT | other | The daily materials headers omit the returned exit slips and the shared player, although the steps require them. The exit material rows list only their issue day. The day 94 scrap paper has no dedicated allocation, and the seminar record's use on day 94 for marking is absent from its usage row. The slips, record and playback provision can be traced elsewhere, so these omissions do not establish an additional classroom stoppage. | Name the previous marked slip and shared player in each header. Include the seminar charts for day 94 marking. Specify one scrap sheet per reader on day 94 or explicitly use an available notebook offcut. Update the corresponding material rows. |

Counts: 2 FIRM, 2 SOFT, counting repeated patterns once.

- Day 93: 0 FIRM, 2 SOFT.
- Day 94: 2 FIRM, 1 SOFT.
- Day 95: 1 FIRM, 2 SOFT.

Data fixes for the lead:

- `materials.csv` E92, E93 and E94 rows. Change `used_days` to `92 93`, `93 94` and `94 95` respectively. Add the private marked return to each note.
- `materials.csv` seminar record row. Change `used_days` to `92 94 96 104 107` to include the scheduled marking.
- If separate scrap is retained, add `scrap paper,94,94,folder,student,One sheet for framing still 5.,no`.
- Retain the existing shared player row. Correct its omissions in the day headers.

For the layer above: The section-plan findings apply across these days. In addition, synchronize day 94's preparation allowance and the revised Together playback limits in `u04-2.md:99–100,109,131`. No change to the course or unit requirements is needed.

Checked / not checked:

- Checked every timed classroom part, including transitions, simultaneous partner turns, independent assignments, exit release and collection, and both miss branches.
- Checked day 93's additional retry against `u04-1/record.md:23–37` and `handbacks.csv:177`. It replaces mark selection in minutes six and seven and preserves the five-minute explanation.
- Checked day 95's weekly rereading. Fifteen simultaneous pairs can complete four one-minute turns in four minutes.
- Checked the home totals of 35, 37 and 37 minutes. No separate once-a-week course schedule applies.
- Checked marking totals of 15 minutes on day 93, 25 on day 94 including the earlier seminar cues, and 10 on day 95.
- Checked the manuscript lengths and available print pieces. Actual media duration, printed output and live classroom timing remain unverified. Mechanical checks and independent question review were outside this reader's assignment.
- No additional safety fault found. No outside research or memory-based factual claim was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 93 to 95 in full and solved all 12 registered practice questions and three exits, together with the additional oral, written, repair, partner and home prompts. I compared those answers with the keys, wrong-answer rows, earlier teaching, retained annotations and media specifications. Five FIRM findings stand. Two concern answers available before the student responds, one concerns reuse of a modeled case, and two concern what the question and its key require.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d093.md:38,50,74,111; items.csv:559; u04-1/record.md:37 | FIRM | key | **s04-P93-4.** The model marks the pause in paragraphs 23 to 25 and explains that the listener experiences Meles's wait. The solo stem permits any pace mark. The unit record expressly directs a reader who needs a retry to use the already marked pause instead of selecting another mark. That reader can reproduce the teacher's complete comparison. This breaks `lessons.txt` rules 29 and 46. The key's reference to paragraphs 47 to 48 never reaches the student. | Require a pace mark in paragraphs 47 to 48 of “The speech.” Ask how the heard pace directs attention compared with reading those words. Give retry readers an unexamined mark in that passage. Reserve Doro's pause for the model. Apply the same restriction at home. |
| d093.md:48; u04-1/record.md:27,31-32,37 | FIRM | key | **Error C repair.** The written move asks readers to locate the words limiting the claim. The teacher first sets the claim beside “private disputes,” then asks students to identify those very words. Jowett's reading note also explicitly directs attention to them (`g7-u4-04.md:29-31`). A reader can complete the location-only repair without finding evidence. This breaks the same-question rule in `AGENTS.md:114-116`. | Present “The speech promises equal justice everywhere” with a clean copy of 2.37 paragraph 2, withholding the reading note and existing marks. Have readers locate the limiting words before revealing them. Then ask how those words change the claim. Keep the phrase in the teacher's check only. |
| d093.md:58; items.csv:489 | FIRM | key | **s04-X93.** The stem asks generally how hearing the second version changes emphasis. “The long silence before ‘At last’ makes him seem reluctant” is a supported answer to that question. The mandatory `steps` require effects for voice, timing **and** sound. The student's question never requires all three. `s04.md:145,254` establishes the intended breadth, and `lessons.txt` rules 41 and 57 require the prompt to ask for everything scored. | Print “Use E93. Compared with the written moment, how do the voice, the timing and the other sound in the second reading change what stands out? Explain an effect of each.” Preserve the existing three-feature requirement and accept supported alternatives. |
| d094.md:42-44,103-107; items.csv:562; texts/g7-u4-02.md:16 | FIRM | content | **s04-P94-3.** Students are directed to stills 2 to 4 and asked to mark a change in camera level. The key identifies stills 3 and 4. The production directions lower the camera to crouching Meles's level for still 2, change the light when the stranger leans, then turn toward the path from Meles's low angle. They establish no further change of camera height between stills 3 and 4. A turn toward the path can occur at the same height. The definite high-to-low change is from still 1 to still 2. The prescribed evidence cannot establish the requested change. | Include still 1. Ask “Compare stills 1 and 2. How does the camera's height change? Separately mark what looks sharp in still 2.” Key the high opening, the move to crouching Meles's level and the speaker's hands in focus. Accept equivalent observations supported by the actual film. Retain the path view for a separate observation about direction. |
| d095.md:15,31,71,104; items.csv:565 | FIRM | key | **s04-P95-2.** The day reuses the marked editorials. Day 88 explicitly required students to bracket Pike's conceded reason in paragraphs 4 to 5, checked that mark, then supplied the contrast about comparing promises (`d088.md:54,121`, `items.csv:534`). Day 95 asks only which election reason Pike grants. The previously bracketed words are the whole keyed answer. This is the same question on the same marked passage, contrary to `lessons.txt` rules 1 and 61. | Have students keep the editorials and earlier notes closed while recalling Pike's conceded election reason. Record the answer first, then open paragraph 4 to verify it. At home follow the same order. Alternatively, provide a clean paragraph and require a new explanation of how Pike's particular example illustrates the concession. |

Counts: 5 FIRM, 0 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 93 | 3 | 0 |
| 94 | 1 | 0 |
| 95 | 1 | 0 |

Data fixes for the lead:

- `items.csv:559`, `s04-P93-4`, set `stem` to “Choose one pace mark in paragraphs 47 to 48 of The speech. How does the recorded pace guide your attention compared with reading those words?” Set `steps` to “Needed for has it: Locate a heard pace choice in paragraphs 47 to 48 and explain a supported difference in attention compared with print. Accept equivalent supported responses.” Keep the existing slowdown example.
- `items.csv:489`, `s04-X93`, replace `stem` with the three-feature question in the finding. Keep `steps` and the existing diagnostic examples.
- `items.csv:562`, `s04-P94-3`, replace `stem` with the two-part question in the finding. Set `text_ref` to “Two Amounts 38 and 41 to 46, stills 1 and 2.” Replace `answer` and the meeting sample with “The camera drops from the high opening to crouching Meles's level. The speaker's hands appear sharp beyond him.” Set `steps` to “Needed for has it: Identify the change in camera height and a separate sharp detail in still 2. Accept the actual recorded view. Leave unseen work open.” Keep the existing wrong example about sharpness and height.
- `items.csv:565`, `s04-P95-2`, set `stem` to “Before opening the editorial or your notes, recall which reason for an election Pike grants. Write it, then check paragraph 4.” Keep the answer and look-for.
- `materials.csv:145`, Jowett, extend `note` to reserve clean 2.37 paragraph 2 without the reading note for the day 93 location repair. `handbacks.csv:177`, extend `note` to specify a preselected, unmodeled pace mark in story paragraphs 47 to 48 for readers using the retry.
- The section report's optional `s04-X95` wording change is counted there only.

For the layer above: The exit-card conflict is recorded in the section report. The day 93 retry also requires coordination with `u04-1/record.md:37`, which currently directs the student back to the modeled pause. Replace that direction with the unmodeled speech mark. Preserve the comparison and repair requirements.

Checked / not checked:

- **Day 93.** Checked both opening tasks against `d038.md:36,46`, `d091.md:31-43`, `d092.md:40`, the returned comparison sheet and Ames 10. Checked word notes, the listening boundary, the qualification and citation repairs, the Ames 11 retry, independent comparison, jar-count variation and home questions. The listening boundary follows the laughter in story paragraphs 45 to 46. The historical voting distinction is supported by [Blackwell, page 16](https://generales.uprrp.edu/humanidades/wp-content/uploads/sites/5/2018/09/AthenianDemocracy.ABriefOverview.pdf#page=16) and [Kenyon, sections 42 and 43](https://classics.mit.edu/Aristotle/athenian_const.2.2.html). E93's printed bowl scene contains no performed effects. The listening comparison is taught at `d093.md:38,42,48-50,83`.
- **Day 94.** Checked the open visual choice in paragraph 38, the five shot headings, both guided questions, the count repair, shadow tracing, final exchange comparison, cropping, extension and home prompts. The apparently false premise in `s04-P94-2` is deliberately challenged at `d094.md:42,103`. Its key correctly accepts that Meles loses shade and gains light. The final exchange is a different case from the opening model. E94 names its five required features, taught at `d094.md:36-44,50,83`. Its printed scene supplies no camera or lighting interpretation.
- **Day 95.** Checked the joke against Pike 1 and `d063.md:43`, the concession against day 88, both stress demonstrations, audience and purpose, recorded questions, private rereading and feedback, visual repair, stranger portrayal, alternate tones and home prompts. The stress mark alone does not answer the independent portrayal question. E95's delivery analysis draws on `d095.md:35-45,51` and the earlier concession teaching. The printed editorial does not identify the performed stress or pause.
- Checked all 15 registered stems against their answers, required steps, samples and wrong-answer rows. Reviewed the additional student tasks in the teacher and home directions. Production notes were treated as teacher information, never as student evidence.
- No completed audio, film or stills were available for direct verification. The media-dependent findings concern the written specifications and directions. No finding relies on memory. Mechanical checks, timing and general handoff coverage were excluded by the reader assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 93, 94 and 95 in order, including their teacher, student, home and shorter versions. I traced the incoming day 92 work, every practice and exit reference, all four intervening exit handbacks, the seminar and comparison records, and the future uses of the annotated texts. The first missed handoff occurs on day 93. The home versions and shorter calendar also omit required directions. The section-level findings above are counted only in that report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d093.md:48-50,109-111 | FIRM | handoff | `d092.md:95`, `u04-1.md:84-86`, `u04-1/record.md:23-37` and `handbacks.csv:177` promise five possible priorities, V, C, S, T and U, with a checked retry on Ames 11 in solo minutes 6 and 7. Day 93 names only V and C, then gives everyone those two minutes to choose a media mark. The record contains the missing directions, but the receiving day overrides their timing and gives students no retry branch. | In solo minutes 1–5 use the five moves printed in the unit record, one per reader. Check against 2.37 or the four planning elements in minute 5. For a miss, supply the already marked pause and substitute the Ames 11 retry for mark selection in minutes 6–7. Check the military-officer exception or planning elements. Keep minutes 8–12 for P93-4. Put the same branch on the student and home pages. |
| d093.md:66-75; d094.md:66-75; d095.md:67-76 | FIRM | lost | The home versions depend on separate sheets and reserved passages that the parent view does not supply. `scripts/lesson.py:2574-2577,2600-2607` lists the student page and ticket and prints the named item rows. `items.csv:489-491` says to use E93, E94 or E95 without reproducing those passages. Only the classroom print lines specify their backs. Day 93 also needs the returned comparison and media headings, day 94 the shot list, and day 95 the printed Pike text and feedback card. The home parent cannot reconstruct the complete assignments from the named print set. | Add a concise supply line to each home block. Name the matching E93, E94 or E95 back, the numbered print text, the returned work and the practice sheets actually used. Day 93 should include Day 92 comparison, Ames, 2.37 and From print to playback. Day 94 should include Two Amounts, the five stills and The speech shot list. Day 95 should include Pike's complete editorial and the Partner feedback card. Keep each reserved back sealed until its exit. |
| d093.md:79; d094.md:79; d095.md:80 | FIRM | lost | `scope-and-sequence.md:255` provides a 40-minute calendar preserving the original anchor, feedback, media and four-minute response. Each page merely drops five minutes of Partners from 50, leaving 45. When a whole-class repair replaces Partners with independent work, the stated saving is zero, leaving 50. No receiving page gives the remaining cuts while retaining its handbacks and exit. | Supply a complete 40-minute sequence on each page and in the section plan. Identify the shortened modeling and practice steps and their replacements. Preserve three minutes of word work, 33 core minutes including retrieval and feedback, and four exit minutes. Keep day 95's required private rereading, and specify the repair and retry branch even when Partners is omitted. |
| d093.md:83,109-111 | FIRM | lost | `u04-2.md:148` supplies the sentence frame “The words leave ___ open. The sound suggests ___.” Neither the opener nor the day offers it to readers during the sound comparison. `LESSON-DAY.md:143-144,207-208` places the promised frame on the teacher and student pages. | Put that optional frame in Words and supports and immediately beneath P93-4 on the student page. Use it during practice and close it before the exit. |
| d093.md:36,48; d094.md:36 | SOFT | other | The vocabulary sources do not fully agree. `wordlist.csv:155` assigns position to Jowett, while day 94 retrieves it from the story's media note, where it means camera location. Day 94 distinguishes the two meanings correctly. The registered Jowett passage actually containing position is 2.41, `g7-u4-04.md:45`. | Identify the story note as the source for camera position and explicitly contrast it with the writer's stance. Update the word-list source if the story note is the intended teaching context. |
| d094.md:87 | SOFT | handoff | The ten minutes for earlier seminar cues are retained, but the line does not identify the paper or the required observed move. `d092.md:93` requires adding one observed move per Discussion moves chart on day 94 for day 96. The chart shares a sheet with the collected comparison. | Say to retrieve the revised Day 92 comparison sheets, write one observed move on each Discussion moves chart reverse, and set them aside for the day 96 warm-up. |
| d095.md:51,110-112 | SOFT | lost | P95-4 preserves the stranger's portrayal and the three marking criteria, but the broader supporting question at `s04.md:13` and `u04-2.md:140`, “How does delivery alter an editorial's emphasis?”, is never explicitly brought back. | Introduce P95-4 with the supporting question and use the stranger's portrayal as the evidence for answering it. Retain the existing item and look-fors. |

Counts: 4 FIRM, 3 SOFT. Repeated findings are counted once at their first occurrence.

- Day 93: 4 FIRM, 1 SOFT.
- Day 94: 0 additional FIRM, 1 SOFT. The home and shorter-calendar findings also apply.
- Day 95: 0 additional FIRM, 1 SOFT. The home and shorter-calendar findings also apply.

Data fixes for the lead:

- `sources.csv:54-55`, `g7-u4-src04` and `g7-u4-src05` — add day 93 to `days` for the Jowett 2.37 teaching and repair already recorded in `materials.csv:145`.
- `wordlist.csv:155`, unit 4, position, week 19 — change `text_id` from `g7-u4-04` to `g7-u4-02` if retaining the current day 94 teaching source.
- Keep `handbacks.csv:177` unchanged. Its existing five-letter route and Ames 11 retry are what day 93 needs to implement.
- The exit-repair note changes are listed once in the section report.

For the layer above:

Apply the section report's reconciliation of paired annotation, independent work and the day 96 receiving plan. The day 93 retry already has an authoritative specification in the previous section and unit record.

Checked / not checked:

- All twelve practice IDs and three exit IDs resolve to the intended rows. The three printed stimulus texts match their section-plan selections. The exit questions preserve the requested comparisons and diagnostic letters.
- Day 92's qualification slip and comparison each receive their promised one-minute return on day 93. The revised comparison is retained for day 107. E93 and E94 each return in the next warm-up for one minute.
- Day 95 promises the E95 return and earlier seminar cue on day 96. `u04-3.md:98` names both. Day 96 itself is unwritten, so its actual return minutes and repair instructions remain unverified.
- Checked all three `drop_first` entries, named materials, access alternatives, retained annotations, day 104 reservations and the missing-playback directions. No unsafe handoff was found.
- Both day-shape reports had no in-scope finding. The frame check passed. The full lesson check did not finish in the sandbox. The scoped lesson check returned zero failures across three days and six pieces with print rendering disabled. Its day 96 warnings were informational.
- Independent timing, blind solves, physical print fit and actual recordings were outside this assigned read. No findings rely on memory. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:93": {"courses/english-language-arts-grade-7/u04-2/d093.md": "eab7173d995127a7"}, "day:english-language-arts-grade-7:94": {"courses/english-language-arts-grade-7/u04-2/d094.md": "d3f74e59d9adb600"}, "day:english-language-arts-grade-7:95": {"courses/english-language-arts-grade-7/u04-2/d095.md": "5db4b99ecc166cd2"}} -->
