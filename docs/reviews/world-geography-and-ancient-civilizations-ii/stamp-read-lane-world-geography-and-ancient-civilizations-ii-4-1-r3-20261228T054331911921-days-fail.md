STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 38-41

I read days 38 through 41 in order, including the classroom, home and shorter paths, their printed materials, all practice and exit questions, and the handoffs from day 37 through day 42. All four days run their assigned engines in substance. One shared hard contradiction remains in the instructions used to assemble the first three exit tickets. The instructional progression, individual work, exit questions and repairs otherwise pass this read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d038.md:15,75`, `d039.md:15,69`, `d040.md:15,73`; corresponding `evidence-38.md`, `evidence-39.md`, `evidence-40.md:7` | FIRM | other | Each day directs the teacher and parent to put the stimulus on the reverse of the half slip. Each accompanying piece instead instructs the teacher to print the question beside the stimulus. `materials.csv:111-113` repeats the beside instruction. `lesson.py:184-193,2395` brings these incompatible directions onto the same teacher page. This breaks the rule against a page contradicting itself and the requirement that materials agree with their data. | Retain the duplex arrangement already specified in the classroom and home directions. In all three evidence headers and corresponding materials notes, specify one question on the front, the named stimulus on the reverse, and folding before distribution. Keep the marked slip intact for return. Count this shared defect once on day 38. |
| `d038.md:31` | SOFT | handoff | “The written task and the copy check” makes the previous work unnecessarily difficult to identify. The two required handoffs are the revision reason and the timing decision linked to passage C. The independent-witness photograph question is a different task on day 37. | Replace that sentence with “Reopen the revision cue. Keep passage C folded until the five-minute group.” Retain the two separate repair slots. |
| `d039.md:31` | SOFT | ladder | “Compare scoops as on day 5” implies the earlier task also used scoops. Day 5 used standardized stone weights and their role in comparing quantities, particularly `s01-P5-4`. The grain stores are new. | Say “Recall day 5’s standard weights. Apply the same idea to the two grain scoops.” |
| `d040.md:55,57` | SOFT | engine | The students outside the repair group annotate earlier writing and Qin reform, then immediately fill the same two history entries during `s04-P40-3`. The guide choice, component limits and grouping of “fish” still supply genuine independent work. | Give those peers the earlier inscription and reform dates to locate on the timeline. Reserve the written explanation of what existed and what changed for `s04-P40-3`. |
| `d041.md:11,31` | SOFT | ladder | Day 22 distinguishes an earlier building core from later additions. The explicit earlier practice distinguishing dated evidence from first use is day 30, `s03-P30-4`. The current reference obscures the more direct teaching link. | Keep the day 22 spaced return and identify its actual example. Add “Recall day 30’s distinction between surviving writing and its first use.” Shorten the surrounding directions to maintain the prose cap. |

Counts: 1 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 38 | 1 | 1 |
| 39 | 0 | 1 |
| 40 | 0 | 1 |
| 41 | 0 | 1 |

The shared printing finding also affects days 39 and 40. It is counted once.

Data fixes for the lead: In `materials.csv:111-113`, replace the sentence “Print the item once beside this evidence.” with “Print the question once on the front of the numbered half slip and this evidence on the reverse.” Preserve each row's existing title, fold instruction, owner, return day and remaining fields. No changes to `days.csv`, assessment items, practice keys, wrongs or handback minutes are needed.

For the layer above: See the section report's U6 timing reconciliation. Retain the existing goals and assessment demands.

Checked / not checked:

- **Mechanical checks.** Both requested `dayshape.py report` commands returned zero exceptions, covering 42 written teaching days and 124 planned teaching days in the first report. The course shape requires 13 independent minutes. `frame.py check` returned zero failures.
- **Lesson check limitation.** The requested filtered `lesson.py check` stopped with `FileNotFoundError` because the read-only sandbox had no usable temporary directory. Direct in-memory calls to its day, piece and additional gate functions found zero failures. Each day produced the informational note about the section's kit number 21. Printed fit and actual rendering remain unverified.
- **Reading load.** Using `lesson.words()` on the student frame, relevant question stems, required sheet text, returned work and stated oral exclusions produced conservative working counts of approximately 331, 387, 266 and 377 words respectively. All are within the 400-word course limit. Teacher prose counts were 747, 748, 743 and 746 against 750. Home blocks were 138, 111, 127 and 127 words against 170.
- **Safety and access.** Forced labor is named plainly. The pages distinguish service from punishment, avoid reenacting coercion, require no personal disclosure and keep gunpowder to historical evidence and uses. The bilingual family note, private folders, public pass option and enlargement or dictation supports are present.

**Engine and timing audit**

| Day | Full and shorter arithmetic | Retrieval, showing and individual work |
|---|---|---|
| 38 | 8 + 9 + 10 + 13 + 5 + 5 = 50. Shorter 7 + 5 + 10 + 18 + 5 = 45. Together uses 300 + 30 + 90 + 30 + 30 + 120 = 600 seconds. | `d038.md:31-33,45-53,57-63,67,95`. Every Zhou response is checked. Thirty dots at three seconds each take 90 seconds. The day 37 group gets five minutes. Coached students have eight independent chain minutes plus five solo evidence-check minutes. The shorter path preserves all thirteen. |
| 39 | 6 + 10 + 9 + 15 + 5 + 5 = 50. Shorter 6 + 7 + 9 + 18 + 5 = 45. Together uses 3 + 4 + 2 = 9 minutes. | `d039.md:31,43-47,51-57,61,89`. Conquest and common units are retrieved. Thirty verbs at two seconds take 60 seconds within four minutes for marking and checking. Coached students have ten solo comparison minutes plus five independent priority-check minutes, or ten plus three on the shorter path. |
| 40 | 6 + 9 + 11 + 14 + 5 + 5 = 50. Shorter 5 + 6 + 11 + 18 + 5 = 45. Together uses 300 + 30 + 180 + 30 + 120 = 660 seconds. | `d040.md:31,39-41,47-51,55-61,65,93`. Every letter answer is scanned. Thirty students × two component marks × three seconds = 180 seconds. Thirty students × two history entries × five seconds = 300 seconds during the independent work. Coached students have nine plus five independent minutes, or nine plus four on the shorter path. |
| 41 | 7 + 6 + 11 + 16 + 5 + 5 = 50. Shorter 5 + 6 + 11 + 18 + 5 = 45. Each guided round uses 25 + 150 + 120 + 5 = 300 seconds. Two rounds plus 60 seconds = 11 minutes. | `d041.md:31,41-45,49-55,59,87`. Students retrieve Qin dates and the limit of a dated sketch. Thirty boards × five seconds = 150 seconds per round. Teach and Together total seventeen minutes. Coached students have eleven plus five independent minutes, or eleven plus two on the shorter path. |

- All four exits allocate 30 seconds for putting work away and distributing slips, 15 for directions, 150 for individual responses, 15 for collection and 90 for the completion scan. Total 300 seconds. The completion scan allows three seconds per student. Detailed marking is separate, with thirty × twenty seconds = ten minutes.
- The fifteen pairs work simultaneously. A one-minute turn each costs two classroom minutes. Other students have named work during coaching. Each home route totals 6 + 10 + 14 + 5 = 35 minutes.
- The nine-minute preparation estimate allows six minutes of copying and three minutes for folding and stacking. That permits six seconds per student for the latter work before other setup. Actual copying, folding and marking speeds were not measured.

**Exit questions and answer exposure**

| Scored question | Teaching located | Answer search and judgment |
|---|---|---|
| `s04-X38`, `items.csv:251` | `d038.md:33,37-41,49-59`. Family succession, conquest, central selection and enforcement are taught separately. Day 32 lines 41-43 establish inherited rank and the weakening of royal control. | Checked `sources-38.md:11-33`, the cart-order practice, family note, retained day 37 work, teacher model and `evidence-38.md:11-20`. The arrow legend supplies the diagram convention. Students must still explain how conquest enabled appointments and contrast succession. No complete answer to that question is supplied. |
| `s04-X39`, `items.csv:252` | `d039.md:35-39,43-53`. The class learns common-unit comparisons, compulsory labor, censorship, the distinction between proposal and action, and consequences for affected people. | Checked both history accounts, `sources-39.md:10-32`, returned District offices, the grain and tomb practice, and `evidence-39.md:11-13`. The new record names policies. Students must construct the balance of one gain and two costs. The key accepts different supported effects. |
| `s04-X40`, `items.csv:253` | `d040.md:35-41,47-51,57-61`. Meaningful syllables, historical sound clues and alphabetic sound representation are modeled and applied. | Checked `sources-40.md:10-30`, the concealed 湖 example, the returned policy slip, teacher explanations and `evidence-40.md:11`. The fictional reader supplies the misconceptions. The correction is absent. The earlier model and definitions are appropriate preparation for a new daily example. |
| `s04-X41`, `items.csv:254` | `d040.md:43`, `sources-40.md:24-28`, `d041.md:35-37,41-55`. Processes, uses, dated evidence, early paper and later improvement are taught. Day 30's casting work supplies additional preparation. | Checked both practice pairs, the material panel, process matches, timeline, returned learner note, hints and `evidence-41.md:11-22`. The mixed strip omits the four technology names and requires an additional process or use. References are numbers only. The day closes notes before the response. Either pre-Qin order earns credit. |

**Handoffs**

- Day 37's one-minute revision cue and five-minute passage C group land separately on day 38. The retained work and timing agree with `handbacks.csv:59-60`.
- E38 reaches day 39 for appointment and chronology, E39 reaches day 40 for coercion, consent and uneven benefit, and E40 reaches day 41 for component clues and reform. Each has a one-minute private return and five-minute repair with peer work.
- E41 reaches `u04-2/d042.md:25,31,51` for the Han band, private correction, later gunpowder evidence and process matching. This agrees with `handbacks.csv:67-68`.
- The saved accounts for day 49 are named in the materials ledger and `u04-4.md:127`. The day 49 page does not yet exist, so its eventual execution could not be verified.
- Historical and linguistic source checks are linked in the section report. No historical correction in this verdict rests solely on memory. Timing feasibility remains an estimate from the written actions. This was a contributor page read, without a separate blind key read or classroom trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:38": {"courses/world-geography-and-ancient-civilizations-ii/u04-1/d038.md": "8720434e2c8b9614"}, "day:world-geography-and-ancient-civilizations-ii:39": {"courses/world-geography-and-ancient-civilizations-ii/u04-1/d039.md": "ba799cb3bd11ff0d"}, "day:world-geography-and-ancient-civilizations-ii:40": {"courses/world-geography-and-ancient-civilizations-ii/u04-1/d040.md": "f6995bf70eeb9925"}, "day:world-geography-and-ancient-civilizations-ii:41": {"courses/world-geography-and-ancient-civilizations-ii/u04-1/d041.md": "f8c250074ac4e27c"}} -->
