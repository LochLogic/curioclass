STATUS: FAIL
Line: days math-grade-7 17-22

I read all six day files in order, including their teacher, student, home, shorter-day and Tomorrow sections, and traced their referenced questions, wrong answers, sources, materials and handbacks. The classroom assessment and response sequence has workable overall timing. The home paths on days 18 through 20 omit independent retries explicitly allocated on all paths. The earlier release to independent work and the day 18 numerical reservation are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d018.md:74-85` | FIRM | handoff | `handbacks.csv:80` assigns the first five independent minutes **on all paths** to `s02-P18-9` for remaining A or C misses from exit 17. The home path gives all fifteen independent minutes to the points problems. It neither returns exit 17 nor provides the assigned retry. | Return the marked slip during the five-minute Review. For a remaining A or C miss, use the first five Alone minutes for the assigned part of `s02-P18-9`, checking in minute five. Give five minutes each to `s02-P18-4` and `s02-P18-5`. Include the retry on the student page so the home view can reference it. Total remains 40 minutes. |
| `d019.md:68-79` | FIRM | handoff | `handbacks.csv:81` assigns the first five independent minutes on all paths to `s02-P19-7` for a remaining reversal error on exit 18. The home path contains only loom orders and their batch checks. The student with that error has no assigned repair slot. | Return the belt slip during Review. Give a remaining B miss five independent minutes for `s02-P19-7`, including the check. Use five minutes for both loom times and five for their batch checks. Add the retry to the student page. Keep the separate five-minute scale task and five-minute exit. |
| `d020.md:72-83` | FIRM | handoff | `handbacks.csv:82` explicitly requires the A or B cutter retry and the minute-five check on all paths. At home, `s02-P20-5` supplies the shared pair, but it never asks for the gap comparison or the two rate directions assigned by `s02-P20-9`. A child can complete the home work without addressing the recorded error. | Return the cutter slip during Review. Within Alone, use two minutes for the assigned `s02-P20-9` test, two for the two new rows and one for checking. Use the remaining ten for the continuations and explanations. Add the retry to the student page. Total remains 40 minutes. |
| `d017.md:74-85` | SOFT | handoff | The home route gives no direction for acting on the returned day 16 conversion or cart slip. The classroom route does carry the assigned B and H work. `handbacks.csv:79` specifies short days but does not explicitly say all paths. | Use the first Review minute for the prior slip. If the error remains, reserve five of the fifteen Alone minutes for the assigned day 16 retry, leaving ten for the wheel and substitution work. |
| `d020.md:48-50` | SOFT | engine | The all-student scan checks 11. That establishes the common quotient, but a student can display 11 while also claiming the fourth observation is guaranteed. The page gives no equally visible signal for that central inference before deciding whether many missed it. | Have every student add a large yes or no beside the circled quotient for the guarantee question. Scan the two adjacent marks during the existing 90 seconds and use the response to decide whether to model the conflicting fourth row. |
| `d021.md:56` | SOFT | other | The one-child home direction says to allow the class fourteen minutes to compare M2a and M2b. This is unclear about who works independently in that setting. | Replace that sentence with “Give your child 14 minutes to answer both table questions independently.” |
| `d022.md:54-62` | SOFT | other | The response route names lettered tasks clearly. A student with only a calculation or target error receives a cue on Private feedback, but the receiving page leaves the choice between Table and Direction implicit for those cues. A repair slot and matching-task instruction do exist on day 21. | Add one sentence assigning a calculation slip to the matching representation and a target-time slip to the reverse Direction task. Preserve the original points and the existing retry minutes. |

Counts: 3 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 17 | 0 | 1 |
| 18 | 1 | 0 |
| 19 | 1 | 0 |
| 20 | 1 | 1 |
| 21 | 0 | 1 |
| 22 | 0 | 1 |

Data fixes for the lead: none beyond the section report. The three missing home retries already have item and handback rows. Preserve those rows and restore their use.

For the layer above: none additional. The section report identifies the earlier assessment-number overlap and the section-level engine and reservation findings.

Checked / not checked:

- Read all columns of `days.csv:18-23` and the relevant rows of `items.csv`, `wrongs.csv`, `parts.csv`, `errors.csv`, `materials.csv`, `handbacks.csv`, `hard-to-see.csv`, `ledger.csv`, `source-map.csv` and `sources.csv`. Checked the preceding day 16 promises and the receiving section 2.3 plan.
- Both verbose day-shape reports returned zero off-engine findings. The interleaving summary is informational. The final scale tasks on days 17 through 20 are present and checked.
- `lesson.py check` stopped at the sandbox's unavailable temporary directory. Direct nonprinting `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` checks returned no scoped failures. `frame.py check math-grade-7` returned zero failures.
- The day 18 and 19 plan-number notes concern 21, which occurs as the kit number. Day 23 has no written day page yet. Its section plan at `u02-3.md:87-90` receives the correction and reverse-factor need, but actual receipt of `s02-X22` and `s02-P22-7` remains unverified.
- Checked cumulative reading with `lesson.words()`, including the assigned student questions, separately supplied retries, slips and feedback. The ordinary teaching-day workloads fit the 400-word allowance. Day 22 requires attention to assigned alternatives and the stated read-aloud direction. Printed layout and physical answer space were not verified.
- Checked paper-only activities, privacy, calculator conditions, the assessment's covered materials and the absence of required personal disclosure. The cutter, loom, dispenser and counters are mathematical contexts. Students do not operate equipment or handle small counters.
- Checked the four linked preparation narratives in the section report. The original days 21 and 22 require no outside source. No additional factual finding rests on memory.

**Engines and timing**

| Day | Engine and evidence | Arithmetic for the classroom paths |
|---|---|---|
| 17 | Explicit. Retrieval at line 36, board check and response at 52, individual work and prior-exit group at 56-60, exit at 68, handoff at 99. The premature release is counted in the section report. | `5 + 10 + 5 + 20 + 5 + 5 = 50`. Together uses `60 + 30×5 + 60 + 30 = 300` seconds. Independent work uses `5 + 5 + 3 + 5 + 2 = 20`. The 40-minute path retains 15 independent minutes. |
| 18 | Explicit. Retrieval at 36, reciprocal model at 44-46, board scan and correction at 52, independent group at 56-60, exit at 68 and handoff at 99. | `5 + 7 + 8 + 20 + 5 + 5 = 50`. Together uses `180 + 60 + 150 + 60 + 30 = 480` seconds. Independent work uses `5 + 5 + 5 + 3 + 2 = 20`. The shortened first five minutes divide into `2 + 2 + 1`. |
| 19 | Explicit with teaching folded into Together. Retrieval at 36, model and board response at 44-46, individual orders and B group at 50-54, exit at 62 and handoff at 93. | `5 + 15 + 20 + 5 + 5 = 50`. The repair path uses `5 + 6 + 2.5 + 1 + 0.5 = 15` guided minutes. Independent work uses `5 + 5 + 5 + 3 + 2 = 20`. The short version retains `5 + 5 + 3 + 2 = 15`. |
| 20 | Explicit. Retrieval at 36, counterexample teaching at 44, visible quotient and teacher response at 48-50, independent group at 54-58, exit at 66 and handoff at 97. | `5 + 10 + 5 + 20 + 5 + 5 = 50`. Together uses `75 + 90 + 60 + 30 + 45 = 300` seconds. Independent work uses `5 + 5 + 8 + 2 = 20`. The short path keeps `5 + 8 + 2 = 15`. |
| 21 | Check. The exception in ENGINES.md:107 applies. Retrieval is unmarked, the assessment is independent and the final reflection follows collection. No separate exit is required. | `5 + 40 + 5 = 50`. Assessment uses `18 + 14 + 8 = 40`, including collection. Marking uses `30 × (90 + 40 + 30 + 20) = 5,400` seconds, or 90 minutes. The two 45-minute marking sessions account for the whole amount. |
| 22 | Respond. Retrieval and feedback at 35-37, provisional sorting at 41, visible guided attempt and correction at 50, independent parallel retry at 54-62, change record at 66, exit at 70 and handoff at 99. | `5 + 5 + 10 + 20 + 5 + 5 = 50`. The opening uses `180 + 30 + 90 = 300` seconds. The second guided five uses `30 + 90 + 90 + 45 + 30 + 15 = 300` seconds. Verification costs `30 × 8 = 240` seconds within ten minutes. Short paths total `5 + 4 + 10 + 16 + 5 + 5 = 45` and `5 + 4 + 10 + 11 + 5 + 5 = 40`. The short scan costs `30 × 5 = 150` seconds within the shortest three-minute verification window. |

- Days 17 through 20 use `60 + 60 + 90 + 60 + 30 = 300` seconds for the ordinary opening. Fifteen simultaneous pairs use two minutes for turns, two for revision and one for filing. Exit collection occupies the last 30 seconds. Routine marking costs `30 × 20 = 600` seconds.
- Their 45-minute classroom routes total `3 + 32 + 5 + 5 = 45`, with 16 independent minutes. Their 40-minute routes total `5 + 15 + 15 + 5 = 40`. The named independent floors survive. The one-child teaching paths total `5 + 10 + 15 + 5 + 5 = 40`.
- The no-copy exit-card preparation is explicitly additional, six batches at six minutes each, or 36 extra minutes per set. It is outside classroom time.

**Scored-question teaching and answer exposure**

| Question | Where the required work was taught | Where the answer was sought and result |
|---|---|---|
| `s02-X17` | `d017.md:44-52,58-60` connects a double number line and table to `y = kx`, then verifies substitutions. `d016.md:43-53` supports rate labels. | Checked the returned cart slip, bead model, wheel and band rules, supplied verification record, Extra practice and scale task. None supplies the complete volume equation and its three checks. |
| `s02-X18` | `d018.md:44-52,58` develops both directions, unit pairs and the reciprocal product. | Checked the volume, stitch, point and spot examples and the previous ticket. None gives the belt's two equations and reciprocal explanation. |
| `s02-X19` | `d017.md:44-58` establishes rule construction. `d019.md:44-58` teaches selecting a direction, splitting batches and checking another way. | Checked the belt repair, loom examples and both order splits. The earlier `s02-P15-8` contains 132 at 11 minutes in a cart record, but it does not supply the cutter's complete rule, both predictions and independent verification. No same-question answer is available on the day. |
| `s02-X20` | `d020.md:44-56` teaches the failed-row test, conditional prediction and conflicting continuation. | Checked the worked table, three matching rows, alternative fourth row, cutter retry and independently constructed continuations. None gives the two exit-table decisions. |
| `s02-M1a` | `d017.md:44-58` and `d018.md:44` teach a forward equation and coefficient units. | Checked the day 21 retrieval, returned exit 20, `directions.md:14-16` and `d021.md:89-95`. Only the delivery data appear. The earlier numerical reservation issue is reported above. |
| `s02-M1b` | `d018.md:44-58` teaches reversal, the reciprocal of a fractional factor and labeled rates. | Checked the dispenser data, preceding assessment prompt and response spaces. No reverse equation or labeled reverse rate is printed. |
| `s02-M1c` | `d019.md:44-54` teaches finding time from an output using a reverse equation. | Checked both preceding M1 prompts and the delivery record. The student must apply their own rule to the new target. The target time is absent. |
| `s02-M2a` | `d015.md:43-55` and `d020.md:44-56` teach testing every row and limiting the conclusion. | Checked the paired tables in `directions.md:20-24` and `d021.md:109-119`, plus the returned exit. The matching quotient and supported decision are absent. |
| `s02-M2b` | `d015.md:45,55` and `d020.md:44-50` teach rejection by a contradictory product or quotient. | Checked both printed tables and the first question. The changed output is evidence to inspect. Its failed quotient and the decision are absent. |
| `s02-M3a` | `d014.md:43-51` teaches division to recover an amount per group. `d016.md:43-53` teaches directional unit labels. | Checked the cord statement and preceding assessment data. Neither prints the unit price. |
| `s02-M3b` | `d014.md:49-51` and `d015.md:43-51` teach reading groups and identifying a per-group multiplier. | Checked both copies of the bag picture and the prompt. Each bag contains five visible counters. Reading those groups is the skill being assessed. No printed numerical answer accompanies the picture. |
| `s02-X22` | `d018.md:44-52` teaches correcting a reversed flow rule. `d022.md:45-59` restores directional labels and one-unit checks. | Checked both returned scraps, Two directions, Private feedback, exit 20, guided examples, Rule retry and extra cases. No day 22 model prints the full corrected answer. The earlier `(7,63)` practice collision is counted in the section report. |

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:17": {"courses/math-grade-7/u02-2/d017.md": "be8f98a17e1794e7"}, "day:math-grade-7:18": {"courses/math-grade-7/u02-2/d018.md": "1a4062cc234e0fa8"}, "day:math-grade-7:19": {"courses/math-grade-7/u02-2/d019.md": "23c295f256d75701"}, "day:math-grade-7:20": {"courses/math-grade-7/u02-2/d020.md": "50f52c71f36a4d52"}, "day:math-grade-7:21": {"courses/math-grade-7/u02-2/d021.md": "bf0d5632e8c411a4"}, "day:math-grade-7:22": {"courses/math-grade-7/u02-2/d022.md": "8e1269a47d6c5bb5"}} -->
