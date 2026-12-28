STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 111-115

I read all five days in order, including their headers, classroom and home directions, student pages, linked pieces and all 48 applicable item rows. I traced each of the 21 exit and assessment prompts to instruction and checked the available scenes, models and response materials for supplied answers. Two additional FIRM findings stand on the days themselves. The four originating section findings are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d113.md:19, 62-64 | FIRM | one-adult | The print line requires unfinished writers to remain out of earshot of the rewrite until private completion. The class discussion starts immediately after the 70-second draft and 15-second collection. The remaining 60 + 45 + 30 = 135 seconds are assigned to discussion, writing, testing and cleanup. One adult has no separate supervised place or time to take unfinished writers away while leading that discussion. The next day's private appointment comes after the answer has been discussed. | When any draft remains unfinished, keep all drafts covered and defer the oral rewrite. Use the remaining 135 seconds for silent, unrelated clearing and individual tower-record checks. At the existing private completion appointment, finish the drafts before feedback. Reserve a separate 135-second whole-class rewrite and test before the next check, with all advice already secured. State the receiving arrangement on day 114 and in the section schedule. |
| d112.md:76-83 | FIRM | ladder | The home lesson demonstrates two ties and then says what the winner does, without teaching how to determine a winner. The three winning relationships are in the classroom directions at line 44 and the teacher-only note in hands.md:7. Neither reaches the standalone home instructions. LESSON-DAY.md:250-255 requires the same goal for one parent and child, and day 112 requires learning and playing the game. | In the home Watch part add “Rock beats scissors. Scissors beat paper. Paper beats rock. Replay ties.” Shorten the existing tie demonstration to keep the home block within 170 words. Demonstrate one win before trading roles. |
| d111.md:19 | SOFT | other | “Repeat the the two new players scene” contains a duplicated word. The regular and bridge routes otherwise identify the intended Liv and Mo case. | Change it to “Repeat the two new players' scene at box one.” |
| d113.md:54-58 | SOFT | timing | The six pairs scheduled for rabbit tomorrow have all 360 seconds for one already-started sketch, comparison and retracing. The other nine pairs have 240 seconds outside their puppet rotation. The page gives work, but does not distinguish what a child who finishes the comparison early should check next. | Divide the existing independent work into three two-minute rounds. Finish and label the trial, compare each component to the recorded suggestion, then draw what would remain different if the trial fell. Called children omit the last extension. Keep the scored evidence unchanged. |
| d115.md:18, 21 | SOFT | mechanical | Story X115i and its file path occur twice. The same duplication appears in four cells of days.csv:116. There is one waiting item in items.csv and one matching handback entry. | Retain one occurrence in each header field and each affected CSV cell. Keep greeting and waiting as separate B retries. |

Counts: 2 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 111 | 0 | 1 |
| 112 | 1 | 0 |
| 113 | 1 | 1 |
| 114 | 0 | 0 |
| 115 | 0 | 1 |
| **Total** | **2** | **3** |

Data fixes for the lead:

- `days.csv`, `day=115`, delete the second occurrence of `Story X115i` in `supplies`, `s11-X115i` in `shows` and `exit`, and `courses/social-and-emotional-learning-grades-k-to-2/u11-3/viewx115i.md` in `leans_on`.
- `handbacks.csv`, `from_day=113`, `to_day=115`, append to `note` that unfinished advice must be completed before the deferred class rewrite, with the private advice scored once. Keep the existing return day and minutes.
- No changes to scored stems, keys, wrong answers or skill codes.

For the layer above: none. The changes can preserve the unit's tower task, independent advice, class rewrite, watched repair and six pictured panels.

Checked / not checked:

- **Mechanical checks.** Both requested day-shape reports had no in-scope finding. The full lesson check could not obtain a temporary directory. The read-only `lesson_course.py` check with printing disabled reported zero failures across days 111 to 115 and their pieces. `frame.py check` reported zero failures. The lesson notes about day 116 concern an unwritten receiving page.
- **Day 111.** The regular path totals 5 + 3 + 5 + 2 + 3 + 2 = 20 minutes. The opening uses 90 + 15 + 15 + 180 = 300 seconds. Together uses 45 + 45 + 30 + 10 + 30 + 20 = 180 seconds. Three paired exchanges and changes use 270 + 30 seconds. The repeat uses 90 + 30. Solo uses three 60-second rounds with the ribbon group identified. The exit uses 15 + 60 + 45 seconds. The shorter path removes two minutes. The bridge totals 5 + 5 + 9 + 1 = 20 minutes and loses 120 seconds on its shorter route. Its late I2 check is counted above.
- **Day 112.** The regular and shorter routes total 20 and 18 minutes. Opening uses 45 + 15 + 20 + 30 + 10 + 180 = 300 seconds. Together uses 90 + 15 + 30 + 45 = 180. Partners uses 180 + 30 + 90 = 300, with a separate 120-second repeat. Solo has three one-minute rounds and the crayon repair group. Exit uses 20 + 80 + 20 = 120 seconds. Each of the first two days allows 30 × 20 seconds = 10 minutes for marking.
- **Day 113.** The regular and shorter routes total 20 and 18 minutes. The opening and Bea check use 45 + 15 and 15 + 30 × 3 + 15 seconds. Passing practice uses 90 + 30. The tower uses 30 + 30 + 45 + 2 × 90 + 15 = 300 seconds. Three puppet cohorts use 3 × (15 + 45 + 6 × 8 + 12) = 360 seconds. The advice block uses 20 + 70 + 15 + 60 + 45 + 30 = 240 seconds. The unfinished-writer contingency is the one-adult finding above.
- **Day 114.** Setup uses 15 + 15 + 30 + 20 + 40 = 120 seconds. Two rabbit cohorts use 2 × 120 seconds. Six panels use 6 × (30 + 75 + 15) = 720 seconds. Collection and clearing use 120 seconds. Total 20 minutes. The check engine permits collection without another scored exit. Marking is explicitly 30 × 2 = 60 minutes across two evenings.
- **Day 115.** The opening uses 15 + 10 + 30 + 5 = 60 seconds. Matching uses 2 × (15 + 15 × 3) = 120. Fair stories use 30 + 30 + 2 × (90 + 2 × 90) = 600. The repeat uses 120 seconds. Retry and close use 240 and 60 seconds. Total 20 minutes, or 18 without the repeat. The individual-work deficit is counted in the section report. Each extra case has four private minutes. The second-chance schedule gives 60 + 30 + 180 + 30 = 300 seconds per case, with inspection additional.
- **Weekly path.** Shared Application totals 5 + 5 + 2 + 1.5 + 3.5 + 3 = 20 minutes. The three drafting windows each allow 10 × 6 + 10 = 70 seconds for board inspection and movement. Shared Check and Respond allocates 15 seconds for calm, 60 for Kai, 810 for panels, 15 for collection, 120 for modeling and retry, 120 for ribbon returns and 60 for closing. Total 1,200 seconds. The combined teaching session's missing solo practice is counted in the section report.

**Scored-question checks**

| Item | Where taught | Where checked for a supplied answer and result |
|---|---|---|
| X111 | d111:46-52, asking for another build and trying the suggestion | Student frames, games, clubs and viewx111. The new crayon placement question is not supplied. |
| X112 | d112:44-52, replaying ties and pointing after wins | hands, student page and viewx112. The pictures show rock against rock, then paper against rock. They stop before the required point. |
| ET | d111:46-56 and d112:38-40, inviting and testing a change | viewet, both layouts, d113:48-52 and student prompts. The island construction is new. Requests are fixed before exchange. The partner's suggestion is required evidence. |
| E3a | d108:46-54 and d110:39-53, regret and useful repair | viewe3a, puppet directions and loose symbols. The smear is shown without a completed repair. |
| EF | d111:44-52 and d112:54-64, identifying a barrier and opening a turn | viewef, advice space and d113:62-64. The attendance condition is provided, but its replacement is not. Unfinished responses need the protection identified above. |
| E3b | d108:46-54 and d110:39-53 | viewe3b, rabbit directions and private board. No completed repair appears. |
| E1 | d105:38-44 and d106:56-58, linking one person to several groups | viewe1, d114:51, 101-103 and loose symbols. Children extract memberships from the narrated activities and place them around Ty. The organizer is empty. |
| E2 | d105:46-54 and d107:46-54, adapting greeting and waiting | viewe2 and d114:52, 105-107. The startled kitten supplies the situation. No greeting or waiting action is modeled on this case. |
| E4 | d108:48-54 and d110:51-53, truth and a cost of telling | viewe4 and d114:53, 109-111. The definition of cost supplies no particular reaction or responsibility for Sam. |
| E5 | d111:42, 52, 60-62, following each move to its learner | viewe5 and d114:55, 115-117. Contributions are shown, while the two learner spaces remain empty. |
| E6 | d111:44 and d112:54-64 | viewe6 and d114:57, 119-121. The unlearned ending is the barrier. The response must explain the exclusion and devise admission. |
| E7 | d111:46-56 and d113:50-56, using a supplied suggestion | viewe7 and d114:59, 123-125. Niko's suggestion is the stimulus required by s11:67. The changed boat is absent. The key requires the change relative to the original. |
| X115a | d105:40-44 and d115:51 | fair, viewx115a and the private scrap. The new affiliations must be selected and attributed to the photographer. |
| X115b | d105:48-54 and d115:51 | fair and viewx115b. The doll-show greeting is not supplied. |
| X115c | d108:46-54 and d115:52 | fair and viewx115c. The erased score requires a new useful repair. |
| X115d | d108:48-54 and d115:52 | fair and viewx115d. The reminder to include a cost gives no particular consequence of the missed bell. |
| X115e | d111:42, 60-62 and d115:53 | fair and viewx115e. The fan demonstrations are given. The learners must be assigned independently. |
| X115f | d112:44-52 and d115:53 | hands, fair and viewx115f. The scissors win is new and the response direction is absent. |
| X115g | d111:44, d112:54-64 and d115:54 | fair and viewx115g. The ticket colors establish the condition. The replacement rule is absent. |
| X115h | d111:46-56, d113:50-52 and d115:54 | fair, viewx115h and suggestion slips. No arrangement is supplied before the live exchange. The separate timing issue is counted above. |
| X115i | d105:46-54, d107:52 and d115:51 | fair and viewx115i. The sleeping cat and visitor are given without the waiting action. |

- Checked all nine additional day 115 practice prompts against their associated errors and teaching. No wrong-answer exclusion or separate answer giveaway found.
- Checked day 110's promised ribbon return, the crayon and game returns, assessment feedback on 115, and the recorded one-minute handoff to 116. Day 116 has a course-check row but no written day page, so receipt cannot yet be verified.
- Checked seated play, noncontact alternatives, adult-only exclusion and distress, private materials, disclosure directions and the bilingual family note. The expected errors are explicitly from memory. The reading and timing judgments were not classroom-tested.
- No files changed. Browser print fit and physical classroom execution remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:111": {"courses/social-and-emotional-learning-grades-k-to-2/u11-3/d111.md": "c3f5e91dd7375746"}, "day:social-and-emotional-learning-grades-k-to-2:112": {"courses/social-and-emotional-learning-grades-k-to-2/u11-3/d112.md": "695a283d2695d643"}, "day:social-and-emotional-learning-grades-k-to-2:113": {"courses/social-and-emotional-learning-grades-k-to-2/u11-3/d113.md": "6efaac8575aae740"}, "day:social-and-emotional-learning-grades-k-to-2:114": {"courses/social-and-emotional-learning-grades-k-to-2/u11-3/d114.md": "3d007f8d6d3711a2"}, "day:social-and-emotional-learning-grades-k-to-2:115": {"courses/social-and-emotional-learning-grades-k-to-2/u11-3/d115.md": "77a4f692572511b5"}} -->
