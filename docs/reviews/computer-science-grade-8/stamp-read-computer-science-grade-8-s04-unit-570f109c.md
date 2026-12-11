STATUS: FAIL
Line: unit computer-science-grade-8 4

I read unit 4, “AI under test,” with its rendered facts, the grade 8 frame, scope and day rows, the four owned progression rows and their handoffs, the named standards and the unit-planning guidance. The cold read found six firm faults. Five were fixed in the unit plan. One remains in the required day list. School day 107 falls inside the math unit's days 93 to 115, although the ledger places that unit before day 107. The plan already gives a workable bridge. Table locations are from the cold read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:164 | FIRM | Cross-subject timing | The verbatim day 43 note says the math unit precedes school day 107. Its stated span extends through day 115. Field 3 and the frame's cross-subject table correctly treat readiness as conditional. | Correct the three upstream placements listed below and refresh the day list from the ledger. |
| s04.md:130 | FIRM | Respond-day evidence | The model retry names thick and thin lines but gives no card or results from which a student can judge performance. The first three retries also lack paired scoring examples. | Supply the card and results, the same-visit lottery retest, the boundary test and teacher-only scoring examples for the four slips. |
| s04.md:64 | FIRM | Assessment directions | “Audit the saved sample” leaves the required first wrong line, catching test, repair and usability judgment in the teacher key. A student could submit a correct observation without knowing a repair was required. | Ask for one repair note naming all four components in the student prompt. |
| s04.md:96 | FIRM | Model-card evidence | The practice card describes training and equipment. It gives students no risk claim to check against the results and no excluded use, although day 45 requires both. | Give the draft card a use, excluded use and testable risk. Ask for the group-specific advice supported by the table. |
| s04.md:51 | FIRM | Retrieval | The day 50 opener states a tester's problem and describes what to do on a miss, but asks the student for no response. | Ask for a display change that lets the tester distinguish a hit from a miss. |
| s04.md:20 | FIRM | Frame requirement | The unit uses vocabulary in context but does not identify the five to eight words taught in depth or distinguish the everyday and computing meanings as frame.md:155 requests. | Teach six words on the fruit cases, contrast the meanings of model and feature, and give the frame's two sentence supports. |
| s04.md:43 | SOFT | Retrieval depth | Day 42 supplies both comparison counts and asks only which pile stays apart. | Ask what the change from five to seven on the same ten test cards shows. |
| s04.md:93 | SOFT | Exit evidence | The day 50 exit separates correctness and usability but leaves the evidence for the correctness verdict implicit. | Request a first divergent step for a failed test or expected and observed results for a passing test. |
| s04.md:139 | SOFT | Teacher navigation | The course tool-asks link has no target in this checkout. The unit's paper directions remain usable. | Label the tool-asks document as planned until the course has that file. |

Counts: 6 FIRM, 3 SOFT.

For the layer above: In frame.md:294, change “after math grade 8's function unit” to “during math grade 8's function unit.” In scope-and-sequence.md:178 and the day 43 note at data/plans/computer-science-grade-8/days.csv:44, use “Math's function unit spans school days 93 to 115. On school day 107, use the model's table to show one output for each input if math has not yet taught functions.” This follows frame.md:314. Refresh the copied day 43 note after the ledger changes.

For the layers below: none.

Checked:

- All twelve day rows matched the ledger word for word in all six displayed columns after the edits. Checked section 4.1 ownership, daily skills and codes, kind counts, retrieval on days 42 to 51, readiness on days 41 and 53, day 58 retrieval and day 63 sampling.
- Checked the fruit, rule and game sequence, the four unplugged teaching days, the practices, paper and device routes, teacher-only live prompt, saved-output partial credit status, invented cases and equipment handling. The frame credits Mitchell and colleagues (2019) for teacher background. The plan marks the source for a build-time check. No grade 8 defaults file was present.
- The fruit key gives 20/25 with one false positive and four false negatives. The stamp item gives 24/32. The repeated-letter example gives three matching positions and two distinct letters. Traced both lotteries, ran all four score samples on both supplied inputs, and tested the badge bug and repair for a new badge and a duplicate.
- Checked the ten teaching-day exit shapes, the three readiness items, the four unseen assessment items and their response forms. Day 52 uses 3 + (8 + 9 + 7 + 11) + 5 + 2 = 45 minutes. Marking 30 papers at two minutes each takes 60 minutes after class. Day 53 uses 5 + 7 + 20 + 3 + 10 = 45 minutes. Three stations serve 15 pairs in five six-minute rounds.
- The required checker returned `PASS docs/courses/computer-science-grade-8/s04.md` and printed no unit 4 section-file lines.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Field 2 names six teaching words, with fruit-card examples and sentence frames.
2. Field 4 gives day 50 an answerable retrieval prompt.
3. Field 5 supplies the day 45 model card and the claim students check.
4. Field 5 asks for all four parts of the day 52 repair note.
5. Fields 5 and 7 give the day 53 retry cases, keys and paired samples and route each error group to its slip.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:computer-science-grade-8:4": {"docs/courses/computer-science-grade-8/s04.md": "570f109c0f9dc12e"}} -->
