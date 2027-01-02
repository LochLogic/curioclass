STATUS: FAIL  
Line: days math-grade-6 124-126

I read days 124 to 126 in full against section 7.2, all eight accompanying pieces, the unit plan, the applicable course rules and CSV records. All three days teach their stated goals, use the explicit engine and give independent exits with correct mathematical answers. Two promised follow-up repairs disappear at the transition into section 7.3. The receiving pages need corrections before these hand-offs are ready for final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d125.md:82,94; d126.md:55; u07-3/d127.md:40–44,79 | FIRM | handoff | A student who misses E125 and its day 126 retry receives a star for day 127. Section plan u07-2.md:72, opener.md:39 and handbacks.csv:141 explicitly reserve two minutes for s07-P125-13, even after a correct E126. Day 127 teaches and retraces the ray without assigning that attempt. Its home block also omits it. The five-minute E126 group at d127.md:54 serves a different exit. | On day 127 replace the final two minutes of retracing with s07-P125-13 for starred students. Give one minute to draw the span to -12.75 and one to check and revise its positive length of 12.75 units. Others retrace the ray. Carry **Which is farther?** and its key into class and home. Preserve the separate E126 repair. |
| d126.md:83,95; u07-3/d127.md:54,94; u07-3/d128.md:40–44,79 | FIRM | handoff | Section plan u07-2.md:72, opener.md:39–40 and handbacks.csv:142 require a persistent E126 miss to receive a changed attempt on day 128. Day 127 checks its first retry without directing students to star another miss. Day 128 spends the repeated split on everyone and has no distance or comparison follow-up. Its home block loses the same promise. | On day 127 use the minute-five self-check to star persistent D or E misses privately. On day 128 replace the final two minutes of repeated splitting for those students with s07-P126-13 for D or s07-P126-14 for E. Give one minute to reconstruct and one to check and revise. Keep the midpoint argument and the newer five-minute repair. Repeat the substitution at home. |
| d124.md:84,132–148 | SOFT | other | The generated home directions call s07-P124-7 “Try again 124 (side 2).” The retry is on side 1. The side 2 question asks for a warmer reading, which everyone needs. The parent still receives its complete stem and answer. | Give s07-P124-7 its own bold label, `**Warmer reading.** [[s07-P124-7]]`, on side 2 so the home view points to the right task. |
| d124.md:18–19; d125.md:17–18; materials.csv:243–244 | SOFT | other | Both exit-slip material records say to retain an attached drawing. Neither exit has an insert or requires a drawing. This could send a teacher looking for a missing master. | Replace the notes for Exit slip 124 and Exit slip 125 with “Number the half slip and return it privately.” Keep the attachment instruction for Exit slip 126. |
| d126.md:152; practice-126.md:34; items.csv:1441 | SOFT | content | “Which is longer?” is printed outside s07-P126-6. Its answer is already in that row's key, but the question disappears from the generated home question and from a reading of the stem alone. LESSON-DAY.md requires questions to live in data. | Append “Which is longer?” to the s07-P126-6 stem and remove those three words after the reference on both printed copies. Retain the answer and look-fors. Raise the item and day versions. |

**Counts: 2 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 124 | 0 | 2 |
| 125 | 1 | 0 |
| 126 | 1 | 1 |

The two FIRMs are counted against their originating exits. Both require action on receiving pages outside the three-day writing scope.

**Data fixes for the lead:**

- `materials.csv`, rows 243 and 244, `note` → `Number the half slip and return it privately.`
- `items.csv`, s07-P126-6, `stem` → `Fill the last two gaps. Draw the debt lengths from zero on the same scale and label them in dollars. Which is longer?` Set `version` to `2` and advance d126.md to draft 3.
- Keep the existing handbacks.csv rows 141 and 142. They already specify the missing follow-ups.

**For the layer above:** No change to the unit plan or section 7.2. In the receiving section plan `docs/courses/math-grade-6/u07-3.md:107,132`, add the two-minute substitutions specified in the FIRM findings to the respective Teach blocks. The evidence is `u07-2.md:72` and `handbacks.csv:141–142`. Both fit within the existing ten minutes of Teach.

**Checked / not checked:**

- **Mechanical checks.** Both requested dayshape reports returned zero off-engine days and plans. The earlier-unit interleaving notice is report-only for grade 6.
- **Sandbox limitation.** The filtered full `lesson.py check` stopped because no writable temporary directory was available. `frame.py check math-grade-6` returned zero failures. The read-only `lesson_course.py math-grade-6 124 126` check with browser printing disabled returned zero failures on the three days and all eight pieces. Printed side counts and physical slip fit remain unverified.
- **Engines.** Each day has five minutes of written retrieval, ten of Teach, five of Together with `Show: boards`, twenty of On your own, five of Partners and five of Exit ticket. The teacher checks all thirty responses, addresses many or few misses and rechecks corrections. The small group comes from the preceding exit. I1 through I3 hold. I4 has the two follow-up failures above.
- **Timing and one adult.** Each full day totals 5 + 10 + 5 + 20 + 5 + 5 = 50 minutes. Dropping Partners gives 45. The opening takes 15 + 45 + 30 + 30 + 90 + 60 + 30 = 300 seconds. Together allows 120 seconds to write and 30 × 2 = 60 seconds to scan, leaving 120 seconds for correction and rechecking. The five-minute repair uses 2 + 2 + 1 minutes, leaving fifteen minutes for the common independent work, including its checks. Fifteen pairs work concurrently for 1 + 1 + 3 minutes. Each home path totals 35 minutes. Marking takes 30 × 30 seconds = 15 minutes on days 124 and 126, and 30 × 20 seconds = 10 minutes on day 125. These are planning estimates, untested in class.
- **Reading load.** Using `lesson.words()` and including the exit, insert where applicable and the longest additional prior-day starred prompt gives conservative totals of 352, 288 and 356 words. All are below the 400-word limit. Teacher and home prose also pass their caps.
- **E124, s07-X124.** Signed balances and neutral zero are taught at d124.md:41–43,59. Underwater reference, height and order are taught at :49–53. The greater-than notation and turned thermometer are taught at d122.md:40–42. Checked the spoken models, student sides, Stall records, Try again 124, returned slips and exit stem. Neither requested comparison is supplied with its answer. The key correctly distinguishes higher balance, shallower elevation and both zeros.
- **E125, s07-X125.** The bars, nonnegative length, opposite points and zero are taught at d125.md:40–42. Students measure and interpret spans at :48–58. Checked both student sides, Game positions, Try again 125, the strip model and the exit stem. The opposite 10.5-meter case remains independent. Both absolute values and the contextual distance are correct.
- **E126, s07-X126.** Signed order comes from d122.md:40–42 and d123.md:43–45. Absolute distance comes from d125.md:40–42,58. The distinction between order and magnitude is modeled and explained at d126.md:41–43,57–59. Checked both student sides, Two columns, Try again 126, the spoken comparisons and insert-126.md:12–18. The insert gives only the three elevations. A is lowest and farthest, C closest at 5.5 meters. The key is correct.
- **Hand-offs.** Verified ordinary and combined-calendar returns from days 122 and 123, the E124 order and direction retries and their day 126 follow-ups, the E125 first retry, and day 127's first E126 repairs. The two later attempts are missing as recorded above.
- **Pictures and safety.** Checked the mathematical positions, intervals and labels in the supplied SVGs and the marker table. The practice copies agree with the day figures. Money contexts use invented stalls and require no personal disclosure. No safety fault found. Visual quality was outside this read.
- **Sources.** Verified the source-map decisions, lesson topics and CC BY 4.0 notices against the [unit overview](https://im.kendallhunt.com/MS/teachers/1/7/index.html), [lesson 5](https://im.kendallhunt.com/MS/teachers/1/7/5/preparation.html), [lesson 6](https://im.kendallhunt.com/MS/teachers/1/7/6/preparation.html) and [lesson 7](https://im.kendallhunt.com/MS/teachers/1/7/7/preparation.html). The three day credits agree with the section plan. The anticipated student errors are labeled from memory in the plan and register. No outside factual finding here rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:124": {"courses/math-grade-6/u07-2/d124.md": "31921d43c500609e"}, "day:math-grade-6:125": {"courses/math-grade-6/u07-2/d125.md": "e34e6f6b5d983d6a"}, "day:math-grade-6:126": {"courses/math-grade-6/u07-2/d126.md": "2f0a0fae5c448666"}} -->
