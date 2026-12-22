STATUS: FAIL  
Line: days science-grade-7 13-17

I read all five days in order, including their teacher, student and home instructions, the referenced items, wrong answers, materials and hand-backs. Day 13 works as a formative Check day. Days 14 to 17 have substantive retrieval, teacher checks, individual work and exit routines. The day 17 switch to explicit teaching fits the investigation's explanation phase. Two FIRMs remain, one affecting the evidence available on the day 14 ticket and one affecting the day 15 group-work schedule.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d014.md:55-57; items.csv:49 | FIRM | key | The printed `s01-X14` says only that a pure solid S was recovered. It omits the section plan's statement that S was recovered **from the cup**. The model already includes a second location, the collector. Property evidence distinguishes S from the inputs but cannot establish where it was recovered. The key requires placing S inside the cup. | In `s01-X14`, replace “Recovered pure solid S differed from both inputs” with “A pure solid S recovered from the cup differed from both inputs.” Keep the arrow, open question and existing scoring criteria. |
| d015.md:38-40 | FIRM | timing | The 15-minute group part assigns 4 minutes to separating intact loops, 4 to regrouping, 5 to comparing and 2 to collection. That is 4 + 4 + 5 + 2 = 15 minutes. Before these activities students must receive the six pieces, construct two initial loops and sketch the starting arrangement. Posting also has no allocated time. Even one minute for the starting work makes 16 minutes before posting. | Within the same 15 minutes allow 2 minutes to distribute pieces, construct and sketch the starting loops, 3 for intact separation, 3 for regrouping, 4 for comparing both records, 1 for posting and 2 for collection. Total 15. |
| d014.md:7-11,19,41 | SOFT | handoff | The teacher needs the day 10 trial records and the candidate grid but neither appears in `leans_on`. The four-candidate record is the day 11 grid, as `s01-P11-2` shows. Day 12's new record concerns repeated tests against Amber. | Name the retained day 10 trials, day 11 candidate grid and day 12 commented claims separately. Add the corresponding `u01-2/trials.md`, `u01-2/gas-grid.md` and `u01-2/claim.md` paths to `leans_on`, with the replacement observation sheet when needed. |
| d014.md:47-49 | SOFT | one-adult | “Give immediate feedback on each annotation” leaves the teacher little time for the named group. Ten minutes gives 600 ÷ 30 = 20 seconds per annotation before any group work. A three-minute group leaves 420 ÷ 30 = 14 seconds per student, including circulation. A quick check can fit, but individual explanatory feedback to everyone is uncertain. | Specify a three-minute checkpoint group, then a quick evidence/limit scan while circulating. Give a short shared correction for a repeated omission and reserve individual explanation for flagged responses. |
| d015.md:58-69 | SOFT | ladder | The home lesson asks for six pieces and two builds without specifying the four round and two square pieces, the initial two identical loops, or the sketch that day 16 retrieves. The next home lesson presumes the sketch exists. | In Swap specify four round and two square pieces. In Build have the child sketch two starting loops of two rounds and a square each, sketch both alternatives, and save the drawings for tomorrow. |
| d016.md:38-42 | SOFT | timing | Two minutes locating conditions and five per row consume 2 + 3 × 5 = 17 minutes. Reading the records aloud, reviewing division and posting the results must occur within those intervals. The text leaves that overlap unclear. | Make the first two minutes the read-aloud and condition check together. Include the density review in the water row's five minutes and post each decision during its row. |
| d016.md:30-36; sort.md:24 | SOFT | content | The printed condensation box paraphrases `s01-P16-1` instead of repeating the row's exact question. The meaning is essentially preserved. | Replace “Draw water particles before and after condensation” with “Draw what happens when water vapor condenses.” |
| d017.md:43-49; claim.md:10 | SOFT | content | The individual task asks which particle account fits each treatment. The separate identity judgment in the day's goal is largely left implicit until partner discussion. A student can name the accounts without stating whether the electrical gases are unchanged water. | In the On your own directions require the first sentence to state whether the electrical outputs are supported as unchanged water. Then ask which particle account fits and why. Keep the two observations and limit. |
| d017.md:35-41 | SOFT | timing | Four rows at three minutes each use 12 minutes exactly. Reading the record and recovering from mismatched boards must share those minutes. At two seconds per board, one scan takes 30 × 2 = 60 seconds, leaving 120 seconds per row for reading, writing, recording and any recheck. | State that the first row includes the reveal and reading. Use short board entries and reserve the final minute of each row for scanning, correcting and recording. |

Counts: 2 FIRM, 7 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 13 | 0 | 0 |
| 14 | 1 | 2 |
| 15 | 1 | 1 |
| 16 | 0 | 2 |
| 17 | 0 | 2 |
| **Total** | **2** | **7** |

Data fixes for the lead:

- `items.csv:49`, `s01-X14`, `stem` — insert the recovery location specified in the first finding. The full replacement sentence is “A pure solid S recovered from the cup differed from both inputs in density, melting point and solubility under matching conditions.”
- `sources.csv:28`, `N20` — change `title` to `Claim and evidence for day 17` and `days` to `17`.
- Apply the day 14 source and material reuse changes specified in the section report. No changes to `days.csv`, `wrongs.csv` or `handbacks.csv` are needed.

For the layer above:

- `u01-3.md:24` needs the purity, saturation and matched-condition clauses already present in `s01-X16`. Keep the stronger actual exit.
- `s01.md:129` needs the condensate-and-gas description of the day 17 exit given in the section report. The day file should retain the unit's actual T/G case.

Checked / not checked:

- Ran `dayshape.py shape --course science-grade-7`, both verbose reports and the filtered lesson check. Neither day-shape report named days 13 through 17.
- `lesson.py check` stopped because the sandbox had no usable temporary directory. The fallback `frame.py check science-grade-7` passed with zero failures. The lesson script's direct `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` checks returned no failures on the scoped files. Printed side counts and ticket fit remain unverified.
- Checked the actual item and home-view text in memory without writing output files. Verified the day 14 arrow and temperature symbols are present in the source.
- Day 13's Check exception applies under ENGINES.md:107. Its 5 + 30 + 10 + 5 = 50 minutes preserve the 35-minute case allocation, ten-minute justification and five-minute collection. The separate marking estimate is 30 × 90 seconds = 45 minutes.
- Day 14 totals 5 + 10 + 5 + 10 + 10 + 5 + 5 = 50 minutes. The checkpoint response occupies the first 15 once. Every student marks the returned work and the teacher checks the packets. The small group is selected from checkpoint errors.
- Day 15 totals 5 + 8 + 15 + 12 + 5 + 5 = 50 minutes. The teacher scans the cooling predictions before groups. The missing time is inside Groups, as shown above.
- Day 16 totals 5 + 5 + 17 + 13 + 5 + 5 = 50 minutes. The teacher checks all condensation drawings and identifies the previous exit group. The sort preserves the missing temperature and separates the reported water density from the invented equal-volume readings.
- Day 17 totals 5 + 6 + 12 + 15 + 7 + 5 = 50 minutes. Teach and Together occupy 18 minutes, independent work 15 and Partners seven. All meet the printed explicit-engine limits. The preceding sort is used and every board is checked.
- Independent work across days 14 to 17 totals 10 + 12 + 13 + 15 = 50 of 200 minutes, or 25%. The investigation's first three days alone give 35 of 150 minutes, or 23.3%. Both meet the 20% run floor.
- The rotating six require at most 6 × 45 = 270 seconds of a 300-second share. The remaining 30 seconds are tight but workable with displayed work and names recorded during responses. The other students have named written tasks.
- Checked exit independence, the error-letter routes and the 3 + 2 minute repairs. The day 17 hand-back is supported by `handbacks.csv:50-51` and `s01-P18-3`. Day 18's full lesson was outside this read.
- Home totals are 40, 35, 36, 37 and 38 minutes respectively. No student disclosure, live chemical procedure or unsupported equipment demand was found.
- Verified the reported water observations against the [teacher edition, printed pages 297 and 309](https://d16dnhlej6sizh.cloudfront.net/assets/portal/1670347273-7.1%20Teacher%20Edition.pdf#page=305). Timing judgments are feasibility estimates for one adult and 30 students, not classroom observations. No external factual finding rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:science-grade-7:13": {"courses/science-grade-7/u01-3/d013.md": "687145a70085fa70"}, "day:science-grade-7:14": {"courses/science-grade-7/u01-3/d014.md": "daffd2cea7ded9e9"}, "day:science-grade-7:15": {"courses/science-grade-7/u01-3/d015.md": "0a1847afc7a08a8f"}, "day:science-grade-7:16": {"courses/science-grade-7/u01-3/d016.md": "56ba8ddb297184d4"}, "day:science-grade-7:17": {"courses/science-grade-7/u01-3/d017.md": "fcff28e00d9e1915"}} -->
