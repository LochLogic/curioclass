STATUS: FAIL
Line: days career-pathways-grades-9-to-12 32-40,42

I read all ten days in order, the section plan and its twelve accompanying pieces, the unit plan, the relevant course rules and ledger rows, and the earlier materials the days reuse. Two FIRM findings remain. The combined independent reading exceeds the course limit on permitted packet paths, and the day 33 repair for a missed local training requirement substitutes a different constraint. The engine sequences, individual exit opportunities and scheduled packet visits otherwise hold. The days need a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-3/d032.md:17,30,36-44,58-68` and `u02-3/d037.md:17,37-39,51,63` | FIRM | content | `DEFAULTS.md:7` and `lessons.txt:14` cap everything one student must read independently at 450 words. The assurance in `opener.md:48` misses returned work. On day 32, a student moving from Management & Entrepreneurship to Energy & Natural Resources can have Q182 marked G and X102 marked F. Using `lesson.words()`, the student page is 86, X201 is 52, the prescribed comparison 09 cuts are 174 and the training lines are 52. The two required strips add 41 + 34. The returned reading-11 record and Q182 add 16 + 18. That is **473 words** before the 54-word returned X102, rubric and comments. Day 37 independently reproduces the fault. Public Service & Safety gives 73 student-page words + 229 for the prescribed field-66 cut + 64 for X279 and its order + 34 for F + 53 for the returned X263 and its order + 6 for the index = **459**, before new cues or the service context. Both orders were counted without their titles. | On day 32 print only the applicable clauses of each repair strip. Read the common returned ticket and rubric directions aloud during Teach, and read the common X201 notice and question neutrally during the first minute of its five minutes, leaving four for individual responses. On day 37 read the common strategy question aloud before students inspect their individual logs, and read the common student directions during the model. Keep the differing records, cautions and scored prompts intact. Recount the longest permitted combination on every return day, including comments and returned questions, and adjust the print and read-aloud directions until each is at most 450. |
| `u02-3/d033.md:39-41,51` and `u02-1/feedback.md:18` | FIRM | handoff | `u02-3.md:283,288` explicitly assigns error B on day 33 a comparison of the two current program locations against the local training requirement. X201 and `d032.md:70` assess that precise change. The only supplied B strip instead compares a study window, training length and cost. The day directs students to that strip and checks a corrected route link without restoring the required location comparison. A student can carry out the printed repair and still miss the reason the higher-paying route no longer fits. | Give day 33 its own B contrast using the section plan's local-certificate example. Have the student mark both current program locations on the returned notice, test each against the local requirement and revise the recommendation. Check those marks in the existing two-minute group. Retain the earlier B strip for returns that actually concern time and cost. |
| `u02-3/d033.md:61`, `u02-3/d034.md:55` and `u02-1/lesson.md:18-26` | SOFT | engine | The Education planning strip says to plan together while the day and `u02-3.md:368` reserve individual planning. Day 34 identifies five minutes of individual application in each turn but leaves the presenter's independent work during that interval implicit. This makes it harder to verify the intended solo time for all three roles. | Give each student a separate planning line. Permit a shared choice of unrelated symbols, then require individual planning. During each five-minute application have learners independently apply the rule and the presenter independently compare the two opening responses and draft possible cue changes. Keep the fresh final checks and immediate revision. |
| `u02-3/d033.md:59-61` through `d038.md`, `wrongs.csv:613,634,645,656,699` | SOFT | handoff | The section plan at lines 134, 136, 138, 140 and 144 names five field-specific wrong responses and error letters. The matching ledger entries contain only the generic F response. The following days have repair time and the other strips are available, so the repair opportunity survives. The ledger gives the teacher less help selecting the intended strip. | Add the five specific wrong-response rows listed below, retaining the existing generic responses. At sorting, select the specific letter when that mistake explains the work. |
| `u02-3/key-readings.md:621`, `items.csv:616` | SOFT | key | X234's first model answer adds clerks for filings. The assigned `order-030.md:14` instead has 113 trainees, 97 lab places and groups of eight. The second sentence and `d034.md:63` preserve the correct interpretation, so a supported answer need not be rejected. The first sentence nevertheless supplies the wrong setting to a marker. | Replace the model answer with “Add two groups of eight lab places to cover the 16 trainees beyond the original 97. Credit equivalent supported actions under the printed conditions.” Use the same wording in the answer, positive sample and teacher key. |

**Counts: 2 FIRM, 3 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 32 | 1 | 0 |
| 33 | 1 | 2 |
| 34 | 0 | 1 |
| 35 | 0 | 0 |
| 36 | 0 | 0 |
| 37 | 0 | 0 |
| 38 | 0 | 0 |
| 39 | 0 | 0 |
| 40 | 0 | 0 |
| 42 | 0 | 0 |

The repeated reading-limit fault is counted once on day 32. The Education and wrong-response findings are counted where they first occur.

**Data fixes for the lead:**

Add these rows to `data/plans/career-pathways-grades-9-to-12/wrongs.csv`. Leave `compute` and `value` empty and use `Use the matching private contrast.` in `note`.

| item_id | shown | error |
|---|---|---|
| s02-X209 | Thirty-seven plants | E |
| s02-X230 | Cleaning time can be dropped | G |
| s02-X241 | Leave out the landing | G |
| s02-X252 | One post is almost enough | H |
| s02-X295 | Every program accepts all training | C |

In `items.csv`, row `s02-X234`, replace `answer` and the positive portion of `samples` with the corrected two-group answer above. Retain the negative sample `Ask someone else to decide`. Update the version with the corrected key.

**For the layer above:** none. The existing section plan specifies the missing local-access repair. Both FIRM findings can be resolved without lowering a goal, removing a source or changing an assessment demand.

**Checked / not checked:**

- Read the required kit lessons first, then the named plans, pieces, days, applicable ledger records, course rules and engine specifications. Checked the earlier packet dependencies, comparison sheets, field assignments, replacement orders, feedback strips and return routes.
- Both verbose `dayshape.py` reports completed with zero offending lines. The course shape command also completed.
- The filtered `lesson.py check` stopped because the sandbox supplied no usable temporary directory. The fallback `frame.py check career-pathways-grades-9-to-12` reported zero failures. Direct read-only checks of the ten days and twelve pieces returned no non-NOTE failures.
- Checked retrieval, the teacher's response to every student's `Show:`, last-exit grouping, solo work, exit collection and Tomorrow on each day. The Education clarification is recorded above.
- Checked the 45-minute totals. Day 32 uses 5 + 5 + 6 + 14 + 5 + 10. Days 33 and 36 use 5 + 2 + 20 + 5 + 13. Day 34 uses 5 + 2 + 25 + 5 + 8. Day 35 uses 5 + 3 + 18 + 5 + 14. Days 37 through 39 use 5 + 2 + 24 + 5 + 9. Day 40 uses 5 + 3 + 21 + 5 + 11. Day 42 uses 5 + 10 + 5 + 20 + 5. Checked the shorter paths separately.
- The 15 written visits consume 15 × 90 seconds = 22.5 minutes, including movement. On days 33 and 36, twelve take 18 minutes and three take 4.5 minutes during Groups. The paper path provides 23 working minutes after the group. Day 34 allows 7.5 minutes for five visits in the first eight and 15 minutes for ten in the later window. Days 37 through 39 provide 23 minutes. No simultaneous oral conferences are required.
- Checked the equipment alternatives, seated trials, cutting directions, cleanup, fictional financial records, private alternatives, leave-outs and direct decisions at age 18. Checked the home schedules against the course's 30-to-40-minute range.
- Traced all 115 daily exit versions individually. Their teaching locations are grouped below because each group uses the same instructional sequence.

| Exit items | Teaching and practice checked |
|---|---|
| X201 | `d032.md:48-60`, source scope, preparation, wages, training and dated comparison |
| X205-X218 | `d033.md:45-57`, field-specific evidence, independent decision and job card |
| X219-X234 | `d034.md:43-55`, source limits and defensible next action |
| X235-X250 | `d035.md:46-60`, failed condition, adaptation and retest |
| X251-X266 | `d036.md:44-54`, combination, requirement and measured result |
| X267-X282 | `d037.md:43-53`, comparable checks, strategy traces and decision |
| X283-X302 | `d038.md:43-53`, final field decision and dated support |
| X202, X303-X315 | `d039.md:43-53`, ordered prerequisites, route and program evidence |
| X203 | `d040.md:40-60` and `d039.md:51-53`, revision, verification and defended step |
| X204 | `d042.md:41-58` and `d040.md:46-60`, correction, dated evidence and revised action |

- Checked the guided questions and repair rounds against the examples, spoken models, field sheets, station records, covered orders, returned work and student-held materials. Found no directly copyable answer to the same scored question. Day 42 explicitly prevents assigning the repeated evening-course case twice.
- Spot-checked external facts against [national occupational projections](https://www.bls.gov/emp/tables/occupational-projections-and-characteristics.htm), [Colorado occupational wages](https://www.bls.gov/oes/2023/may/oes_co.htm), [horticulture course hours](https://fvtc.edu/courses/agriculture-horticulture-natural-resources/horticulture/20-001-7/horticulture-landscape-entrepreneur), [workplace accommodation guidance](https://www.eeoc.gov/laws/guidance/enforcement-guidance-reasonable-accommodation-and-undue-hardship-under-ada), [Nez Perce fisheries management](https://nezperce.org/government/fisheries-resources-management/department-of-fisheries-resource-management/), [service obligations](https://www.law.cornell.edu/uscode/text/10/651), [veterans' education guidance](https://www.legion.org/member-services/veterans-services/veterans-education/frequently-asked-questions), [Childhelp](https://childhelphotline.org/) and [988 support](https://988lifeline.org/get-help/). I did not independently reopen every dated offer, tuition schedule or employer record. No finding rests on outside-source memory.
- Checked hand-offs against the available pages and handback ledger. The day 41 and day 44 receiving pages were unavailable for direct verification. Day 43 explicitly reserves the subsequent day 42 response. I did not assess rendered artwork, physical print fit or classroom performance.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:career-pathways-grades-9-to-12:32": {"courses/career-pathways-grades-9-to-12/u02-3/d032.md": "f52d861bfcb09f15"}, "day:career-pathways-grades-9-to-12:33": {"courses/career-pathways-grades-9-to-12/u02-3/d033.md": "256fda5dd68c4f9e"}, "day:career-pathways-grades-9-to-12:34": {"courses/career-pathways-grades-9-to-12/u02-3/d034.md": "7908af948d8766de"}, "day:career-pathways-grades-9-to-12:35": {"courses/career-pathways-grades-9-to-12/u02-3/d035.md": "15ca593c23acb931"}, "day:career-pathways-grades-9-to-12:36": {"courses/career-pathways-grades-9-to-12/u02-3/d036.md": "6a0f1dd348555159"}, "day:career-pathways-grades-9-to-12:37": {"courses/career-pathways-grades-9-to-12/u02-3/d037.md": "7d79bd303a4a7075"}, "day:career-pathways-grades-9-to-12:38": {"courses/career-pathways-grades-9-to-12/u02-3/d038.md": "e7fb754e39c802af"}, "day:career-pathways-grades-9-to-12:39": {"courses/career-pathways-grades-9-to-12/u02-3/d039.md": "49aff97bb40ae567"}, "day:career-pathways-grades-9-to-12:40": {"courses/career-pathways-grades-9-to-12/u02-3/d040.md": "4931629ac1c1c9de"}, "day:career-pathways-grades-9-to-12:42": {"courses/career-pathways-grades-9-to-12/u02-3/d042.md": "e7728ac973ad33cf"}} -->
