STATUS: FAIL  
Line: days computer-science-grade-3 22-25

I read days 22 through 25 in order, including the teacher pages, student pages, home versions, shorter versions, equipment alternatives, item rows and hand-offs. All four ordinary blocks total 40 minutes and follow the explicit engine. Their exits use fresh cases. The additional Kit 21 check returned two FAIL lines arising from one shared checker defect. I count that mechanical fault once and identify the lead repair below. The teaching pages should retain their correctly scheduled retrieval. The section's printing fault is counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d022.md:12`; `d023.md:13`; `scripts/kit21.py:74-80` | FIRM | mechanical | `kit21.py check computer-science-grade-3` reports that day 18 is insufficiently old for days 22 and 23. The checker subtracts course-day numbers, giving 4 and 5. Kit 21 `voice.txt:10` requires ten **school days**. `days.csv:19,23-24` gives school days 90, 110 and 115, so the actual intervals are 20 and 25. This is one checker fault affecting two pages. | Have the lead compare the two `school_day` values in the course data and retain the existing look-backs. Add a weekly-course regression case covering these three rows. Run Kit 21 again after that change. |
| `d022.md:38` | SOFT | engine | The teacher direction to keep the label and swap the value comes immediately before the retrieval question about what stayed the same. Spoken as written, it supplies the answer to the first warm-up prompt. The independent number-or-word sort still supplies valid retrieval. | Silently replace the value. Ask `s04-P22-1` before naming the unchanged label. Explain the label after the responses. |
| `d022.md:90` | SOFT | timing | The ordinary short version gives the retry group five minutes of repair and five for F and G, leaving two for E and H. It does not explain how the two-minute reconstruction differs from the five-minute ordinary task. | Use the existing twelve minutes as five for the retry, four for F and G, and three for E and H. Drop the extra hidden-slip trials for this group. State the first and second row pairs explicitly. |
| `d023.md:43-45` | SOFT | engine | The only individually scanned graph response asks for the number of circles for two days immediately after the teacher supplies the one-circle-for-two-days key. It is a very weak test of applying the scale. The separate heading choice and new pair keep this from being a lost invariant. | After giving the key, ask for the circle count for six windy warm days on a separate example. Scan the numeral 3 and demonstrate three counter pairs after responses. Preserve the actual Weather table. |
| `d023.md:49`; `evidence.md:12-20,31-35` | SOFT | content | “Show the needed slip on Evidence” can send the teacher looking for C's actual color slip. Evidence contains E through H observations and a response line about C. The missing observation is deliberately unavailable. | Say `Put a blank slip beside C's empty cell. Have each child write or draw the observation needed on Evidence. Leave the color unknown.` |
| `d023.md:45,63,91` | SOFT | ladder | The worked graph demonstrates the scale. The boundary of a finding receives only a corrective point to the final date after students write. The home version also asks for a limit without illustrating how to find one. | On the separate four-day model, point to its last date and explain that the record cannot answer a question about a fifth day. Then cover the model. Give the parent the same brief cue before the independent weather comparison. |
| `d023.md:96` | SOFT | handoff | The short version drops the second trace and compresses Together to four minutes. Its first repair normally occurs at minute 12. The student instructions retain both batch checks, but the shortened teacher schedule leaves their new positions implicit. | Name minutes 7 to 8 for A, 8 to 12 for week one, 12 to 13 for I and 13 to 17 for week two and prediction. Preserve the final two individual writing minutes during comparison. |
| `d024.md:131-144` | SOFT | handoff | The student page places both weather repairs after Partners, although the teacher uses them at the start of the first and second independent intervals. A child following the page in order could skip the assigned desk repair. | Put `s04-P24-9` immediately before the new routes and `s04-P24-10` immediately before the silent trials. Mark each as assigned only and renumber the printed list. |
| `d025.md:59-60,89-92` | SOFT | ladder | Children see the same ten pictures twice and explain the changed path. The directions leave implicit why changing the test pictures would weaken the comparison expected on day 26. | During the final individual review have children indicate what stayed fixed and explain why easier replacement pictures could raise the score. Include the same question in the home comparison. Keep all stamp and leaf cases reserved. |

Counts: 1 FIRM, 8 SOFT

- Day 22: 1 FIRM, 2 SOFT. The shared mechanical finding is counted here.
- Day 23: 0 additional FIRM, 4 SOFT. The same mechanical finding also affects this day.
- Day 24: 0 FIRM, 1 SOFT.
- Day 25: 0 FIRM, 1 SOFT.

Data fixes for the lead: none beyond the `materials.csv:51` change in the section report. Preserve `days.csv` school-day values and the day 18 retrieval links.

For the layer above:

- Correct the school-day comparison in `scripts/kit21.py:74-80,114-124`. The current test receives a course day and a look-back day but no mapping to school days. Pass the existing course rows into the comparison. Both affected pages satisfy the written interval.
- Preserve `s04.md:43-46` retrieval tasks and the section plan's corresponding day 18 references. Changing them to unrelated earlier lessons would weaken alignment.
- Coordinate the separate fifth device turns and shared Display arrangement identified in the section report.

Checked / not checked:

- `dayshape.py shape` requires the explicit engine, a Together check, at least ten minutes of independent work in the 40-minute block, and an exit before any cleanup. The two verbose reports returned zero days or plans off their engine.
- The requested filtered `lesson.py check` stopped with `FileNotFoundError` because no writable temporary directory was available. `frame.py check` passed with zero failures. Direct read-only `lesson.check_day()` and `lesson.check_piece()` calls returned no FAIL lines. Generated page and exit-slip fit remain unverified.
- The additional Kit 21 check returned the two mechanical failures described above. Its current teacher-prose ceiling is 24 words per minute under `voice.txt:1,4`, superseding the older teacher-length default. The four counts were 938, 922, 936 and 954 against 960. Home prose was 141, 132, 133 and 134 against 170.
- Checked student reading across the pages, pieces and questions with `lesson.words()`. The directions explicitly assign read-aloud support on all four days. The independent reading remaining after the stated read-alouds does not establish a cap failure. The raw printed totals alone would overstate what children must read independently.

**Day 22**

- I1 at lines 34-38 retrieves the named box and data kinds. I2 at 46-50 gives one minute to respond, 30 × 3 seconds to inspect and 30 seconds to correct, followed by two two-minute pair turns. I3 at 52-56 gives sixteen minutes with a day 21 retry group. I4 at 62-64 and 98-102 routes the paper and both error letters to day 23.
- Ordinary minutes are 4 + 3 + 7 + 16 + 4 + 6 = 40. Short minutes are 4 + 3 + 5 + 12 + 0.75 + 4.25 + 1 = 30. The short one-screen version gives 4 + 3 + 2 + 2 + 11 + 4 + 4 = 30. The three displaced builds are separately assigned. Home totals 36 minutes.
- `s04-X22`, `items.csv:180` — lines 42-44 teach source verification and the distinction between asking and withholding. Lines 48-55 teach conflicting types, missing entries and retaining verified cells. Checked `log.md`, `evidence.md`, `stock.md`, the student page and the preceding teacher talk. The tile decisions are absent from the practice materials. The key correctly keeps both P entries and R's finish, queries both Q entries and withholds R's count.
- The day 21 return agrees with `handbacks.csv:51` and the preceding day's Tomorrow directions. A and I have distinct day 23 checks and named later attempts.

**Day 23**

- I1 at lines 37-39 retrieves four score values. I2 at 41-45 includes heading selection, an individual board mark, inspection and reteaching. I3 at 51-57 assigns eleven minutes, including the one-minute source repair and individual comparison. I4 at 65-71 and 102-104 preserves the response and the B and C hand-offs.
- Ordinary minutes are 3 + 10 + 11 + 6 + 6 + 4 = 40. Short minutes are 3 + 4 + 10 + 5 + 4 + 4 = 30. Three stations serve 15 pairs in five waves of two minutes. Each child receives 45 seconds of selection and 15 seconds for handoff. Each pair has eight minutes away from the device. Three private builds occupy 15 minutes from 7 to 22. Home totals 33 minutes.
- `s04-X23`, `items.csv:181` — lines 43-47 teach the scale and grid. Lines 53-63 teach completing the rows, comparing both groups and identifying the observation boundary. Checked Weather, Display, the returned plant work, Garden spots and the student prompts. The separate garden records yield two open dry pictures, zero open damp, and one of each for shaded. No garden answer is supplied before the exit.
- The weather table yields four windy cold days, zero windy warm, two calm cold and four calm warm. The graph and `s04-P23-6` through `s04-P23-9` agree. The return checks are represented in `handbacks.csv:52-55,68-69,78,82`.

**Day 24**

- I1 at lines 36-40 retrieves arrival and reservation rules. I2 at 48-52 gives a contrast mark, 90 seconds of inspection and 30 seconds of correction before paired work. I3 at 54-60 gives three five-minute intervals with separate B and C work. I4 at 66-68 and 105-107 routes the individual designs and D, E and J errors.
- Ordinary minutes are 4 + 3 + 7 + 15 + 4 + 7 = 40. Short minutes are 4 + 3 + 5 + 12 + 0.75 + 4.25 + 1 = 30. The short one-screen version totals 4 + 3 + 2 + 2 + 11 + 4 + 4 = 30. Home totals 31 minutes.
- `s04-X24`, `items.csv:182` — lines 44-46 teach the question, audience, ballot and pass. Lines 50-52 teach different invitation routes and response modes. Lines 58-64 teach omitted groups, anonymous return and privacy testing. Checked Garden vote, the student page, family note, prior materials and teacher talk. The calendar choice and first-finished-table comparison remain fresh. The six requested components match the key.
- The disclosure direction at line 103 carries the actions required by `health/APPROACH.md:80-83`. No real personal response, household disclosure or public explanation of a child's needs is required. The faulty name line is a repair exercise.

**Day 25**

- I1 at lines 36-40 retrieves the uneven sorter. I2 at 48-52 gives 15 seconds to answer, 30 × 3 = 90 seconds to inspect and 15 seconds to correct, followed by three minutes of simultaneous guesses and two to tally. I3 at 54-64 provides fifteen minutes and distinct ballot-repair intervals. I4 at 70-72 and 103-105 carries the work and remaining F errors forward.
- Ordinary minutes are 5 + 3 + 7 + 15 + 4 + 6 = 40. Short minutes are 5 + 3 + 2 + 2 + 1 + 5 + 4 + 4 + 0.75 + 2.25 + 1 = 30. The later repair groups use their first five minutes for one minute of verification and four of prediction and guessing. Home totals 33 minutes.
- `s04-X25`, `items.csv:183` — lines 44-46 teach classification by visible features and frequency. Lines 52-60 teach fixed tests, new examples, two tallies and a changed error. Checked Training set, Same test twice, Labels, the home directions and the exit stem. The new tile facts are supplied as evidence. The child must link the improvement to the added examples. The worked insect trial does not supply the tile explanation.
- Counted the SVG features and traced all ten tests. The mixed path changes from two insects against one spider to two insects against four spiders. The first run misses 2, 7 and 9. The second misses 4. Both `items.csv` guess sequences and the seven-to-nine result agree with `key-labels.md`.
- `handbacks.csv:56-59,70-81` assigns the ballot repairs, extra rows, persistent attempts and F follow-up. Day 26 and day 27 teaching files are not yet present. Their actual receipt cannot be verified until written. The plan and register carry the promises.

**Across the four days**

- The ordinary marking arithmetic is 30 × 15 seconds + 10 × 15 seconds = 600 seconds, or ten minutes. The additional build marking is separately identified. The private follow-up arrangements require extra supervised time outside the ordinary lesson.
- Checked the [archived lesson sequence](https://www.raspberrypi.org/curriculum/archived/key-stage-2/data-and-information-data-logging) and [resource terms](https://teachcomputing.org/terms-conditions) against the three teacher credits. Day 25 identifies original work. Individual archived-file rights remain pending. No conclusions rest on memory.
- No files were edited, created or deleted. No Git commands were run.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:computer-science-grade-3:22": {"courses/computer-science-grade-3/u04-1/d022.md": "cd6d5f22e454a854"}, "day:computer-science-grade-3:23": {"courses/computer-science-grade-3/u04-1/d023.md": "439e25372b49380c"}, "day:computer-science-grade-3:24": {"courses/computer-science-grade-3/u04-1/d024.md": "3372cb437368d38f"}, "day:computer-science-grade-3:25": {"courses/computer-science-grade-3/u04-1/d025.md": "57340ce79bd2a074"}} -->
