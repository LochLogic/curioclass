STATUS: FAIL
Line: unit computer-science-grade-8 4

I read Unit 4 in full with its generated facts, frame, scope and sequence, day rows, progression handoffs, four named standards and the shared unit-plan and computer science guidance. The cold read found five hard faults. Four were repairable in the unit. The day 43 note still prints a prerequisite timing claim that the frame makes conditional. The unit gives teachers the correct bridge, but the required verbatim day list preserves the faulty claim. Locations below refer to the revised file.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:164 | FIRM | Prerequisite timing | The copied day 43 note places math's school days 93 to 115 before school day 107. Frame line 314 guarantees readiness only if math taught functions early in that span. | Correct the source wording listed under “For the layer above,” then refresh the day 43 row. Open. |
| s04.md:61 | FIRM | Assessment evidence | Day 52 called for a new test-results table and model card. The item supplied the counts in a sentence, and its passing answer could earn full credit without using the card. | Print the shape-by-stamp table and require the use decision to connect a training condition from the card to a limit shown in the counts. Fixed. |
| s04.md:61 | FIRM | Error key | The miss assigned to A cited eight flagged diamonds, the count for one subgroup. Letter A diagnoses a judgment based on the overall hit count. | Use the actual overall score, 24 of 32, in the answer that wrongly approves every use. Fixed. |
| s04.md:133 | FIRM | Independent retry | The day 53 retry told students to repair the line that adds two. A student who missed locating the first wrong line could complete the retry without locating any fault. | Supply a fresh two-line counter and its requirement. Keep the diagnostic test, repair and labeled result in the teacher key. Fixed. |
| s04.md:18, 91 | FIRM | Practice handoff | The benefit-risk chart stopped on day 46 despite the frame assigning it through day 48. The day 48 exit also omitted the required statement of what a person must still check. | Update the chart with changed chances and exclusions on day 47. Use it on day 48 for a test-backed verdict and the outstanding human check. Fixed. |
| s04.md:64 | SOFT | Student directions | “Audit the saved sample” leaves students to infer the evidence the teacher will score. | Ask for one bug report giving the first wrong line, a catching test with expected and observed results, the repair and a separate judgment about the display. |
| s04.md:51 | SOFT | Retrieval prompt | Day 50 describes two outcomes that both print “done” and goes straight to the response to a miss. | Ask “What display change would let a tester tell the outcomes apart?” before giving the teacher's follow-up. |
| s04.md:43 | SOFT | Retrieval depth | The day 42 opener gives both accuracy counts and asks only which pile stays apart. | Ask students to use the two counts to explain what improved and why the same ten held-out cards matter. |
| s04.md:18 | SOFT | Disposition | The frame places dispositions in unit plans. The original plan modeled critical thinking without naming it. | Name critical thinking alongside the chart update already being repaired. Fixed on that line. |
| s04.md:139 | SOFT | Tool reference | The course tool-asks link has no file at its destination in this worktree. | Mark the course page as planned and link the existing instrument list until the course page is available. |
| s04.md:139 | SOFT | Tool description | Day 48 names the teacher's tool, job and fallback, but leaves its key/light mark and fit judgment implicit. | Mark it key for generating the class output and say it fits on the teacher's screen when the school has an approved tool. |

Counts: 5 FIRM, 6 SOFT.

For the layer above: In the frame's Unit 4 rationale (frame.md:294), replace “after math grade 8's function unit” with “during math grade 8's function unit, with the day 43 bridge if needed.” In scope-and-sequence.md:178 and the day 43 note in days.csv:44, use “Math grade 8 teaches functions during school days 93 to 115. If students have yet to study functions by school day 107, show one input and its output in words on day 43, without function notation.” Keep frame.md:314's conditional timing and both subjects' scheduled days. Refresh the copied day row after the source correction.

For the layers below: none.

Checked:

- Compared all six printed columns, word for word, for days 42 to 53. All 12 rows match. Section 4.1 owns the four assessment items. The six understanding, one fluency, three application, one check and one respond days match the header.
- Matched the four owner rows and standards to the grade 7 prerequisites, readiness on day 41, retrieval openers, four unplugged teaching days, grade 9 and 10 handoffs, day 58 retrieval and the two Unit 4 parts of day 63. The day 52 record carries forward unscored.
- Traced the fruit results (20/25, one false positive and four false negatives), both lottery rules, and the repeated letters in the guess (three positions, two distinct letters). For the score lists, Pine prints labeled 6 and 7, Oak prints bare 6 and 7, Elm prints 4 and 7, and Ash stops at the undefined call. Traced the badge bug, its repair and the new retry. Checked the readiness and assessment look-fors and both samples for each teacher-judged item.
- Compared all ten exit shapes with their goals and practice. Day 48's goal says “say what a person must still check.” The frame places the benefit-risk chart on “unit 4 days 46 to 48.” Day 52 requires “two features, a limit and a place not to use it from a new test-results table and model card.” Day 53 requires students to “repeat each missed item in a new form,” including the first-wrong-line skill from day 52.
- Checked time for 30 students. Day 41 readiness takes 1 + 8 + 1 = 10 minutes. Three stations serve 15 pairs in five six-minute rounds, with each partner driving for three minutes. Day 52 uses 8 + 9 + 7 + 11 = 35 minutes for responses and 3 + 5 + 2 = 10 for directions, marking and collection. Teacher marking is 30 × 2 = 60 minutes after class. Day 53 uses 5 + 7 + 20 + 3 + 10 = 45 minutes, including Unit 5 readiness.
- Checked fields 1 to 10, source attribution, the invented fruit and applicant cases, device and battery handling, screen and paper paths, and the teacher-only day 48 rule. The saved-output route records MS-ALG-PS-05 as part met. The unit names the 2019 model-card paper as teacher background and identifies the source check and printable materials still due. No grade-specific DEFAULTS.md is present.
- Ran the course unit-plan checker before and after editing. Its final Unit 4 line was `PASS docs/courses/computer-science-grade-8/s04.md`. It printed no Unit 4 section-file findings.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Day 52 item 1 now supplies the test table and requires both sources of evidence (lines 61 and 66 to 71).
2. The miss for error A now uses the verified overall score (line 61).
3. Day 53 now retests independent fault location on a fresh counter. The sample distinguishes the observed 3 from the expected labeled 1 (line 133).
4. The chart now carries the rule retest into the generated-output judgment, and the exit records the human check (lines 18 and 91).

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:computer-science-grade-8:4": {"docs/courses/computer-science-grade-8/s04.md": "417e70ff0f99292b"}} -->
