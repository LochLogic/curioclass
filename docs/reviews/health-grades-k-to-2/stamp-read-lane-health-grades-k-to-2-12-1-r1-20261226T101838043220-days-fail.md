STATUS: FAIL  
Line: days health-grades-k-to-2 57-61

I read d057.md through d061.md in order, including their headers, teacher pages, home blocks, student pages, linked pieces and item rows. The normal teaching sequence retrieves earlier learning, checks every child before partner practice and gives each child an exit. Two additional FIRM findings remain in the teaching pages. The three shared section faults above also require correction on the affected days and are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d057.md:17-20,83-93, d059.md:34-46, d060.md:34-46,62-70 | FIRM | lost | Neither reduced-calendar path in u12-1.md:108-110 reaches the standalone day directions. Day 57 only drops matching rounds and still routes feedback to day 58. Day 59 still expects the drum ticket. Day 60 still expects Lee's ticket. Omitting 58 therefore loses the assigned germ teaching, vaccine fact and first self-check. Omitting 59 as well loses the planned care teaching and Lee response. These moves are explicitly required by s12.md:37,41-43 and scope-and-sequence.md:268,271. LESSON-DAY.md:313-314 requires a teacher to be able to teach from the page after reading the opener. | Add the two timed alternatives to the affected teacher pages or a shared teacher supplement explicitly supplied through their headers and opener. Move the cough card, invisible transfer, staying-home explanation and first face check to 57. With 59 retained, receive the story ticket and teach the vaccine fact there. With both days omitted, teach Kai and the lasting hurt on 57, then planned and dental care, vaccination, Lee's response and the story-ticket repair on 60. Preserve the card-free rehearsal and both self-checks. |
| d059.md:52, d060.md:52 | FIRM | engine | The section explicitly requires a repeat if **anyone** selects Kai on day 59 or stops at options on day 60 (u12-1.md:141,158). Both pages substitute “if many.” With one to ten misses, the promised correction can disappear. Neither solo group is selected for that particular error. | On day 59 repeat the request and show the adult decision whenever any child chooses Kai. On day 60 model the pick and rescan whenever any child stops at options. Keep the existing two-minute Together blocks. |
| d057.md:66 | SOFT | timing | The first exit minute includes the story, directions, simultaneous gesture and individual recording. Even before narration, 60 ÷ 30 gives at most two seconds per child. The section asks for missing gestures to be recorded separately, which allows a simpler approach. | Have children hold the gesture while the teacher scans by row and notes exceptions only on a prepared roster. Keep the three independent minutes and the collection minute. |
| d061.md:43,61 | SOFT | timing | The first decision uses 30 + 90 + 90 + 30 = 240 seconds. The retry uses 15 + 45 + 45 + 15 = 120 seconds. Neither breakdown explicitly includes reading its second prompt. The questions are short enough to fit with a small adjustment. | Split the first decision into 30 seconds of setup, 85 for the choice, 5 for the second prompt, 90 for the reason and 30 for collection. Use 15, 40, 5, 45 and 15 seconds for the retry. |
| d061.md:53,57,95 | SOFT | handoff | The teacher is told to break a tie with day 60's piles, but those piles are overall performance groups. They do not by themselves identify whether picks or reasons were more often missing. The separate records do contain the evidence. | Say to compare day 60's separate missing-pick and missing-benefit counts. If those are also equal, model the pick and immediately connect it to its benefit. |

Counts: 2 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 57 | 1 | 1 |
| 58 | 0 | 0 |
| 59 | 1 | 0 |
| 60 | 0 | 0 |
| 61 | 0 | 2 |

Repeated findings are counted on their first affected page. Day 60 shares both day-level FIRMs. The section-level findings remain applicable across the days.

Data fixes for the lead:

- In `materials.csv`, add conditional use notes for the reduced calendar to `Returning cough-and-wash card`, `Chess and vaccine panels`, `Private face strips`, `Visit sort` and `Mouse and fold cards`. Identify day 57 for the returning card and first face check, day 59 or 60 for the moved vaccine model, day 57 for the moved care sort, and day 59 or 60 for the story repair.
- In `handbacks.csv`, add to the `57,58,s12-X57` note that the return moves to day 59 Warm-up when only 58 is folded and day 60 On your own when both are folded. Return every submitted ticket privately. Use the B group for the targeted retry.
- On the double fold-in, specify in the `59,60,s12-X59` note that Lee is answered on day 60, returned after day 61 collection, and remaining G or A needs go to day 68.
- Retain the normal calendar rows and the established day and item IDs.

For the layer above:

- The section report identifies the independent-work and marking changes and the required unit-level correction to Amira's prompt. No additional upstream changes are needed for these day findings.

Checked / not checked:

- Both shape reports and the structural frame check passed. The filtered lesson check could not perform browser printing in the sandbox. The no-browser check reported zero failures for each day and piece.
- All five days total 30 minutes. Teaching days 57 and 59 use 5 + 5 + 2 + 8 + 5 + 5. Days 58 and 60 use 5 + 4 + 2 + 8 + 5 + 6. Day 61 uses 2 + 4 + 18 + 1 + 3 + 2.
- Fifteen simultaneous pairs give a 90-second round. Two required rounds, setup, feedback and clearing take 180 + 30 + 60 + 30 = 300 seconds. Two optional rounds add 180 seconds. The calendars and whole-class repair exceptions are addressed above.
- Day 61's six assessment blocks allow 45 seconds of narration, 5 × 15 seconds of slip scanning, one 45-second private hearing and 15 seconds to switch. That is 180 seconds each and 18 minutes total. The 30 slips and six hearings fit without simultaneous adult work. Teaching-day marking is 30 × 20 seconds = 10 minutes. Assessment marking is 30 × 2 minutes = 60 minutes.
- The checker notes about days 62 and 68 concern unwritten pages. Their planned handoffs are present in s13.md:32-34,113 and handbacks.csv:279-288. The delayed B through F groups have a named response slot. Their future implementation cannot yet be verified.
- The ordinary course uses fictional cases, paper food choices, pretend movements, private responses and appropriate reporting directions. No compulsory disclosure or unsafe physical activity found.

**Question-by-question teaching and answer check**

| Scored question | Where taught | Where the answer was checked |
|---|---|---|
| X57, puppet benefit | d057:44-46,56-62 | Game and folding cards, model, student sketch and story-hour setup at 66. The new benefit is not supplied. |
| X58a, drummer's action | d057:44 and d058:38-44,50-56 | Returning card, puzzle panels, washing rehearsal and drum scene at 66. The drummer's action is not supplied. |
| X58b, protection for the next class | d058:42-46,56 | Contact route, chess scene, student page and drum prompt. The child must link the chosen action to the next group. |
| X59, Lee's visit | d059:42-46,56-62 | Role pictures, Ari's visit, ear sort and Lee's departure scene at 66. The model concerns a different visit. |
| X60a, Teo's pick | d060:42-46,52-60 | Food pairs, decision strip, Bo's practice and the two new foods at 68. Neither option is selected for Teo. |
| X60b, benefit during the wait | d060:44-46,56-64 | Mara, Luz, Bo and the playground scene. The earlier hunger examples supply the concept. The wait is new. |
| E1a, Amira's pick | d060:44-46,52-60 | checkscript61.md:17-21 and d061:43,74. **The banana answer is supplied.** Counted in the section report. |
| E1b, benefit for dancing | d060:42-46,60-64 | checkscript61.md:17-23 and the covered materials at d061:31. The supplied color reason is insufficient. No health reason is disclosed. |
| E2, Dev's benefit | d057:46,58-62 | checkscript61.md:25-29. The restful night is given. Its useful effect is not. |
| E3, Rosa's timing | d059:42-44,56-62 | checkscript61.md:31-35. The two pain moments are given. The child must use them to request timely help. |
| E4, shared stamp | d058:42-44,50-56 and d059:38 | checkscript61.md:37-41. The stamp and snack are supplied without the protective action. |
| E5, Pat's absence | d058:46,58 | checkscript61.md:43-47. The recording supplies the situation. Reduced exposure is not stated. |
| E6, vaccine protection | d058:46,58 | checkscript61.md:49-53. The child's objection is supplied without the explanation of later protection. |
| E7, Bea's reason | d058:42-44,50-56 and d060:42-46 | checkscript61.md:55-63 and d061:49. Both action and reason are elicited. Only the supported reason is scored. |
| X61a, Uma's pick | d060:44-46 and d061:57 | Kite card, Nia's model and yarn scene at 61. The coached food does not appear among Uma's choices. |
| X61b, benefit for winding yarn | d060:42-46 and d061:57 | Kite model, covered pictures and yarn prompt. The earlier activity models the link without answering Uma's question. |

All eight assessment stems match their ledger entries. All 32 section item rows were accounted for. The source verification is listed in the section report. No classroom trial, rendered print inspection or independent blind key pass was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:health-grades-k-to-2:57": {"courses/health-grades-k-to-2/u12-1/d057.md": "b34b1488006f05eb"}, "day:health-grades-k-to-2:58": {"courses/health-grades-k-to-2/u12-1/d058.md": "573272dc783ce30f"}, "day:health-grades-k-to-2:59": {"courses/health-grades-k-to-2/u12-1/d059.md": "882640d569b31b1b"}, "day:health-grades-k-to-2:60": {"courses/health-grades-k-to-2/u12-1/d060.md": "5b6ba7e1c12b13ba"}, "day:health-grades-k-to-2:61": {"courses/health-grades-k-to-2/u12-1/d061.md": "468447177e0140f1"}} -->
