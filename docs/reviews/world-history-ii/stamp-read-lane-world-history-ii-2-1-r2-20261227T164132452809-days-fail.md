STATUS: FAIL
Line: days world-history-ii 16-18

I read days 16, 17 and 18 in full and in order, including the home paths, student pages, printed sources, exit evidence and corresponding item rows. All three use the sources engine in the prescribed order, with genuine retrieval, individual marks, individual writing and fresh exits. The day 16 retry timing, two practice keys and one mechanical handback failure prevent a pass. The last is a checker wording problem. Day 19 actually provides the return.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d016.md:53-57 | FIRM | timing | The second five minutes allocate 120 seconds to writing, 90 seconds to the first scan and 90 seconds to retries. On the many-miss path everyone marks again. At the page's own three seconds per comparison, 30 × 3 = 90 seconds for the retry scan alone. That leaves zero seconds to redirect, make the new marks or record the retries. The same five minutes remain on the short path. | Allocate 90 seconds for concise independent answers, 90 for the initial scan, 30 for the guidance and simultaneous retry, and 90 for the final scan, recording results on the walk. Use adjacent response boxes for the trial and farm link. Keep the full ten-minute Together block. |
| d016.md:33,113; items.csv:130 | FIRM | key | `s02-P16-a` asks whose access should be checked. Its key requires a group **and** an unanswered question. “People who live far from the workshops” correctly answers the printed question but cannot meet both look-fors. This breaks the rule against requiring an unasked element. | Change the stem to “An invented rule opens workshops to everyone. Whose actual access would you check? What would you need to find out about that group's access?” Keep both look-fors. |
| d016.md:43 | SOFT | content | The repair says the closed hall prevented meetings. The day 15 evidence establishes loss of that venue. Its key explicitly leaves other venues unknown. The unqualified explanation risks repeating the inference the repair should limit. | Say “The closed hall prevented meetings there even after repeal. The note does not establish whether another place was available.” |
| d016.md:83-86 | SOFT | other | The home block refers to the three recall prompts and land task without naming their item rows. LESSON-DAY.md:264-269 explains that only named questions receive their answers in the home view. | Name `[[s02-P16-b]]`, `[[s02-P16-c]]`, `[[s02-P16-d]]` and `[[s02-P16]]` in their existing home parts. |
| d016.md:101; wrongs.csv:137-138 | SOFT | handoff | Tomorrow flags universal gains from output as error B. The exit's wrong-answer rows contain only A and H. B does have a practice row and day 17 provides a repair, so nobody loses the slot. | Add the expressed B inference to the exit's wrong-answer rows, or identify B explicitly as coming from the retained practice evidence. |
| d017.md:49-53,111; items.csv:136 | FIRM | key | `s02-P17-b` asks which action becomes harder when credit costs more. The key additionally requires an explanation of the constraint. “Installing the engine” is a correct response to the printed question. The teacher also asks for a marked action alone. | Ask “Which action on your branches would become harder if credit cost more? Explain why.” Have every student mark the action and add a short reason. Check both before release. |
| d017.md:57-59 | SOFT | engine | Other writers are told to test their initial ranking in the first five minutes, but the first explicit direction to construct a three-pressure ranking comes during the following twelve. The student sheet supplies the task, so it remains runnable. | Tell the uncoached writers to make a provisional three-pressure ranking immediately, then test it against the Britain reading while the teacher coaches. |
| d017.md:79-82 | SOFT | other | The home block asks for the invented-province response without naming `s02-P17-a`. Its generated answer will be absent from the home view. | Replace the province direction with `[[s02-P17-a]]` and retain the preceding repair. |
| d018.md:91; u02-2/d019.md:33 | FIRM | mechanical | The direct `lesson.check_day` result is `the exit ticket s02-X18 goes back, but day 19 never hands it back (handbacks.csv)`. The receiving page says “day 18’s tickets” with a curly apostrophe. The matcher in lesson.py:878 recognizes E18 or an ASCII apostrophe. The five-minute return and repair are present in substance. The brief nevertheless makes a failing line binding. | Change the receiving sentence to “Use five minutes including distribution for the private return of E18.” Preserve the comparison, relative-power consequence and error L repair. Rerun the section check. |
| d018.md:35,103 | SOFT | other | The fleet prompt asks for a sketch. The student page has no sketch box and directs the notebook specifically to the later claim. Graph paper is listed, so students have a workable medium. | Add “Sketch the fleets on your graph paper” beside `[[s02-P18-a]]`, or add a `{sketch}` box. |
| d018.md:75 | SOFT | other | The home recall directs the fleet sketch without naming `s02-P18-a`, leaving the parent without its printed numerical prompt and answer in the home view. | Name `[[s02-P18-a]]` in the six-minute recall part. |

**Counts:** 4 FIRM, 7 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 16 | 2 | 3 |
| 17 | 1 | 2 |
| 18 | 1 | 2 |

The day 16 crop-to-cloth repair is counted once in the section report.

**Data fixes for the lead:**

- `items.csv`, `s02-P16-a`, replace `stem` with the two-question wording in the finding. Raise version 1 to 2.
- `items.csv`, `s02-P17-b`, replace `stem` with the question and explanation request in the finding. Raise version 1 to 2.
- `wrongs.csv`, add `item_id=s02-X16`, `shown=More cloth means everyone gained.`, blank `compute` and `value`, `error=B`, `note=Record once only when expressed.`
- Retain `handbacks.csv` rows 27-29 and 40-42. Their destinations and minutes match the intended returns.
- Raise the affected day versions when changing the item wording. Keep existing IDs.

**For the layer above:** The section report identifies the day 16 guided-repair requirement and the unit-level coal inference. No additional changes to the goals or standards are needed.

**Checked / not checked:**

- **Engines and minutes.** The `sources` floor is 13 individual minutes. Day 16 totals 8 + 7 + 10 + 13 + 5 + 7 = 50. Day 17 totals 7 + 7 + 8 + 17 + 5 + 6 = 50. Day 18 totals 7 + 9 + 8 + 15 + 5 + 6 = 50. Removing Partners gives 45 on each day and preserves the individual minutes, returns and exits. Home paths total 37, 37 and 36 minutes.
- **I1-I4.** Day 16 retrieves at lines 33-35, checks the trial at 53-57, coaches the reflection group at 61-63 and exits at 71 with Tomorrow at 101. Day 17 retrieves at 33-35, checks branches at 49-53, coaches the E16 group at 57-59 and exits at 67 with Tomorrow at 95. Day 18 retrieves at 33-35, checks both source marks at 45-49, coaches the E17 group at 53-55 and exits at 63 with Tomorrow at 91.
- **One adult.** Fifteen simultaneous pairs use two one-minute speaking turns and three minutes of writing or revision. Each day's after-class estimate is 30 × 20 seconds = 600 seconds, or ten minutes. The classroom plans use row distribution, private folders and individual work during coaching. The day 16 retry exception is detailed above.
- **Reading load.** Using `lesson.words`, the student pages with expanded stems contain 166, 111 and 108 words. Adding each complete new source sheet, evidence slip and exit stem gives 504, 301 and 408 words before read-aloud exclusions. Removing the explicitly read-aloud main accounts and day 16 hook gives 313, 253 and 295 words respectively, before any return to earlier material. Kit 21's teacher ceiling is 1,200 words at 50 minutes. Teacher prose counts are 973, 887 and 803. The classroom reading estimates were checked against the named read-aloud instructions, without a timed student trial.

**Question-by-question evidence and answer exposure**

| Item | Where taught or retrieved | Where the answer was checked |
|---|---|---|
| P16-a | d001.md:42-48 and d015.md:71, permission versus actual access | E15, returned reflection and d016.md:33. The workshop case is fresh. The key asks for an extra response. |
| P16-b | World History I retrieval specified in s02.md:42, repaired at d016.md:43,51,95 | Opening directions and the face-down Britain sheet. No worked surplus response precedes retrieval. |
| P16-c | Same grade 9 retrieval, sequence supplied at d016.md:51 | Student prompt, hook and trial sheet. The named operations are unordered in the prompt. |
| P16-d | Scientific Revolution retrieval in s02.md:42, applied at d016.md:53-57 | Hook, student prompts and equal-output trial. The trial is withheld during recall. |
| P16-e(a) | d001.md:42-44 and the Rochester hook at d016.md:35 | sources-16.md:14,20 and hook narration. The evidence supplies hours and output. The student must judge the inference. |
| P16-e(b) | d001.md:42-44, missing voices and corroboration | sources-16.md:14 and d016.md:35-39. The identification of the missing voice follows the initial question. |
| P16 | d016.md:39-57,61-63 | sources-16.md:14-36, trial and teacher model. The source supplies facts. The combined employment and power explanation requires a student connection. The guided-repair omission is reported above. |
| X16 | d016.md:43-45,51-63,95-97 | Teacher model, retained readings, organizer, student page and exit-16.md:10. No completed explanation of this district is supplied. |
| P17-a | d004.md:42-52 and d017.md:35,39 | Earlier France work and sources-17.md:12. The invented province requires its own connection. |
| P17-b | d016.md:45,95 and d017.md:41-49 | Investment note, road example and branch diagram. The action is selected from the student's diagram. The explanation requirement is unasked. |
| P17 | d017.md:39-49,57-63 | sources-17.md:16-45 and retained Britain reading. The one-token demonstration leaves the two-token comparison and ranking to students. |
| X17(a) | d017.md:41-49,57-59 | Road example, market grid, ranking and exit-17.md:10. The shared-coal comparison is new. |
| X17(b) | d017.md:41-45,57-63 | Same materials. Neither priority is supplied as the required answer. Either reasoned ranking is accepted. |
| P18-a | d006.md:47-49 and d018.md:35 | Previous balance-of-power work and the new fleet figures. The lead falls from six ships to three. |
| P18-b | d018.md:41,45-49 | sources-18.md:25-27. Locating the organizer and learners in the source is the requested evidence-reading skill. The teacher withholds the identification until after each mark. |
| P18 | d018.md:35-55 | Locator, parallel lanes, Waltham and Japan accounts, retained Rochester account. The dates and reported experiences are evidence for the comparisons. The German relative-power claim remains to be composed. |
| X18 | d018.md:39-55,87 | Both teaching accounts, locator, timeline, earlier notes and exit-18.md:10. The Slater account is newly released. No prior worked answer combines the restriction, knowledge transfer, Japanese sponsorship and consequence. |

- Verified day 15's outgoing reflection at d015.md:107 and day 19's receiving work at d019.md:33,57. No additional lost return was found.
- Checked source accuracy, the schematic locator and timeline for factual contradictions, the bilingual letter, safety and privacy. No required personal disclosures, coercive simulations or unsafe equipment were found.
- Both requested day-shape reports returned no in-scope findings. The full filtered lesson check stopped on the sandbox's unavailable temporary directory. The fallback frame check passed. Direct read-only `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` calls found the one mechanical failure reported above.
- Printed page fit, slip overflow and actual classroom speed remain unverified. Historical verification used the linked sources in the section report. No finding relies on remembered historical facts.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-ii:16": {"courses/world-history-ii/u02-1/d016.md": "566ff28c716361d8"}, "day:world-history-ii:17": {"courses/world-history-ii/u02-1/d017.md": "ebf576103fbf43f5"}, "day:world-history-ii:18": {"courses/world-history-ii/u02-1/d018.md": "a352a9a6301beadc"}} -->
