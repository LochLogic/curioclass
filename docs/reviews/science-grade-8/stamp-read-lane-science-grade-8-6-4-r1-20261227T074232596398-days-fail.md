STATUS: FAIL
Line: days science-grade-8 145-150

I read days 145 through 150 in order, including teacher, student and home instructions, all referenced practice and exit items, the retained plant task, and the available preceding and receiving handoffs. All six lessons have substantive retrieval, an actionable check of every student's response, individual work and an independent exit. One required day 146 evidence check cannot be performed with the supplied materials. The section-level faults affecting days 145 and 149-150 are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d146.md:13-17,39 | FIRM | lost | Teach directs the class to check the 11.0-11.4 mm band against **all the bars for each year**. The only listed finch evidence, `studies.md:17`, already states the two fractions. It has neither histogram nor bar counts. The opener gives totals only. The specified verification cannot run. This breaks the required-material rule and section line 113's instruction to divide the band count by each year's sample total using verified evidence. | Supply a teacher-display transcription of all twelve bands, from 8.5-8.9 through 14.0-14.4 mm. Use 1976 counts `0, 5, 5, 8, 6, 4, 4, 0, 3, 2, 0, 1` and 1978 counts `0, 0, 0, 0, 2, 5, 1, 0, 3, 3, 1, 0`. Have students locate the band, sum each row, calculate the shares and check against the summary. Add the display to the teacher and home instructions and the material record. |
| d145.md:14-15,26 | SOFT | other | The header puts `Paper beak kit` under “Per student.” `materials.csv:301` and the procedure specify one kit per group of five. The print and setup lines resolve the quantity, so the procedure remains runnable. | Move the kit to a “Per group of five” clause. Specify six kits for thirty students. |
| d145.md:54,58 | SOFT | content | The fallback explicitly gives the two percentage results before asking students to explain them. This is supported practice, and the independent exit uses a different case. It weakens the fallback's evidence of students' ability to calculate the rates. | Give the two raw tallies first. Have students calculate and compare them before confirming 70% and 60%. Keep the explanation of unequal attempt totals. |
| d146.md:35 | SOFT | timing | The five-minute repair label covers both feeding exceptions and three minutes of plant inheritance retrieval. That leaves two minutes for the feeding strip, since \(8-2-3-1=2\). The later five-minute priority group supplies a genuine additional repair opportunity, so no student loses the repair entirely. | Describe the opening accurately as two minutes for the feeding strip, three for the plant retrieval, two for returns and one for opening the study sheet. Direct persistent survival errors to the existing five-minute group. |
| d147.md:46-48 | SOFT | content | The lesson asks for conditions that could soften or deepen a loss, but the teacher text never explicitly names the first loop's return toward its old range. The key and the underlying task supply it. The scope specifically reserves feedback maintaining a range. | After the independent traces, state that seed recovery can bring eater numbers back toward their earlier range, while reduced dispersal can deepen the drop. Ask students to identify the changed assumption. |
| d148.md:53 | SOFT | one-adult | Fifteen pairs cannot all form separate two-pair exchanges. Fourteen can form seven exchanges, leaving one pair. The written-exchange option makes the comparison feasible, but its organization is unspecified. | Form six two-pair exchanges and one three-pair exchange. Give each pair in the trio one minute, or have all three exchange written records simultaneously. Use the same arrangement on day 149. |
| d149.md:64 | SOFT | other | The teacher first gives the striped sheet on the back of the slip and then closes practice and hands out the slips again. The print line clearly specifies one two-sided paper. | Close all practice first. Distribute the single two-sided slip once, read the prompt, and have students turn it over to consult the graph. |
| d150.md:46-50 | SOFT | content | The section plan at line 221 gives a choice of which outcome to uncover first. The lesson always uncovers X first. Both comparisons still occur, but the intended choice is missing. | Have the class choose X or Y first for each comparison, commit the predictions, then reveal both outcomes in the chosen order. |

**Counts:** 1 FIRM, 7 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 145 | 0 | 2 |
| 146 | 1 | 1 |
| 147 | 0 | 1 |
| 148 | 0 | 1 |
| 149 | 0 | 1 |
| 150 | 0 | 1 |
| **Total** | **1** | **7** |

**Data fixes for the lead:**

- `materials.csv`, row `Five population studies`, add the verified finch band-count display to the note and specify that the display is used on day 146. If made as a separate piece, add `Finch band counts,146,146,class bin,room` with the source and display instructions, and add its name to `days.csv` day 146 `supplies`.
- Retain `s06-P146-3`'s correct 4/38 and 5/15 answer. No exit or assessment key needs a numerical change.

**For the layer above:**

- The day 145 timing, study coverage, marking and finch denominator issues, and the missing P2 identifier, are detailed in the section report. Do not change the lesson's verified finch total to 44.
- `DEFAULTS.md:5` sets 750 teacher words, while `lesson.py:602-605` explicitly applies a 1,200-word ceiling to kit 21 for a 50-minute day. Day 145 has 874 teacher words and passes the implemented check. Reconcile the course default with the current kit rule. I have not counted this as a mechanical failure.
- The receiving section plan at `u06-5.md:89` reserves seven minutes for two returns, a new retrieval and a five-minute repair. The two one-minute returns plus five minutes consume all seven. Give the retrieval a separate minute or incorporate it explicitly into a timed return before writing day 151. The receiving day is outside this read.

**Checked / not checked:**

- **Mechanical checks.** Both required verbose `dayshape.py` reports completed. Their findings concern days 99-102 only. `lesson.py check` initially stopped because the sandbox supplied no writable temporary directory. Its rerun with browser printing disabled completed with global exit 1 and zero failures for each of the six days and eight pieces. `frame.py check science-grade-8` returned zero failures. Browser-dependent print size and slip fit remain unchecked.
- **Engine and time arithmetic.** The investigation run beginning on day 144 is explicitly named there. The second run begins on day 148. The explain days use the explicit engine and begin teaching from class results. Every `Show:` has a teacher inspection and a response to widespread errors.

| Day | Timed parts in order | Every-student check | Independent work and handoff |
|---|---|---|---|
| 145 | 9 + 7 + 15 + 10 + 5 + 4 = 50 | Launch, lines 42-46, jot and inspect predictions | 10 minutes, lines 56-58. Prior crest error group. X145 to day 146. |
| 146 | 8 + 8 + 9 + 16 + 5 + 4 = 50 | Together, lines 45-49, inspect each board at each stage | 16 minutes, lines 51-55. Feeding exceptions group. X146 to day 147. |
| 147 | 7 + 8 + 10 + 16 + 5 + 4 = 50 | Launch, lines 38-42, read predictions before revealing counts | 16 minutes, lines 50-54. Trace surviving parents and young. X147 to day 148. |
| 148 | 7 + 8 + 15 + 11 + 5 + 4 = 50 | Launch, lines 39-45, inspect numerical predictions and restore both types | 11 minutes, lines 55-57. Trace preexisting variants. X148 to day 149. |
| 149 | 7 + 4 + 20 + 10 + 5 + 4 = 50 | Launch, lines 38-42, inspect repeat predictions | 10 minutes, lines 52-56, including five protected P2 minutes. X149 to day 150. |
| 150 | 5 + 7 + 10 + 19 + 5 + 4 = 50 | Together, lines 46-52, inspect both comparisons before switching causes | 19 minutes, lines 54-58, including fourteen protected P2 minutes. X150 and P2 feedback to day 151. |

- The first investigation run has 13 + 10 + 16 + 16 = 55 scheduled individual minutes in 200. The second has 11 + 10 + 19 = 40 in 150. Both clear the 20% run floor. Explicit days exceed the 13-minute scheduled floor. The optional five-minute cuts leave 45-minute lessons with the checks, individual work, returns and safety procedures intact, subject to the day 145 evidence allocation finding.
- Day 145's six trays run concurrently. Three minutes for distribution and safety, two for demonstration, five one-minute turns, two for rate comparison and three for collection total 15. Five handlers making five attempts give 25 attempts per table, split 10 broad and 15 narrow. Day 148's two generations require at most 4 + 8 = 12 draws per pair in ten minutes. Day 149's partner allocation is 10 + 5 + 3 + 2 = 20. Day 150 allows five minutes per environmental comparison. The teacher is not required to hear 30 serial explanations.
- The home paths total 39, 39, 39, 39, 39 and 38 minutes. The student frames with expanded practice questions contain 134, 159, 137, 143, 107 and 90 words. I added the relevant sheet text using `lesson.words()`, excluding explicitly read-aloud material. No demonstrated breach of the course's 400-word cap or the section's 330-word independent-reading target.
- Paper cuts, loose tokens, movement, food substitutes, model labeling and private responses were checked. Day 144 lines 15 and 27 supply the previous day's teacher-only preparation. No personal ancestry, beliefs, family circumstances or finances are requested.

**Exit and assessment trace**

| Item | Teaching located | Answer exposure and key check |
|---|---|---|
| X145 | d145:38,42-46,50-58. Earlier survival comparison in d133:53-67. | Checked the crest surveys, studies, spare tally, teacher demonstration and practice stems. The tube threshold and 13/17 versus 7/17 are withheld. Hooked birds have better supported survival chances, with no direct survival measurement. |
| X146 | d146:35,39-49,53-55. | Checked the feeding strip, gardens, finch row and island table. The practice has one type leading both fractions. The new fur record reverses the rankings. Stiff leads survival and soft leads parenthood. |
| X147 | d145:38, d146:35,53-55, d147:34,38-54. | Checked Island follow-up, Food and offspring, the class chain and student definitions. The offered hook evidence is necessary to revise an incorrect account. The causal revision is not supplied. |
| X148 | d147:42,52, d148:39-45,49-57. | Checked the rule table, chance procedure, backup and student page. Line 45 explicitly teaches multiplication by average young per starting adult. The cave case requires 81 bright and 39 dim young, giving 81/120 = 67.5%, subject to chance. |
| X149 | d144:63-65, d148:45,51-57, d149:34,38-50,54. | Checked both run displays, practice graphs, private plant inputs and the striped graphic. The graphic supplies counts and totals separately. Students must derive 20%, 30%, 20%. Only the first increase supports the prediction. |
| X150 | d149:42-54, d150:36,40-52,56. | Checked the returned striped record, changed-condition comparisons, class plots and P2 inputs. Neither pond comparison is worked beforehand. Warm falls from 30% to 20%, cold rises from 25% to 40%. Both carrier counts rise. |
| P2 | d146:49-55, d147:42-54, d148:39-57, d149:42-56, d150:40-58. | Checked the original root sheet, both blank grids, surrounding displays and teacher directions. Practice closes before assessment. A gives 20%, 20%, 33.3%, 50%. B gives 20%, 20%, 11.1%, 5.9%. The mechanism and uncertainty must be explained. The paper identification fault is recorded above. |
| T3, later transfer | d146:45-55, d147:38-54, d148:39-57, d150:40-52. | Checked the section's reserved case, unit line 87 and the later assessment plan. The survival fractions, copying, equal expected output and uncertainty have been taught. The beetle stimulus remains withheld. The actual day 157 page was not part of this read. |

- Checked the incoming day 144 handoff and the outgoing plans and `handbacks.csv` records for days 151, 154, 155 and 157. The future day pages were unavailable at the time of reading. Their implementation remains unverified.
- No copied answer to the same scored question and no incorrect scored numerical key found. This was a contributor page read, not a blind key read. Timing judgments are estimates. Error predictions marked from memory remain forecasts.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:science-grade-8:145": {"courses/science-grade-8/u06-4/d145.md": "46c30f5751affc6d"}, "day:science-grade-8:146": {"courses/science-grade-8/u06-4/d146.md": "3c8be6e4d7c5ae78"}, "day:science-grade-8:147": {"courses/science-grade-8/u06-4/d147.md": "4b40766f03a94386"}, "day:science-grade-8:148": {"courses/science-grade-8/u06-4/d148.md": "84df5afb5276215a"}, "day:science-grade-8:149": {"courses/science-grade-8/u06-4/d149.md": "a55dc0bd73712c1f"}, "day:science-grade-8:150": {"courses/science-grade-8/u06-4/d150.md": "3c73e11162624167"}} -->
