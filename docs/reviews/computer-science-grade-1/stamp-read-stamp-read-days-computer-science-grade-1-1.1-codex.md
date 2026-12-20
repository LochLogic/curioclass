STATUS: FAIL
RIPPLE: none

# Computer Science, Grade 1, section 1.1

Full independent read of days 1, 2, 3, 4 and 6.

## FIRM faults

1. **`d003.md:31–39, 109–113` – The student page gives away an assessment answer.** The instruction “Use two hands” supplies the correct choice for `s01-E1a1`. The preceding warm-up also brings out `rules.md`, which explicitly labels that choice. Nothing withdraws either prompt before the private observation. This compromises the action evidence for 15 children. Section plan lines 19 and 41 require independent evidence with worked cards removed.

   **Fix:** Delete “Use two hands” from the student page. Retain the safety instruction in the teacher header. End the warm-up with “Put the rule strips away.” Issue the matching page after collecting the private action choices.

2. **`d003.md:87–89`, `d004.md:85–87`, `d006.md:90–92` – The shorter path does not run as written.** The scope and sequence, lines 205–212, requires a 25-minute alternative. Day 3's five station waves consume ten minutes. Retrieval, observation, setup, sign-out and exit, and cleanup consume the remaining 20. Prestaging cards saves no allocated minutes. Day 4 likewise offers only precutting. Day 6 shortens comparisons that happen alongside repairs, saving nothing for a child needing every repair.

   **Fix:** Replace each shorter instruction with a timed 25-minute sequence. Identify the practice removed, specify the shorter station rounds and switches, and preserve individual assessment, missed-part retries and device cleanup. Refer the incompatible timing requirements below to the lead before finalizing these alternatives.

3. **`d006.md:76–86` – The home retry cannot be administered from the supplied home view.** The parent is told to read the fresh clues. The block names only `s01-P3`. The 14 workstation clues, two alternative rule prompts and four ticket prompts are absent from its generated question list. `station.md` supplies six unlabeled views and preparation instructions. It supplies no spoken clues. The other retry pieces put their directions in teacher-only notes. A parent must invent the assessment or find another page without instructions.

   **Fix:** Direct the parent to print the assigned fresh pieces, use the corresponding teacher-page Piece notes and read the selected prompts from On your own in order. Identify where to find the private key. Preserve collection of the screen prediction before revealing the missing-action task. Give the equivalent Piece notes direction for the sound scene in `d003.md:83` and the sticker request in `d004.md:81`.

4. **`d001.md:99–101`, `d002.md:101–103`, `d003.md:101–103`, `d004.md:99–101`, `d006.md:104–106` – Required source credits are incomplete.** The first two pages name the archive lessons. None names the additional background references assigned to its day in `sources.csv:2–6`. The last three simply claim original authorship. `LESSON-DAY.md:292–293` requires the informed-by credit even for original work. The course frame, lines 43–46, also specifies the standards credit.

   **Fix:** Keep `credit: ours`. Add the prescribed standards credit and concise informed-by titles under Credit, using the following source assignments. Trim other prose to stay within 450 words.

   | Day | Background source IDs |
   |---|---|
   | 1 | 1A, 1B, 1D |
   | 2 | 1A, 1C, 1D, 1E |
   | 3 | 1D, 1E |
   | 4 | 1B, 1D |
   | 6 | 1B, 1C, 1D, 1E |

## SOFT notes

1. **`d006.md:13, 24, 56–60, 118`.** Specify neutral numbered or patterned tabs for the workstation clues. A child needing only the speaker job and another needing only the camera name can otherwise hold identical single-view slips without knowing which spoken clue belongs to them. Match the teacher's cue to the tab without identifying the answer.

2. **`d001.md:91, 103–121`, `d002.md:93, 105–119`.** The sentence frames appear only in teacher copy. Print “I help ___ by ___” and “The ___ lets me ___” beside their respective practice directions, as `LESSON-DAY.md:207–208` specifies.

3. **`d001.md:87`, `d002.md:89`.** Quantify the five-minute reduction on these days too. “Shorten demonstrations” and “Shorten echoes” leave the teacher to work out which partner turns survive.

4. **`d003.md:99`, `d004.md:97`, `d006.md:102`.** Tomorrow should identify the observable errors that trigger the next response. Name the sound-direction and volunteered-name confusions, the sticker-sharing and silent-refusal responses, and the unresolved handoff evidence carried into day 7.

5. **`d004.md:55–65`.** Explicitly collect or cover the practice refusal and reporting cards before revealing the sticker slip. Hiding the model and lock leaves the disposition of those two labeled cards unclear.

## For the layer above

- **Day 4 timing conflict.** `s01.md:43` allocates five minutes to modeling and two to the exit. `u01-1.md:159–163` and `days.csv:5` allocate four and three. The day follows the section and ledger. Reconcile the unit plan. The three-minute exit accommodates the specified individual sketch, scan and two explanations.
- **Short periods.** The section needs an explicit shorter schedule for the observation, device rotation and response days. The day writer cannot retain every prescribed duration within 25 minutes. Settle those allocations without dropping assessed evidence.
- **Keyboard slip classification.** `keys.md` is a student picture slip, but `scripts/lesson.py:3252–3256` classifies blank filenames beginning with `key` as teacher keys. The print template consequently labels the slip teacher only. Correct the classification while preserving the published item IDs.
- **Judged samples.** In the five reviewed days, 29 judged rows repeat the answer as their sole sample. `LESSON-DAY.md:100–103, 410–411` calls for a meeting and a nonmeeting sample. Supply the missing contrasting responses in the ledger. The wrong-answer rows already provide useful starting material.

## What I checked

Read the repository rules, lesson-day specification, course defaults, relevant frame and scope provisions, unit and section plans, all 37 non-day pieces, and the five named days in order. Compared the days against the requested ledgers, handbacks and source assignments.

| Day | Class minutes | Home minutes | Teacher words | Student words |
|---|---:|---:|---:|---:|
| 1 | 30 | 21 | 446 | 29 |
| 2 | 30 | 20 | 443 | 25 |
| 3 | 30 | 20 | 449 | 23 |
| 4 | 30 | 20 | 446 | 27 |
| 6 | 30 | 22 | 445 | 28 |

All 35 directly referenced item IDs resolve to their assigned days. The four additional observation stems match the corner and queue pieces. All five exit stems match the corresponding piece notes. Full-period headings, minutes, materials and safety fields match the section and ledger. The reserved assessment situations are distinct from their preceding practice situations.

The disclosure wording matches `docs/courses/health/APPROACH.md:80–83`. The classroom cases are explicitly invented. I found no request for personal details, home equipment or real credentials, and no child singled out as the mistake.

**Gates.** Frame and sequence checks returned zero failures. The normal plan command stopped on missing `markdown`. Read-only plan, day and piece check functions returned zero failures with an import-only placeholder for that unused renderer. The baseline-writing course gate was excluded under the read-only instruction.

### Outside sources checked

- **1A.** [IT around us](https://www.raspberrypi.org/curriculum/archived/key-stage-1/computing-systems-and-networks-it-around-us), including [Using IT safely](https://www.raspberrypi.org/curriculum/archived/key-stage-1/computing-systems-and-networks-it-around-us/using-it-safely) and [What is IT?](https://www.raspberrypi.org/curriculum/archived/key-stage-1/computing-systems-and-networks-it-around-us/what-is-it). The public objectives support the stated background use.
- **1B.** [Heads Up](https://consumer.ftc.gov/articles/heads-up) supports keeping passwords private and seeking adult help.
- **1C.** [Computer mice and mouse alternatives for low vision](https://www.perkins.org/resource/choosing-computer-mouse-low-vision/) supports the distinction between alternative controls and magnification.
- **1D and 1E.** [Peripheral devices](https://www.open.edu/openlearn/mod/oucontent/view.php?id=112559&section=_unit3.5) and the [hardware quick-start guide, page 2](https://dl.dell.com/manuals/all-products/esuprt_laptop/esuprt_chromebook/chromebook-13-3380-laptop_setup%20guide3_en-us.pdf#page=2) support the external-part and sound-direction content.
- [2026 CSTA PK-12 Computer Science Standards](https://csteachers.org/2026-csta-pk-12-computer-science-standards/) supports the three cited systems standards. [Shared-computer security guidance](https://its.ucsc.edu/security/training/docs/scenarios.pdf#page=15) supports the sign-out distinction.

**Memory and limits.** The anticipated errors A through L are identified by the curriculum as memory-based. Timing feasibility is a desk calculation, without a classroom trial. I did not inspect art, render print pages, access restricted archive lesson downloads or review a day 5 page, which is absent from this checkout. I checked its planned assessment and return through the supplied rows and pieces. No files were changed.

<!-- read-hashes {"day:computer-science-grade-1:1": {"courses/computer-science-grade-1/u01-1/d001.md": "e1e6f6505d18f42e"}, "day:computer-science-grade-1:2": {"courses/computer-science-grade-1/u01-1/d002.md": "6aa0468e6315c3ab"}, "day:computer-science-grade-1:3": {"courses/computer-science-grade-1/u01-1/d003.md": "2dfdf073a7055ae6"}, "day:computer-science-grade-1:4": {"courses/computer-science-grade-1/u01-1/d004.md": "6e4647838aed1a47"}, "day:computer-science-grade-1:6": {"courses/computer-science-grade-1/u01-1/d006.md": "606b1145fbf224f6"}} -->
