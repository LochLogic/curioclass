STATUS: FAIL  
Line: days world-geography-and-ancient-civilizations-ii 87-91

I read days 87 through 91 in order, expanded their question references against the item rows, checked the student materials and followed the incoming and outgoing handoffs. All five days run the sources engine in substance. Each preserves thirteen independent minutes after coaching and closes practice before the exit. Day 90 has one additional blocking fault in the guided check. Its exit also depends on the deficient strip identified in the section report. The remaining findings concern the materials record, the precision of repair directions and support for the home version.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d090.md:50-54; items.csv:1088 | FIRM | key | `s08-P90-5` asks students to explain who handles **each** case and why. Its first case is explicitly called an “assembly decree.” A student can copy both the deciding body and the category for A directly from the question. The key requires that same identification. This breaks the same-question giveaway rule in AGENTS.md:114-117. The second case remains a useful application. | Replace the stem with `In fourth-century Athens, A is a proposed decree honoring one visitor. B is a proposed general law about contracts. Mark the case for special citizen lawmakers. Explain who handles each and why.` Keep both identifications in the key. |
| d087.md:81-86 | SOFT | ladder | The classroom explicitly contrasts shared language with political boundaries at line 41. The home sequence follows dates and reach without explicitly rehearsing that distinction before E87. The printed legend provides some support. | In the existing ten-minute Together block, have the adult ask what a settlement dot establishes and what different evidence would be needed to establish political control. Use the practice map. |
| d088.md:14,65; materials.csv:233 | SOFT | handoff | The day correctly returns and reuses Work 87, and its dependency is listed. The materials row omits day 88 from `used_days`. The actual handoff is available, so this is a ledger discrepancy without a lost classroom resource. | Add day 88 to the Work 87 usage list. |
| d088.md:104; d089.md:31-41 | SOFT | handoff | An E88 answer can give one valid motive while omitting the other. The named cues cover forced movement, empty land and Sparta's location. The general correction slot remains available, but its use for a missing second motive is unclear. | Add a cue asking the student to find a second opportunity. During the existing correction, compare a possible farming attraction with a different trading attraction before the changed route case. |
| d089.md:104; d090.md:32-42 | SOFT | handoff | E89 requires two eligible activities. A student who correctly excludes the repairer but supplies only one activity has a correction slot, though none of the three named cues addresses that omission. | Add `Name a second activity.` Have that student add a different eligible activity during the existing two-minute correction and check it against the participation note. |
| d090.md:34 | SOFT | other | Secure students are told to consider an extra hall. The page does not identify the changed decision or specify what to check. This is weaker than the changed-case direction in lessons.txt 70. | Ask whether opening a second hall changes the electorate or creates a second self-governing community. Check the answer against the community and eligibility rules within the existing five-minute repair. |
| d090.md:99 | SOFT | content | The review phrase “perspective: two sides of one event” names an earlier routine but can be read as a definition that limits an event to two viewpoints. Line 44 gives the sound definition. | Say `Review the earlier routine of comparing two accounts. A perspective is a person's point of view. Other perspectives may be missing.` |
| d091.md:41,55,114 | SOFT | handoff | The student direction appears to require the new clue immediately after the first correction. On a few-miss day the teacher intends to reserve that clue for coaching. On a widespread-miss day the coaching directions can send an unfinished student through exactly the same clue again. | Tell students to wait for the signal before opening the new-clue column. On the widespread-miss route, have the group finish and verify the attempted clue, with a changed example for anyone who already completed it incorrectly. |

Counts: 1 FIRM, 7 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 87 | 0 | 1 |
| 88 | 0 | 2 |
| 89 | 0 | 1 |
| 90 | 1 | 2 |
| 91 | 0 | 1 |
| **Total** | **1** | **7** |

Data fixes for the lead:

- `items.csv:1088`, `s08-P90-5`. Replace `stem` with the wording in the finding. Raise `version` from `2` to `3`. Keep the existing answer, look-fors, samples, code and skill. Raise the day draft version when the day is revised.
- `materials.csv:233`, `Work 87`. Change `used_days` from `87 89 98` to `87 88 89 98`.
- If the secure-writer task is made explicit as recommended, add it as a branch of `s08-P90-1`, with the corresponding answer and look-for that an extra hall alone changes neither eligibility nor jurisdiction. Raise its version from `2` to `3`.
- The chapter correction is counted in the section report.

For the layer above: The day 90 strip and selection citation need the section-level corrections already listed. The day 88 sensitivity flag and day 90 goal wording need the upstream changes specified in the section report. No further change to the unit's allocation or assessment demands is needed.

Checked / not checked:

- **Mechanical checks.** Both required `dayshape.py report` commands returned zero deviations. The filtered `lesson.py check` stopped because the sandbox lacked a usable temporary directory. The fallback `frame.py check` reported zero failures. Running the nonprinting day, piece and additional gate functions in memory produced no FAILs. The only day notes concerned the kit number 21 on days 87, 88 and 91.
- **Engines.** Each day uses Warm-up, Teach, Together, On your own, Partners and Exit ticket in that order. Each Together block includes `Show: mark the page`, a teacher scan and a response to widespread confusion. The teacher names the previous work used to select coaching. The short version drops Partners throughout.
- **Time.** Each full day totals 8 + 9 + 5 + 18 + 5 + 5 = 50 minutes. Omitting Partners leaves 45. Each home version totals 5 + 10 + 15 + 5 + 5 = 40 minutes. The following arithmetic includes the busiest stated routes.

| Day | Opening and teaching | Together and independent work |
|---|---|---|
| 87 | 60 seconds distribution + 60 hook + 240 priority + 30 retrieval + 90 scan = 480 seconds. Teach uses 1 + 2 + 2 + 4 = 9 minutes, including 10 × 12 seconds for recording. | Together reserves 60 seconds to mark and 30 × 2 = 60 seconds to scan. Independent work uses 5 + 4 + 5 + 4 = 18 minutes. The remaining 20 × 12 = 240 seconds of recording and 30 × 10 = 300 seconds of feedback occupy separate windows. |
| 88 | 60 seconds distribution + 20 directions + 3 × 90 scans + 10 confirmation + 30 retrieval + 90 scan = 480 seconds. Teach repeats the 300-second routine and retains four minutes for the model. | Together uses 60 seconds to mark and 60 to scan. Independent work uses 5 + 4 + 4 + 5 = 18 minutes. A group of up to ten permits three scans of 10 × 3 seconds. The final 300 seconds cover 30 × 10-second practice checks. |
| 89 | 60 seconds distribution + 120 correction + 120 changed case + 60 verification + 30 retrieval + 90 scan = 480 seconds. Teach uses 5 + 4 minutes. | Together uses 60 seconds to mark and 90 to scan. Independent work uses 5 + 4 + 3 + 6 = 18 minutes, with 30 × 10 seconds of feedback during the final five. |
| 90 | The same 480-second opening allocation as day 89. Teach uses five minutes of review or retry and four for the reform model. | Together uses 60 seconds to hear and mark the cases and 90 to scan. Independent work uses 5 + 4 + 5 + 4 = 18 minutes, with 30 × 10 seconds of feedback across the last five. |
| 91 | The same 480-second opening allocation as day 89. Teach uses 5 + 4 minutes. | Together uses 60 seconds for the ordered marks and 90 to scan. Independent work uses 5 + 4 + 5 + 4 = 18 minutes. The last 300 seconds cover 30 × 10-second checks. |

- **One adult.** Fifteen simultaneous pairs use 60 seconds each way, 120 seconds for verification and 60 seconds for recording. The solo floor survives the entire five-minute coaching slot on both schedules. Each exit reserves 60 seconds for closure, distribution and neutral reading, 210 seconds for individual answers and 30 seconds for collection. These are tight allocations, especially the day 88 scans, but I did not establish a separate impossible timing sum.
- **Preparation and marking.** Preparation is six minutes of copying with parallel setup and three minutes for stack cutting and distribution preparation. Ordinary marking is 30 × 20 seconds = 10 minutes. Day 90 explicitly allows 30 × (30 + 10) seconds = 20 minutes for its six-entry strip. Actual copying and marking speeds were not tested.
- **Reading load.** Using `lesson.words()` with expanded student references, the main student page, current work piece, exit case and exit stem total approximately 316, 300, 325, 315 and 335 words respectively. I checked the additional prompts, read-aloud directions and relevant portions of reused sheets. No independent-reading breach of the 400-word course ceiling was established. The five home blocks contain 125, 131, 123, 111 and 122 words. Kit 21's teacher-prose rule in `voice.txt:1,4` supersedes the older 750-word default.
- **Handoffs.** Day 86 returns its tickets immediately and records remaining priorities. Day 87 uses those priorities without waiting for another assessment return. Days 88 through 91 return the preceding practice and ticket privately and provide repair or coached retries. Day 92 receives the day 91 materials and addresses U and G at `d092.md:31-41,59`. The section retains the speech and constitutional material for day 98.
- **Safety and sensitivity.** The opener and days 88 and 89 name exclusion and coerced labor, allow private writing or a pause, prohibit reenactment and provide a response to slurs. No student must disclose personal circumstances. The stack cutter remains a teacher preparation tool.

**Question-by-question evidence and answer exposure**

| Item | Where the required knowledge is taught | Where I looked for its answer |
|---|---|---|
| `s08-X87` | `d087.md:39-45,53-55`; `work-87.md:11-23`. Symbol meaning, date order, reach and different evidence of government are taught separately. | The opening tribute, marsh example, student frame, practice map and `case-87.md:11-21`. The new paired coastlines require an inference. The legend supplies observations, with no conclusion about continuous government. Practice closes at line 65. |
| `s08-X88` | `d088.md:41-47,57-65`; `work-88.md:15-31`. Land scarcity, trade, existing communities and the movement of language or practices are taught. | The dock and bay sketches, route comparison, previous map, student frame and `case-88.md:11`. The dispatch supplies conditions but students must connect the motives to an exchange. Practice closes at line 69. |
| `s08-X89` | `d089.md:43-55,61`; `work-89.md:11-25`. Self-government over territory, voting status, debate, voting and qualified jury service are taught. | The tribute, visitor and citizen profiles, team comparison, eligibility sort and `case-89.md:11-15`. The new jurisdiction and cart-repairer facts permit the inference without printing the voting conclusion. Practice closes at line 71. |
| `s08-X90` | `d090.md:44-60`; `work-90.md:11-25`. Separate reforms, written records, proposal preparation, assembly voting and chance selection are taught. | The reform notes, fountain and stair proposals, council frame and `case-90.md:11-19`. The combined strip leaves the functions and purpose unanswered. Its writing-space defect is counted in the section report. Practice closes at line 70. |
| `s08-X91` | `d090.md:46`; `d091.md:43-57`; `work-91.md:13-23`. Official duties, direct decisions, representative decisions and influence without voting are taught. | The contest rule, notice, minutes, repair table, seating example and `case-91.md:11`. The new permit exception requires applying both obligations and decision procedures. Practice closes at line 67. |
| `s08-P87-5`, `s08-P88-4`, `s08-P89-5` | `d087.md:41-49`, `d088.md:43-51`, `d089.md:43-55`. | Checked the map legends, city and port symbols, participation note and profiles. The marks require applying the taught distinctions. |
| `s08-P90-5` | `d090.md:50`; `work-90.md:19`. | Checked both proposed cases against the key. The first case supplies the deciding body in its own description, as reported above. |
| `s08-P91-5`, `s08-P91-6` | `d089.md:51,61`; `d091.md:47-51`; `work-91.md:13,19`. | Checked the printed ballot question, covered meeting minutes, election notice and role descriptions. The majority threshold is explained before application. The meeting result is withheld until independent work. |

- Checked the remaining practice and retry references against their rows and work sheets. Historical verification used the linked sources in the section report, particularly [Thucydides](https://www.gutenberg.org/files/7142/7142-h/7142-h.htm), [the constitutional account](https://www.gutenberg.org/files/26095/26095-h/26095-h.htm) and [Blackwell](https://generales.uprrp.edu/humanidades/wp-content/uploads/sites/5/2018/09/AthenianDemocracy.ABriefOverview.pdf). No historical finding rests on memory.
- No physical print inspection, classroom trial, comprehensive blind key read or separate sensitivity read was completed. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:87": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/d087.md": "210e29bebde63b8c"}, "day:world-geography-and-ancient-civilizations-ii:88": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/d088.md": "47a703c338a177bb"}, "day:world-geography-and-ancient-civilizations-ii:89": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/d089.md": "367364327979474f"}, "day:world-geography-and-ancient-civilizations-ii:90": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/d090.md": "4c94ec7a241b3540"}, "day:world-geography-and-ancient-civilizations-ii:91": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/d091.md": "2cda6f77fd580460"}} -->
