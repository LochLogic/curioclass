STATUS: FAIL
Line: days us-history-i 144-146

I read all three day files in order, including their teacher instructions, student prompts, home versions, short routes, exit cases, keys and handbacks. All three have genuine retrieval, a substantive Together check, sufficient scheduled individual work and fresh individual exits. The shared-copy arrangement leaves an individual marking task without its required text on day 146. The readiness defects originating in the section plan are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d146.md:19-20,39`, `items.csv:1246` | FIRM | lost | `s09-P146-1` instructs each student to circle the voice in two printed citations. The materials provide one shared student page for projection or reading aloud. The individual inquiry sheet, chosen folio, saved menu and log contain neither citation. Thirty students cannot circle text on one shared copy, and the paper-only route does not supply it. This breaks the opening's specified individual mark and scan. | Put the two invented histories and their common-speaker question above the inquiry on each existing inquiry front. Keep the folio on the reverse. Have students circle the repeated source there and retain the existing 30-second response and 90-second scan. |
| `d144.md:56,66` | SOFT | one-adult | The teacher guide is private, but several repair groups are directed to check against it while the adult guides the largest group. The day does not say how the other writers receive just their criteria. The one-minute check can work as a common oral check. | In the final minute read the relevant criteria aloud by panel number after everyone has written. Use the same procedure for a second panel and the combined short route. |
| `d145.md:20-21,40` | SOFT | engine | The fair notices are on the shared student page. The opening says to mark the independent notice without specifying how everyone records that selection on the supplied blank paper. Unlike day 146's explicit circling instruction, a written source name can complete this task. | Number the three notices aloud or on the display. Have each student write the independent notice's number and a short limit on personal paper before the scan. |
| `d145.md:58` | SOFT | engine | The response to the Together scan covers students marking only a web address. A more likely wrong mark is the Committee of Safety instead of the American minister. The existing branch does not explicitly cover that error. | Trigger the same comparison whenever the mark fails to identify the shared ministerial role. Contrast organizing the overthrow with supporting it, then have students retry independently. |
| `d146.md:63-67`, `u09-1/log.md:12` | SOFT | handoff | The saved log instructs students to continue on its back, which the preceding day's print instructions fill with the source leads. The new day supplies continuation paper and recognizes the occupied back, but the conflicting student instruction remains. | On opening the set, direct students explicitly to use the numbered continuation sheet instead of the back. Correct the saved log's printed instruction at its next authorized edit. |

**Counts: 1 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 144 | 0 | 1 |
| 145 | 0 | 2 |
| 146 | 1 | 1 |

**Data fixes for the lead:**

- `materials.csv`, `What did the inquiry establish?`, add that each printed front includes the two invented histories for `s09-P146-1` above the inquiry. Keep `per=student` and `used_days=146`.
- If the opening instead uses a written response on blank paper, change `items.csv`, `s09-P146-1`, from “Circle the voice” to “Write the speaker both histories cite.” Retain the source-count and firsthand-knowledge questions and synchronize the day and section instructions. This is an alternative to printing the citations individually.
- No change to the section's `days.csv` goals, minutes, standards or handback allocations is warranted.

**For the layer above:** The two day 144 readiness defects are recorded at their origin in the section report. The day 146 source hold remains binding under `s09.md:89`. The day 147 receiving-plan conflict is documented in the section report. No day 147 lesson file was present to verify its eventual implementation.

**Checked / not checked:**

- **Mechanical checks.** Both requested `dayshape.py` reports completed with no local finding. The normal filtered `lesson.py check` stopped because the sandbox provided no usable temporary directory. Its browser-disabled whole-repository retry had not finished at reporting time. The browser-disabled `lesson_course.py us-history-i 144 146` check completed with zero failures in the three days and their pieces. `frame.py check us-history-i` returned zero failures. Printed pagination and actual answer-box fit remain unverified.
- **Day 144.** The opening's first five minutes total 30 + 30 + 15 + 90 + 30 + 90 + 15 = 300 seconds. Modeling, retry and checking take another 2 + 2 + 1 minutes. Together takes 90 + 90 + 60 + 300 = 540 seconds. Individual work has five minutes for the previous report group and ten for the common paragraph. Thirty comparison checks at five seconds take 150 seconds within that paragraph period. The full day totals 10 + 8 + 9 + 15 + 5 + 3 = 50 minutes. Dropping Partners gives 45. The short route's lost prescribed repairs are recorded above. Home totals 38 minutes.
- **Day 145.** The opening takes 15 + 45 + 90 + 30 = 180 seconds before the five-minute repair. Together reserves 120 seconds for comparison and 90 for scanning, leaving 210 for correction and checking. Individual work totals 5 + 12 + 1 = 18 minutes, with 30 × 8 = 240 seconds of desk checks during revision. The full day totals 8 + 9 + 7 + 18 + 5 + 3 = 50 minutes. The short route keeps 45 and home takes 36.
- **Day 146.** The opening takes 30 + 20 + 30 + 90 + 10 = 180 seconds before the five-minute repair. Together's longest specified route takes 60 + 90 + 30 + 20 + 30 + 10 = 240 seconds. Four five-minute judgments plus seven comparison minutes fill the 27-minute individual block. Each desk pass takes 30 × 12 = 360 seconds, fitting the respective ten- and seven-minute windows. The full day totals 8 + 3 + 4 + 5 + 27 + 3 = 50 minutes. Removing Partners leaves 45. Home totals 40.
- **Preparation and marking.** The stated preparation totals are 10, 15 and 10 minutes. Day 145's additional reference work budgets 6 × 40 + 60 = 300 seconds. Marking budgets are 30 × 30 seconds = 15 minutes on day 144 and 30 × 20 seconds = 10 minutes each on days 145 and 146. The calculations agree with the headers. Actual copying, reference printing and marking speed are untested.
- **Engines and materials.** Each Together part has `Show: mark the page`, an individual attempt, an all-class scan and a teacher response. The individual blocks are 15, 18 and 27 minutes against the 13-minute floor. The previous exits select the report, format and outside-test groups. Each ticket gives 10 seconds for transition, 150 for answering and 20 for collection. No unsafe student use of the stack cutter, compelled personal disclosure or harm reenactment was found.
- **Reading load.** Used `lesson.words()` on student frames, item stems and separate pieces. The student-page counts are 204, 198 and 224. The research folios range from 199 to 228 words. Teacher-read passages and mutually exclusive assignments must be excluded when totaling an individual route. I did not establish a compulsory route exceeding the 450-word course ceiling. The tighter 360-word section target is sensitive to which prompts and credits are read aloud.

**Exit and check audit**

| Item | Where taught | Where the answer was sought and result |
|---|---|---|
| `s09-X144`, article and editorial | `d144.md:44,50-56` distinguishes reporting, institutional argument and attribution. | Checked `coverage.md:10-22`, readiness, all three repair panels, the school examples and `case-144.md:10-18`. The library messages are fresh. The editors' signature is source evidence for interpreting the position. |
| `s09-X144`, cartoon and guest opinion | `d144.md:46,60-62` teaches visual persuasion and the guest contributor's role. | The trophy sketch, pilot example and Gillam comparison do not supply the interpretation of the clock or the architect's proposal. The clock drawing agrees with its description. |
| `s09-X144`, why verify | `d144.md:38-40,54` and `coverage.md:13` separate attribution from proof. | Checked the student's earlier work and the exit text. The board, sketch, display, notes, folders and panels close at line 70. No same-case answer was supplied. |
| `s09-X145`, responsible agency and exception | `d145.md:46-50` teaches responsibility, authorship and the limits of institutional authority. The [information-quality page](https://www.archives.gov/about/info-qual) supports the exception. | Checked `site.md:10-32`, the spoken model and `case-145.md:10-12`. The fresh extract identifies the agency as the unit requires. Students still have to apply the exclusion to the donated letter. The extract does not give that application. |
| `s09-X145`, original record and independent check | `d145.md:40-42,54-66` teaches distinct origins, comparison with a record and matching evidence to a claim. | Checked the fair, petition, Palace account, funding example and all retries. The unanimity claim is new. Students must supply the independent community record and explain its bearing. The incomplete model answer is recorded in the section report. |
| `s09-X146`, observation, inference and unsupported assertion | `d146.md:45-55` distinguishes the reported damage, inferred explanation and unsupported accusation. | Checked `inquiry.md:10-14`, the saved website panels, practice prompts, folios and `case-146.md:10`. The register is a fresh situation. Its three statements are the material to classify. No classification is printed for students. |
| `s09-X146`, independent research check | `d145.md:62-66` and `d146.md:41,47,59,65-67` teach independent evidence, source limitations and research gaps. | Checked the bridge and well cases, the log, saved source leads, nine folios and register. The ticket requires a justified check for the student's own investigation. The log and packet close at line 71. No supplied answer addresses that particular research weakness. |
| `s09-P146-5`, evaluated source set | `d143.md:57-59` establishes the four roles. `d146.md:45-55,63-67` models the distinction between evidence and inference and applies the five source checks. | Checked all nine sets, `u09-1/log.md`, the menu, saved leads and teacher alternatives. Students must judge each source's usefulness and limitations, compare origins and support a provisional claim. The Philippines attribution needs the correction recorded above. |

- The daily checks use distinct stimuli from the reserved end-of-unit assessment. I found no demonstrated case of an exit answer being supplied to that same question.
- Timing conclusions are arithmetic and professional judgment from the written instructions, not observed classroom results. No factual verdict relies solely on memory.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)**

<!-- read-hashes {"day:us-history-i:144": {"courses/us-history-i/u09-2/d144.md": "80ee8e041822661f"}, "day:us-history-i:145": {"courses/us-history-i/u09-2/d145.md": "36b2de5f0bcb2e9f"}, "day:us-history-i:146": {"courses/us-history-i/u09-2/d146.md": "b8b4e310fa1134c4"}} -->
