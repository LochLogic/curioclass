STATUS: PASS
Line: unit health-grades-k-to-2 3

I read Unit 3 with its rendered facts against the frame, scope and sequence, day rows, progression, standards and health guidance. The revised plan fits five existing sessions. It teaches the communication steps, withdraws the cards before independent evidence and collects a response for every claimed indicator. Three assessment faults were fixed. No FIRM findings remain in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/health-grades-k-to-2/s03.md:44 | FIRM | Assessment day | The combined observation row did not register NHES.S4.2.1 for day 18 in the assessment table. | Give days 17 and 18 their own rows with the day number, prompt, complete example and shortfall. |
| docs/courses/health-grades-k-to-2/s03.md:50 | FIRM | Facts in use | The first care scene used laughter alone for a question about the effect of unkind words. | Give the classmate a short unkind comment and ask how those words might affect Teo. |
| docs/courses/health-grades-k-to-2/s03.md:40 | FIRM | Assessment timing | The read-aloud schedule stopped at item 7 after the facts and valuing prompts were split, leaving item 8 without scheduled minutes. | List items 2 to 8 and allocate six of the twelve parallel minutes to the four short prompts about Teo. |

Counts: 3 FIRM, 0 SOFT. All three FIRM findings were fixed.

For the layer above:

- `data/standards/nhes-2024.txt:76`. The course wording omits communicating a thought, which the publisher includes in 4.2.1. Add “thoughts” to the course paraphrase and name the thought and want alongside the feeling and need in the Unit 3 evidence line of `frame.md:245`. The unit currently elicits all four in the same conversation. [Published standards](https://shapeamerica.org/standards/health/new-he-standards/)
- `data/plans/health-grades-k-to-2/days.csv:16` and `:17`. The day 15 calm-body row in `data/progressions/health.csv:14` lists MEH outcomes 2, 4 and 5. Day 16's listening row at `:15` lists MEH outcome 7. The day notes instead place outcome 7 on day 15 and outcome 4 on day 16. Add MEH outcomes 2 and 4 to the day 15 note and outcome 7 to the day 16 note. The contacts with difference and with worry can also be reinforced across days. The plan keeps the day ledger and the progression skills in view. [HECAT Mental and Emotional Health, outcome list](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_meh.pdf)
- `frame.md:245`. The ordering rationale says Unit 4 uses both the I-statement and listening steps. Its `days.csv:21` retrieval names only the I-statement, with listening explicitly returning in Unit 7 at `days.csv:35`. Change the Unit 4 rationale to name the I-statement for asking a helper and record the later return of listening in Unit 7.
- The generated read view's day 17 sample count uses both teaching codes. Have it use the note's explicit observation scope, NHES.S4.2.1 only. Day 17's NHES.S4.2.5 teaching code stays on its day row.

For the layers below: Keep the parallel response sheets brief and show the lunch setting without the detail students need to hear. Prepare uncued communication symbols, the side-table lines and the roster for the classroom routine before the assessment. The section and lesson materials still need their own key, sensitivity and health expert checks.

Checked:

- Days 14 to 18, section 3.1, retrieval, SEL cards, later handoffs, whole assessment coverage and the generated Day list. The plan uses fictional cases, offers accessible responses, includes safety by day and gives the day 14 family task in English and Spanish.
- Day 17 has 2 + 6 + 4 + 10 + 6 + 2 minutes and observes ten children on the I-statement alone. Day 18 has 1 + 12 + 12 + 4 + 1 minutes. At one minute each, 12 of 30 individual listening observations fit during the session and about 18 minutes remain across that week's classroom routines. The teacher hears the I-statements still due within those same observations. Classroom response and later marking have distinct time.
- December 10, 2026 source check covered the published NHES communication indicators, both HECAT modules' outcome lists and relevant PreK to 2 skill and knowledge tables, the Illinois early learning guidance on calm practice, the federal guidance on trusted adult help and the autistic self-advocates' account of eye contact. No unit fact is marked “browser check” or “from memory.”
- `unitplan.py check` printed PASS for s03.md. The separate s04.md starter still triggers course-wide failures. `check_safety.py` reported all tools clean. The saved Day list matches the generated one, and UTF-8 with LF was verified. The course gate is assigned to the runner.

Not checked: section plans, days, items. Local reporting procedures and classroom conditions were not observed.

The read found 3 FIRM. Fixed in the unit plan and re-checked:

1. Split the day 17 and 18 I-statement prompts into two independently keyed rows for NHES.S4.2.1.
2. Made the Teo scene and its facts-in-use question explicitly about the effect of unkind words.
3. Scheduled the valuing prompt in the twelve minutes of parallel picture responses on day 18.

unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-k-to-2:3": {"docs/courses/health-grades-k-to-2/s03.md": "02efe2e8427fbdca"}} -->
