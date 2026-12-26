STATUS: FAIL  
Line: days world-geography-and-ancient-civilizations-i 55

I read day 55 in full against the section 3.4 plan, all five section pieces, the unit plan, relevant course records and the lesson-engine rules. The day teaches the intended delayed action review and follows the `sources` engine. Two FIRM findings remain in the exit procedure. The lesson is not ready for final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-4/d055.md:47–49 | FIRM | timing | The nine-minute exit allocates 240 + 60 + 90 + 120 + 30 = 540 seconds, exhausting the block before issuing the initial materials. The 60-second interval requires collecting, scanning and returning 30 handwritten responses and displaying the look-fors. Even two seconds per response consumes all 60 seconds before collection, display or return. | Stage the sealed reply and slip before the block. Collect originals in ordered row bundles, display the look-fors and return the bundles without individually scanning responses. Reserve individual reading for the existing after-class marking period. Keep the four-minute independent response, ninety-second correction and two-minute fresh application. |
| u03-4/d055.md:47; u03-4/opener.md:10; materials.csv:150–152 | FIRM | content | The teacher distributes West gate during correction. The materials rows explicitly hold West gate until after correction. Folding the Exit box conceals its question but does not expressly conceal the separate photograph caption. | Keep West gate and the Exit box together in closed packets under teacher control. Release both after correction. Within the existing transition budget, allow 40 seconds for the original-slip exchange and look-fors and 20 seconds for distributing the prepared packets after correction. |
| u03-4/d055.md:39,98; follow.md:22–28 | SOFT | other | The written judgment on Looking back has clear teacher directions and assessment criteria, but no corresponding organizer practice row as specified by LESSON-DAY.md:423–429. The existing practice rows cover retrieval, stopping and the photograph. | Add a teacher-judged practice row for the dated comparison and reference it under On your own. Retain the actual class records and comments-only treatment. |
| u03-4/d055.md:78; u05-1.md:81–84 | SOFT | handoff | Tomorrow correctly protects day 56 from another water-action repair but omits the planned use of E55 evidence to select the Nile lesson's scope group. | Add “Use E55 coverage errors to select day 56’s map-scope group. Do not reopen the water action.” |

Counts: 2 FIRM, 2 SOFT.  
Day 55: 2 FIRM, 2 SOFT.

**Data fixes for the lead:** No CSV change required for the FIRMs. For the organizer SOFT, add the following `items.csv` row, leaving unused fields empty.

| Field | Value |
|---|---|
| item_id | s03-P55-3 |
| stretch, unit, day | 3, 3.4, 55 |
| check, n | practice, 3 |
| code, part | D2.Geo.8.6-8, access |
| practice, judged | Practice, teacher |
| stem | Compare the dated result with your prediction. Explain a possible effect on travel or homes. What remains uncertain? Choose a next step and explain why. |
| answer, steps | Give a dated comparison, a plausible access effect, an evidence limit and a justified next step. Accept missing evidence identified honestly. |
| samples | Our display reached the school audience. Better access could shorten journeys, but we have no service evidence. Continue observing before claiming improvement. \| Sharing proves everyone's water supply improved. |
| skill | ss6-mena-settlement |

**For the layer above:** none.

**Checked / not checked:**

- Both verbose `dayshape.py report` commands passed. The course shape specifies `sources`, Together with `Show: mark the page`, and at least 13 minutes On your own.
- The filtered `lesson.py check` stopped because the sandbox had no writable temporary directory. The fallback `frame.py check` returned zero failures.
- Direct nonprinting lesson checks returned zero failures for day 55 and all five pieces. Two informational notes concern the unwritten day 56. Printed fit remains unchecked.
- Classroom minutes total 5 + 10 + 20 + 6 + 9 = 50. Warm-up reserves two minutes for records. Together includes an observable response and teacher action. On your own provides a ten-minute repair with an individual retry and ten further quiet minutes. Fifteen simultaneous partner exchanges take 90 seconds, leaving 270 seconds for the question, ballot, possible runoff and recording. Home minutes total 39.
- Checked the original and alternate exit cases, independent application, H and O error records, private feedback, missing-record fallback and handoffs from days 36, 38 and 54. Day 56 was checked against its section plan because its lesson file is absent.
- The supplied cases are explicitly invented. No outside factual source was needed. Actual local observations and classroom timings remain unverified. Error forecasts are identified as memory-based in the plan.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-i:55": {"courses/world-geography-and-ancient-civilizations-i/u03-4/d055.md": "36648c2e205218da"}} -->
