STATUS: PASS
Line: unit computer-science-grade-9 4

I read s04.md and its rendered facts against the course frame, scope and sequence, day rows, progression and subject guidance. The initial read found seven FIRM faults. The generator teaching sequence and numeric keys held up, but some exits could be marked without the required work, two references to unit 3 misdirected the teacher, and the day 43 schedule overran a shorter period. All seven are fixed. Locations below refer to the revised file.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:159 | FIRM | Time | Day 43 allocated 5 + 7 + 23 + 10 = 45 minutes on a path that also has 40-minute periods. Following it would take five minutes from unit 5 readiness. | Use 3 minutes for returns, 5 for repair and setup, two 9-minute turns, 4 for saving and collection, and 10 for readiness. |
| s04.md:132 | FIRM | Day 39 goal | Students could check six spinner values against numbers in the prompt without reading the field's dictionary, although day 39 places both data skills. | Put type and bounds in the dictionary entry. Have students check each generated value against it and record the test. |
| s04.md:120 | FIRM | Trace evidence | The day 38 exit described the two draws and asked students to repeat them. The frame calls for a short program to trace, but the exit supplied no program or bounds. | Show the seeded loop and ask for the two printed list states. The list already contains a base color, so copying the two draws does not answer the question. |
| s04.md:133 | FIRM | Make-day evidence | The full-path exit collected only a chart from the worked lunch-line story. Two maxima alone could not show that the student generated the input used in both runs. | Use a coat check on the same queue page. Attach the generator and its output to the comparison chart. Keep the shared run for the scope's fold-in path. |
| s04.md:132 | FIRM | Wrong error letter | Leaving the two-draw starter unchanged when six draws are requested is four draws short. The register assigns F to a loop that runs exactly once too few. | Use a five-draw loop for the missed sample and show the confusion between the sixth draw and index 5. |
| s04.md:35 | FIRM | Handoff | Field 2 directed the teacher back to a whole transit chart from unit 3. Its finished chart was the club sign-up audit. Field 5 calls for the class to fill the transit chart together. | Recall the two columns from the sign-up audit, build the transit chart from the dated cards on day 41, then withdraw it for the loyalty case. |
| s04.md:41 | FIRM | Calendar | The day 35 bridge said “Tomorrow.” The CSV places days 35 and 36 on school days 87 and 89. | Refer to the next class meeting. |
| s04.md:22 | SOFT | Disposition | The frame asks unit plans to name a disposition. The retry step modeled persistence without naming it. | Name persistence in the day 39 debugging instruction. Fixed on the line already changed for the dictionary task. |
| s04.md:97 | SOFT | Trace item | Item 2a gives the two draws in order. A student can copy them into brackets without distinguishing the first and second list states. Item 2b still requires an independent run and handoff. | Give 2a its own trace slip starting with one earlier parcel. Ask for the list after both appends. Keep the empty starter for 2b. |

Counts: 7 FIRM, 2 SOFT.

For the layer above: none
For the layers below: none

Checked:

- Compared every displayed cell of days 36 to 43 with days.csv. All eight rows match word for word. Checked section spans, kinds, school days, skills, codes, readiness on days 35 and 43, retrieval on days 36 to 41 and 48, 51 and 52, and the day 63 sample and unscored carry.
- Checked all three grade 9 progression rows, their three grade 8 inputs and four grade 10 or 11 handoffs. Checked the six named standard codes in the two specified standards files. The two owned standards reach the day 42 assessment. The society row remains practice. The grade 7 chance check is on day 25.
- Checked the assessment edits against the higher goals. Day 38 asks students to “Trace a short program that generates values in a stated range with the random library, and see how a seed makes a run repeatable.” The scope calls for the generator to be “traced with a seed.” Day 39 requires “Change a generator's count and range, then check the generated set against a dictionary's allowed values.” The scope specifies “changed and checked against a dictionary.” Day 40 requires “Generate arrival times for a supplied lunch-line queue simulation, run it, change one parameter and chart how the waiting time changes.” The scope specifies “one parameter changed and charted.”
- Checked the ten fields, worked examples, independent builds, test and repair steps, exit and check prompts, look-fors, meeting and missing samples, and item ownership. The three unplugged teaching days are 36, 37 and 41. No course DEFAULTS.md is present.
- Ran the printed programs and independently traced both parameter changes and the retry. The lunch-line maxima are 3 and 2 minutes. For the coat check they are 6 and 1. The scanner maximum is 4 and the pickup retry maximum is 1. The crate rejects Q, S and T. The spool rejects rows 2, 3 and 4.
- Checked 30 students on 15 devices. On day 42 each student has 18 minutes for the dictionary and 15 for the scanner. The two groups finish at work minute 33. Collection brings the sitting to 35. The full and short periods total 45 and 40. Day 43 preserves both individual keyboard turns and ten minutes for readiness on each path. Paper generator work earns the stated partial evidence.
- Checked device handling, offline work, accounts, personal information, the disclosure instruction and the two dated views per society case. The 2025 transit policy and the board's 2012 packet support the trip-history benefit and the contemporary privacy concern. The linked draft did not open directly. The later board packet records the same concern. [Transit policy](https://www.clippercard.com/privacy) and [Board packet](https://sfgov.legistar.com/View.ashx?M=F&ID=2223672&GUID=EFD6B0B3-E534-4330-9162-BC58A1B99874).
- The 2024 price review supports the savings claim. The shopper survey supports the concern about sharing and does not report an actual disclosure. [Price review](https://www.gov.uk/government/publications/review-of-loyalty-pricing-in-the-groceries-sector/executive-summary) and [shopper survey](https://natcen.ac.uk/publications/attitudes-towards-supermarket-loyalty-pricing).

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 7 now fits day 43 into either period length.
2. Fields 2 and 5 now use the dictionary to teach and check day 39.
3. Field 5 now supplies the day 38 trace program and verified output.
4. Field 5 now collects day 40's generated input with a chart for a fresh case.
5. Field 5 now assigns F to a genuine off-by-one result.
6. Field 2 now carries the chart structure from the sign-up audit into the new transit case.
7. Field 3 now places the survey at the next class meeting.

unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.
<!-- read-hashes {"unit:computer-science-grade-9:4":{"docs/courses/computer-science-grade-9/s04.md":"1c69aaffc7caf34f"}} -->
