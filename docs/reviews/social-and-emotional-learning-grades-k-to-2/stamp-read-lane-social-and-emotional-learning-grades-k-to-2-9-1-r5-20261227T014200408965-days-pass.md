STATUS: PASS
Line: days social-and-emotional-learning-grades-k-to-2 83-85

I read days 83 through 85 in full, including their home and shortened paths, against section 9.1, all 15 accompanying pieces, the unit plan, the applicable course rules and the relevant CSV rows. The three days teach the intended progression from sizing a problem to asking for help and starting an unattended job. Every exit uses a new situation, and the receiving days provide the planned repairs. I found no FIRM fault. The pages are ready for Claude's final read, with four SOFT findings.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d083.md:63 | SOFT | handoff | The section plan at u09-1.md:67 allows the teacher to select children needing a pause from day 82's retry or today's opening. The day names only yesterday's early starters. Day 82 rehearses the most missed step, which can be talk or feedback instead of a decision, and discards its records at the end. Today's opening already provides an observable alternative. | Replace “Help yesterday's early starters pause with one piece for a minute” with “For one minute, help children who reached early yesterday or in today's opening pause before moving a piece.” |
| d083.md:93, d084.md:91, d085.md:91 | SOFT | handoff | The three Tomorrow lines name the return and next activity but omit the sign of the error and the action it triggers, as requested by LESSON-DAY.md:145-149. The actual receiving pages carry B, M and A respectively, so no repair is lost. | On 83 add “If the drawing leaves the problem unfixed, replay starting the lid job.” On 84 add “If a child only names the helper, practice turning the name into a request.” On 85 add “If a child marks medium or big, compare the name card with the wobbling shelf.” |
| d084.md:47-49 | SOFT | other | “The first row of Which helper?” contains the upside-down name card and jump rope. The broken window is the first picture of the second row, beside the drum duet reserved for day 85. The print instruction to display pictures singly protects the new case, but the row reference makes an accidental early reveal easier. | Replace the row reference with “Show only the upside-down name card from Which helper? Turn it together. Show only the broken window next.” |
| d085.md:37-39 | SOFT | engine | The exact request for the lost crayon is spoken before P85-2, and the pause is named before P85-1. This is the planned coached repair of M, and children still perform the pause and request themselves. The opening would give clearer evidence of retrieval if the teacher elicited the old pause before supplying its words. | Ask P85-1 first, watch every child show the pause, then supply “stop, breathe” and the card on a miss. Keep the modeled contrast and both request exchanges. |

**Counts: 0 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 83 | 0 | 2 |
| 84 | 0 | 1 |
| 85 | 0 | 1 |

The shared Tomorrow finding is counted once on day 83.

**Data fixes for the lead:** In `ledger.csv:854`, change the `note` for `u09-1,84,case,lost crayon` from `Day 84 help retrieval only.` to `Day 84 help retrieval and day 85 repair of a name without a request.` Day 85 uses that same case at lines 37-39 and 59, as required by u09-1.md:39. Use the ledger's writing command. No item, key, error or handback changes needed.

**For the layer above:** none. The planned repair, shortened schedules and daily goals can be retained.

**Checked / not checked:**

- **Mechanical checks.** Both verbose `dayshape.py report` runs completed. Neither named section 9.1 or days 83-85. The sole finding was in section 3.2, day 27. `frame.py check` returned zero failures.
- **Lesson check limitation.** The requested filtered `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. The repository's `lesson_course.py` checker, run for days 83-85 with browser printing disabled, returned zero failures across all three days and their pieces. Its two informational notes refer to section numbers 8.2 and 9.3. The corresponding work is present through days 76 and 91. Printed page counts and physical slip fit remain unverified.
- **Engine and schedule.** All three use `people-skill` in the prescribed order. Retrieval, the Together check, the teacher's response to misses, private work, the exit and the next return are present.

| Day | I1 retrieval | I2 every child and teacher response | I3 private work | I4 exit and return |
|---|---|---|---|---|
| 83 | Lines 37-39, pause and safe fix | Line 51, cards, scan waiting palms and repeat | Line 63, three minutes, first minute of coaching for the selected group | Lines 67 and 93, drawing returned on 84 |
| 84 | Lines 37-43, school helper, safe start and offer | Line 49, cards, check every helper and repeat the adult call | Line 61, three minutes, first minute for B | Lines 65 and 91, fixed calls returned on 85 |
| 85 | Lines 37-39, pause and request during repair | Line 45, try it on the signal, scan and restart | Lines 57-59, three actual private minutes within five, first minute for M or B | Lines 65 and 91, size marks returned on 86 |

- **Minutes and one adult.** Day 83 totals 4 + 5 + 3 + 2 + 3 + 3 = 20 minutes. Day 84 totals 5 + 2 + 5 + 2 + 3 + 3 = 20. Day 85 totals 5 + 2 + 3 + 2 + 5 + 3 = 20. Fifteen pairs work simultaneously, so an exchange takes 2 × 45 = 90 seconds. Three exchanges and 30 seconds for changes fit five minutes. Day 85's private-work part uses 15 + 180 + 90 + 15 = 300 seconds, with the exchange excluded from the independent-work floor. Each coached group gets two unaided minutes after the planned minute of support. The other children have named work throughout.
- **Exit logistics.** Day 84 uses 15 + 45 + 90 + 30 = 180 seconds. The retained individual picture calls precede partner dictation. Hearing all 30 children serially would require 30 × 45 = 1,350 seconds, so the distinction matters. Unclear records have a separate arrival slot of 45 seconds per child before feedback. The maximum possible additional arrival time is 22½ minutes if all 30 need clarification. Actual demand is untested. Ordinary after-class marking is 30 × 20 seconds = 10 minutes.
- **Alternate paths.** Day 83's kindergarten bridge totals 4 + 1 + 5 + 2½ + 1½ + 3 + 3 = 20 minutes. Its weekly combination totals 4 + 5 + 5 + 3 + 3 = 20. The four-session-short day 85 replaces the opening with 60 + 60 + 90 + 90 = 300 seconds and changes the coaching group. The receiving pages on days 86, 90 and 91 carry the promised weekly return, bow rehearsal and shared tidy. Each home path totals 15 minutes.
- **X83, `items.csv:380`.** The safe first fix is retrieved at d083.md:39, modeled at lines 45-47 and practiced at lines 55 and 63. Checked the shelf story, job cards, meter, student mat, spoken examples, home instructions and View 83. The fallen bookmark and known page are new. Nothing gives the child the particular drawing or solution. The key accepts either recovering the bookmark or saving the place.
- **X84, `items.csv:381`.** Addressing a helper is modeled at d083.md:45-49 and rehearsed at d084.md:39-43 and 49-53. Checked the helper pictures, job scenes, loose signs, folder, spoken examples, home instructions and View 84. The folding mural sheet is new. The available names and loose symbols do not give a completed request. The key allows either helper and equivalent directed requests.
- **X85, `items.csv:382`.** The three sizes are taught at d083.md:43-45, sorted at d084.md:47-53 and applied at d085.md:57-61. Checked the earlier lost-crayon request, sort scenes, hidden meter, student mat, home instructions and View 85. An intact crayon within reach is a different problem from a missing crayon. The answer is absent from the scene and spoken directions. The third space agrees with the key.
- **Content and access.** All 14 practice and exit item references resolve. The three goal mappings, materials, safety entries, day numbers, section references and exit stems agree with their records. Each student page contains 24 words by `lesson.words()`. The pages direct the adult to read or sign everything. No independent reading load above the course cap was found. The pictures were checked for factual agreement, without judging artistic quality. The safety, private response, adult voicing and disclosure instructions are present.
- **Sources.** The stories and pictures are recorded as Curio Class originals. The unit's background alignment is consistent with [What Is SEL?](https://casel.org/what-is-sel/) and the [CASEL framework](https://files.casel.org/CASEL-SEL-Framework-11.2020.pdf#page=2). I also opened the cited [Terms of Use](https://casel.org/terms-of-use/). No finding rests on memory. Classroom performance, translation quality and a separate blind key read were outside this read.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:83": {"courses/social-and-emotional-learning-grades-k-to-2/u09-1/d083.md": "f34c8b534af9269c"}, "day:social-and-emotional-learning-grades-k-to-2:84": {"courses/social-and-emotional-learning-grades-k-to-2/u09-1/d084.md": "e0782325a568a498"}, "day:social-and-emotional-learning-grades-k-to-2:85": {"courses/social-and-emotional-learning-grades-k-to-2/u09-1/d085.md": "93bd39ab4c2dbeed"}} -->
