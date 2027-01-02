# Cold key read: chemistry unit 7, 2027-01-02

Run: chemistry-u07-20270102-1. Full read of 20 items. 17 solved cold, 3 unsolved (s07-X99, s07-T1a, s07-T2a).
No blocking fault was found in the 17 solved items. The unit has not had a complete read until the 3 unsolved items are read.

## Exposure

None. Files opened before reveal:

- docs/pipeline/briefs/key-read.md, this run's packet.md, its nine pictures, and answers.csv
- through `view`: u07-1 two-scenes, cooling-pairs, heating-plan, covering-frames, box-choice, water-gain
- through `view`: u07-2 exit-92, build-log, test-log, input-cards, exit-94, recommendation, sun-record, change-record,
  retest-record, revised-record
- through `view`: u07-3 parallel, repair; u06-3 readiness

The packet itself printed the student page of d098, signal-record and signal-plan. CLAUDE.md files were shown by the
tool; they only point to AGENTS.md, which was read after reveal as the brief says.

## Unsolved items

| Item | What was missing | What the next reader needs |
|---|---|---|
| s07-X99 | The case on the strip. The directions say this learner had strip 3, but the strip page shows only the marker for s07-P99-3 and its words are in neither the packet nor the directions. | Copy the exact printed words of s07-P99-3 into the directions file. |
| s07-T1a | A filled change record and retest record. Only blank forms were supplied. | A made-up sample of both, labeled "Sample for checking keys only. Not class results." |
| s07-T2a | A filled day 94 recommendation and day 97 revision. Only the blank form was supplied. | A made-up sample of both parts, with the same label. |

These are gaps in the read's directions, not proven faults in the items. None was invented, because the brief says to
use only data given. For T1a and T2a the locked answers say what finished work must show and where. After reveal, the
blank forms were seen to ask for every part the two keys score. That is not a pass.

## Comparison with the key

All 17 solved answers agree with the key and would earn full credit. Checked numbers:

- X91: 2,006.4 J and 2,675.2 J
- X93: 2,090 J and 836 J, difference 1,254 J
- X94: 3,000 J leaves
- X96: 0.20 and 0.15
- T1b: 560 J against 500 J; 0.28 and 0.20; only design C passes every limit
- T1c: 1,440 J. The other designs' remainders in the scoring notes (1,600, 1,400 and 1,420 J) are right.
- T2c: 560 J, 60 J, 160 J for 2 tokens. The figures for A, B and D in the scoring notes are right.

The listed wrong answers would not earn full credit on any solved item.

## Faults

Blocking: none found in the 17 solved items.

Small:

1. s07-X90. "Recommend one arrangement for heating water" follows three devices, so "arrangement" could be read as a
   combination that includes the wind device. Small because the key's first point needs only the smooth panel heater,
   and mentioning the wind device costs nothing. Suggest: "Recommend one of the two water heaters." Stage: data.
2. s07-T2b. "The sheet gives the energy supplied to two of these jobs" depends on the student's split. With the
   drive and the generator in separate jobs, the 2,000 J at the shaft is supplied to the drive's job and the 500 J
   pass is the generator's output. Small because the scoring notes accept another sensible split and score the test
   by 2,000 J at the shaft and 500 J out. Suggest a line in the scoring notes saying a test may run across two jobs.
   Stage: data.
3. s07-T1d. The second point needs three separate parts (dependence, what the signal adds, one cost or risk), so a
   student with two right parts gets nothing for them. The stem asks for all three, so no right answer is marked
   wrong. Suggest keeping it, or splitting the point. Stage: unit plan or data.
4. s07-T2c. "Count it only once in your account" tells the student to avoid the listed 1,120 J error. Small because the
   student must still find the amount and show the joint. Suggest: "Write the energy that crosses this joint and use it
   in your account." Stage: data.
5. Number reuse only. The X93 device gain (2,090 J, 100 g by 5 °C) is also the gain from the supplied retest record, and
   its 1,254 J difference is also the gain from the supplied test record (100 g by 3 °C). Both are used after X93, and
   only if a test failed. No case is reused. Stage: section plan.

## Full-read checks

- Reuse: ledger searches before chemistry for greenhouse, generator, crank, garden, foil and frozen. The reading desk,
  greenhouse and garden signal cases show as held for this unit only. Grade 4 has a clinic wind generator and a pull-cord
  marker lamp, which are different cases. A search for "ice" matched parts of other words and its output was cut off,
  so the ice carrier case was not properly checked.
- Facts: the cases are invented for practice. The specific heat of water, 4.18 J/(g °C), was judged from knowledge; no
  source row or source page was opened.
- Pages held back by the tool: none.

## Not checked

- The teacher halves of the day pages, d088 to d097 and d099. The directions say not to open them, so it is not known
  whether a day page prints or reads a held case before its check. The directions also say those pages are not written
  yet, but the tool listed them as pages that can be viewed.
- UNIT-PLAN.md rule 4 was not opened; the reuse check followed its summary in the brief.
- Practice items s07-P99-1 to s07-P99-7: not in this run.

## Own errors and rules broken

- The brief says to open files with the Read tool only. The brief itself was printed with `cat`. Nothing else was.
- Several `view` commands, and later several ledger searches, were sent together rather than one at a time. The save and
  the reveal were separate, and the save was checked first.
