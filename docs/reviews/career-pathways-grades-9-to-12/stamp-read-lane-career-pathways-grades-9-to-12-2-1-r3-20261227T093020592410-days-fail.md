STATUS: FAIL  
Line: days career-pathways-grades-9-to-12 22

I read Day 22 against the section plan, its 350 supporting pieces, the unit plan, applicable course rules and ledger rows. The assessment preserves the selected cluster, private substitutions, revised evidence and independent readings. Two FIRM findings remain. Two assessment paths lack instruction in calculating a mean from separate observations, and the receiving day fails the mechanical hand-back check.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-1/insert-22-06.md:40-42`, `insert-22-13.md:32-34` | FIRM | ladder | D32 requires average weekly gross pay and D65 requires mean arrival time. `u02-1.md:33,328` requires teaching the component operations on unrelated data. `field-32.md:14-16` compares paid rehearsal lengths. `field-65.md:14-16` assigns calls against a deadline. Neither teaches summing separate observations and dividing by their count. The mean-time demonstration at `d015.md:66` belongs to Manufacturing, a different shared cluster. The rate review at `d015.md:56` starts from a supplied total. | In Day 20's existing Teach block, give the Arts and Public Service paths a separate worked example. “Three deliveries took 12, 15 and 21 minutes. Their total is 48 minutes. Divide by three deliveries for a mean of 16 minutes per delivery.” Explain that weekly pay is totaled across the weeks before division. Cover the example. Include the same instruction at home. Preserve both assessment items. |
| `u02-1/d022.md:103`, `u02-2/d023.md:36` | FIRM | mechanical | `lesson.py`'s `check_day` reports that items 1 through 171 are judged after class but Day 23 never hands back “day 22's assessment.” Day 23 actually returns “day 22 results.” That wording misses the required assessment reference in `LESSON-DAY.md:357-360` and `scripts/lesson.py:543-549`. The repair time exists. | Have the receiving page's owner replace “day 22 results” with “day 22's assessment results” at `d023.md:36`. Retain both five-minute response parts and the existing short-path return on Day 32. |
| `u02-1/d022.md:15,26,61`, `key-readings.md:12` | SOFT | content | The day prepares matching key slips before class. The teacher key directs copying them only after all readings are complete. These instructions give different preparation times for mixed sets. | Change the key's opening direction to “Copy only the assigned lines before class. Keep every key private until all assigned readings are complete.” |
| `u02-1/d022.md:89` | SOFT | other | The home response assumes the learner missed a reading. A learner with every answer correct has no specified task for these ten minutes. | Add “If every reading is correct, choose one result and verify its values, units and calculation together.” |
| `u02-1/d022.md:115`, `insert-22-04.md:16-18` | SOFT | key | The student directions mention checking units. The teacher's reading keys also require a year where applicable. D16 supplies blanks only for station and seconds, although its key includes 2026. | Add “Use the requested year. Include units and the year where the record calls for them.” Accept the year already established by a labeled response field. |

**Counts:** 2 FIRM, 3 SOFT.  
**Day 22:** 2 FIRM, 3 SOFT.

**Data fixes for the lead:** none. The assessment stems, short answers, ownership, error rows and return destinations support the intended check.

**For the layer above:** none. The existing section plan already requires instruction in the necessary operations and reserves the assessment cases.

**Checked / not checked:**

- Read the section and unit plans, supporting pieces, Day 22, relevant earlier instruction, receiving pages, course rules and corresponding CSV records. Checked all 171 assessment rows, including 84 unseen readings, 72 decision labels, 14 plan labels and the revision note.
- `dayshape.py shape` and both verbose reports ran. Zero teaching days or plans were off their engines. `ENGINES.md:107` exempts Check days from retrieval, Show and a separate exit. Day 22 correctly uses the assessment as its evidence.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check career-pathways-grades-9-to-12` returned zero failures. Direct read-only calls to the lesson checker's day and piece checks identified the mechanical FIRM above. Printed-side rendering remains unchecked.
- **Timing.** The classroom and short paths both retain 3 + 18 + 9 + 5 + 10 = 45 minutes. Distribution allows 180 ÷ 30 = 6 seconds per learner with folders already placed. Four, five or six readings take 12, 15 or 18 minutes, leaving six, three or zero minutes for verification. Submission has three simultaneous three-minute steps. Six marking positions have up to 50 seconds each. Recovery and logging each have 300 ÷ 30 = 10 seconds per learner. After-class marking is 30 × 3 = 90 minutes. Home totals 21 + 9 + 5 + 10 = 45 minutes under the assessment-day exception.
- **Reading load.** Using `lesson.py`'s `words()` calculation, the longest selected set counted was 382 words including student directions, the chosen insert and labels, packet index and matching short key. The course limit is 450.
- **Teaching trace.** D01–D72 were checked individually against their corresponding numbered field briefs, the slot assignments at `u02-1.md:309-322` and the teaching days. Common instruction includes dated headings and comparisons at `d013.md:44-58` and `d014.md:42-56`, percentages and rates at `d015.md:49-58`, costs and whole purchases at `d016.md:51-53`, measured trials at `d017.md:46-60`, capacity and density at `d018.md:46-56`, repeated checks at `d019.md:43-57`, and percentage points and relative change at `d020.md:43-59`. The two mean calculations are the exceptions identified above.
- **Replacement readings.** D73–D84 were matched individually to the six deeper briefs and six second-job sheets, with instruction at `d016.md:51`, `d017.md:58`, `d018.md:56`, `d019.md:57` and `d020.md:47,59`. The credited branches and omitted-code treatment agree.
- **Revised evidence.** P1 and P3 are taught at `d020.md:37-39` and `d021.md:42-48`. P2 is taught at `d014.md:44-56` and `d021.md:52`. The private index and filing occur at `d021.md:62`. The assessment requests no second performance.
- **Answer exposure.** Compared all 84 printed records and questions with their ledger stems and short keys. Checked earlier examples, orders, alternate records and the materials available during assessment. Found no same-question answer supplied to students before independent completion.
- **Hand-offs and safety.** Checked Day 21's retained ticket, both receiving paths on Days 23 and 32, and the saved practice attachments on Day 40. Private choices, adult learners' decisions, invented cases and disclosure safeguards are present.
- The assessment records are explicitly invented. No outside source was needed for their arithmetic. Earlier real-world employment sources were treated as context and were not independently reverified. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:career-pathways-grades-9-to-12:22": {"courses/career-pathways-grades-9-to-12/u02-1/d022.md": "dee74c830cf28912"}} -->
