STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 111-115

I read days 111 through 115 in order, including their headers, teacher and student pages, home alternatives, repeated and shortened paths, referenced pieces and question rows. The five days carry their intended assessment cases and the planned repair sequence. Day 115 has a blocking timing fault when more than a third of the class mismatches the returned cues. The deferred-rewrite fault affecting days 113 and 114 is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d115.md:20,43,47 | FIRM | timing | The large-miss branch gives 15 seconds to model matching and 15 seconds to scan again. The section plan at line 87 requires one second per simple held signal unless a row scan is specified. No row scan is specified here. With 30 children the repeat needs 15 + 30 × 1 = 45 seconds, exceeding the 30-second allowance by 15 seconds. At the initial inspection rate of three seconds per match, even the smallest large group of 11 needs 15 + 11 × 3 = 48 seconds. The fair block already uses 30 + 30 + 2 × (90 + 120) + 120 = 600 seconds. The short path removes a separate repeat and leaves this same deficit. | Keep the individual initial inspections. For more than a third mismatched, model for 15 seconds, then have everyone hold the matching symbols together. Specify five rows of six, scanned for one simple match at three seconds per row. This makes 15 + 5 × 3 = 30 seconds. Retain the individual three-second rechecks for ten or fewer misses. Mirror the branch in u11-3.md:163. |
| d111.md:19,60-62 | SOFT | content | The print direction says “Repeat the the two new players scene at box one.” The body introduces Liv and Mo while the ribbon group is occupied with two 30-second repairs. The repeated scene therefore matters to that group. | Replace the duplicated wording with “At the start of box one, repeat the Liv and Mo scene for the returning ribbon group.” Put that direction beside the box-one prompt as well. |
| d112.md:19,68 | SOFT | content | The classroom exit says the puppet “plays first,” while the model starts both players together. The home version at line 83 already identifies the puppet by position without introducing a play order. | Use the same simultaneous-play wording as the revised Story X112 note. This is the day application of the section wording recommendation. |
| d113.md:34-40 | SOFT | engine | The opening asks when the listener can reply, but its full 45 + 15 seconds are allocated to drawing completion and calm. The visible response falls in Together, where the waiting signal also serves as the start of Bea's learned move. The retrieval is present across the two parts, but its location is easy to miss. | Say explicitly that everyone holds the answer to the opening question until Bea finishes in Together, when the teacher checks both the timing and the learned move. Keep the 15 + 90 + 15-second Together sequence. |
| d114.md:43 | SOFT | content | The waiting task asks children to sort 18 loose pictures by size without specifying which size to compare. The supplied picture-word sheet has equal-sized frames, with differently sized marks inside them. | Say “Sort by the size of the picture inside each frame. Put the blank frames aside.” Preserve the outline and pattern work and the two-minute pause for called children. |
| d115.md:18,21; days.csv:116 | SOFT | mechanical | Story X115i appears twice in the materials and dependency lists. The same item is duplicated in the CSV's `shows` and `exit` cells. There is one waiting item in `items.csv:575` and one in `handbacks.csv:116`. The teaching instructions still assign it once, so this does not create a second scored attempt. | Remove the second occurrence of Story X115i and its path from the header and the repeated X115i entries from all four affected CSV cells. Keep the separate greeting and waiting attempts for children who missed both. |
| d115.md:76-82 | SOFT | handoff | The home route describes keeping the check and note but does not explicitly have the child mark the self-check, choose a practice step or offer the private circles activity promised in u11-3.md:219 and s11.md:104. | In the five-minute close, reserve the final minute to read My next try, mark independent steps, circle one practice step and offer the note's real or invented circles activity. Keep the work private. |

Counts: 1 FIRM, 6 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 111 | 0 | 1 |
| 112 | 0 | 1 |
| 113 | 0 | 1 |
| 114 | 0 | 1 |
| 115 | 1 | 2 |

Data fixes for the lead:
- `days.csv:116`, day 115, remove the second `Story X115i` from `supplies`, the second `s11-X115i` from `shows` and `exit`, and the second `courses/social-and-emotional-learning-grades-k-to-2/u11-3/viewx115i.md` from `leans_on`.
- No scored stem, keyed response or error-letter changes are required. The Story X112 note changes are listed in the section report.

For the layer above: none. The day 115 timing fix fits the existing allocation. The controlling course shape gives Respond four independent minutes for this grade. The section's deferred whole-class rewrite needs the correction already counted above.

Checked / not checked:
- **Mechanical checks.** Both requested day-shape reports ran. Neither named days 111-115 or section 11.3. The frame check returned zero failures. The filtered `lesson.py check` stopped on `FileNotFoundError: No usable temporary directory found`. I separately ran its read-only `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` functions on the assigned files. They produced no FAIL findings. Their notes concerned plan-number matching, the separate Respond day and the unwritten day 116. Browser-dependent page and slip fit remain unverified.
- **Data and reading load.** Checked all columns of the five day rows, their 49 distinct referenced item rows, corresponding wrong-answer rows and the named dependencies. All five headers reproduce the recorded supplies, safety and dependencies, including the duplicate noted above. The student-page counts with substituted question stems were 41, 37, 57, 51 and 21 words respectively. The pages require the adult to read or sign the additional prompts and picture notes. No independent reading beyond the 60-word limit was required.
- **Day 111.** Retrieval uses the Ampe comparison at lines 36-38. The flag signal at line 48 has a 30-second scan and 20-second correction. Independent work at lines 58-62 names the ribbon group and both repairs. The block totals 5 + 3 + 5 + 2 + 3 + 2 = 20 minutes. Removing the repeated exchange gives 18. The omission bridge totals 5 + 5 + 9 + 1 = 20, with its shorter route saving 60 + 3 × 20 = 120 seconds. The regular exit takes 15 + 60 + 45 = 120 seconds.
- **Day 112.** Retrieval and the invitation repair appear at lines 36-40. Lines 44-48 teach the hand outcomes and check every child's tie response, with a replay. The independent music-club work at lines 60-64 names the crayon group. The parts total 20 minutes, or 18 with the optional round removed. The exit takes 20 + 80 + 20 = 120 seconds.
- **Day 113.** The listening retrieval, individual Bea check and folded game feedback are at lines 36-40. The tower uses 5 + 15 + 10 + 30 + 45 + 2 × 90 + 15 = 300 seconds. Each puppet group uses 15 + 45 + 3 × 16 + 12 = 120 seconds, giving nine pairs in six minutes. The ordinary advice route uses 20 + 70 + 15 + 60 + 45 + 30 = 240 seconds. The day totals 20 minutes or 18 without passing practice. The deferred rewrite is counted in the section report.
- **Day 114.** The Check engine permits collection as the ending evidence. The two puppet rounds use 2 × 120 = 240 seconds. Six panels use 6 × (30 + 75 + 15) = 720 seconds. Setup and collection add 240 seconds. The day totals 20 minutes and preserves every assessment part. Marking is 30 × 2 = 60 minutes across two evenings as the unit requires.
- **Day 115.** The listening retrieval, matched returns, two fair stories, four-minute individual retry and private close are present. The ordinary schedule is 1 + 2 + 10 + 2 + 4 + 1 = 20 minutes, or 18 without the repeat. The large-mismatch branch is the exception above. The private display exchange and additional B attempt have separate appointments. First-response marking is 30 × 20 seconds = 10 minutes, with up to ten additional minutes for separate waiting slips.
- **Hand-offs.** The day 110 ribbon return and both repair contrasts agree with d110.md:94-96 and `handbacks.csv:111`. Crayon questions return on 112, game drawings on 113, and the assessment returns on 115. Day 116 has a one-minute recorded handback in `handbacks.csv:116`. Its day file is not written, so the receiving instructions could not be verified. That is an open dependency, not a failed existing page.
- **Safety and access.** Checked seated play, no touching, optional direction cards, low-block storage, adult-voiced exclusion and distress, private responses, disclosure instructions, the bilingual family note and its omission notice. No child is required to report personal family circumstances or conduct. No classroom trial, independent translation read or rendered-art review was performed.

**Individual question and answer-exposure check**

| Item | Where the required skill was taught | Where the answer was checked |
|---|---|---|
| X111 | d111.md:46-56, inviting and trying a different tower arrangement | Lines 60-66, the practice frames, games, clubs and viewx111. The crayon question is new, and a completed invitation is absent. |
| X112 | d112.md:44-52, distinguishing a tie from a win and taking the winner's role | Lines 64-68, hands and viewx112. The practice cards are hidden. The puppet views end at the winning hand. |
| ET | d111.md:46-56 and d112.md:38-40, asking before using another idea | d113.md:46-52, viewet and the hidden practice cues. Neither layout supplies the partner's suggestion or the resulting trial. |
| E3a | d108.md:44-54 and d110.md:39-41, regret and useful repair | d113.md:54-58, viewe3a and the mixed communication symbols. The smear is shown without a completed repair. |
| EF | d111.md:44,52,62 and d112.md:54,62-64, locating a barrier and opening a turn | d113.md:60-64 and viewef. The attendance condition is supplied, and the replacement is composed privately before discussion. |
| E3b | d108.md:44-54 and d110.md:39-41 | d114.md:41-45 and viewe3b. The folded kite is a separate accident. The puppy example is kept away. |
| E1 | d105.md:38-44, linking several memberships to one character | d114.md:49-51,101-103 and viewe1. The child extracts memberships from the scene into empty circles. No completed organizer is present. |
| E2 | d105.md:46-58, fitting greeting and movement to a place | d114.md:52,105-107 and viewe2. The kitten supplies the situational clue, with no greeting or waiting response shown. |
| E4 | d108.md:48-54 and d110.md:45-53, admitting an action and naming a cost of telling | d114.md:53,109-111 and viewe4. The definition of cost does not supply Sam's particular consequence. |
| E5 | d111.md:42,52,60-62, following each demonstrated move to the other learner | d114.md:55,115-117 and viewe5. Original contributions are given, and the learner spaces are empty. |
| E6 | d111.md:44,52 and d112.md:54,62-64 | d114.md:57,119-121 and viewe6. The child must connect the knowledge condition to Uma and supply a replacement rule. |
| E7 | d111.md:46-56 and d113.md:50-56, changing an original design in response to a suggestion | d114.md:59,123-125 and viewe7. Niko's suggestion is the required input. The wider drawing is absent. |
| X115a | d105.md:40-44 and d115.md:51 | viewx115a and d115.md:56,82. The child selects the two affiliations from three activities. |
| X115b | d105.md:48-54 and d115.md:51 | viewx115b and the home prompt. The doll scene gives no greeting. |
| X115i | d105.md:46-54 and d115.md:51 | viewx115i and the home prompt. The sleeping cat is shown without a completed waiting action. |
| X115c | d108.md:46,54 and d115.md:52 | viewx115c and the home prompt. The erased score is shown without the repair. |
| X115d | d108.md:48-54 and d115.md:52 | viewx115d and the home prompt. The reminder to include a cost does not name the consequence. |
| X115e | d111.md:42,52,60-62 and d115.md:53 | viewx115e and the home prompt. Each friend's contribution is given, leaving the new learning to the child. |
| X115f | d112.md:44-52 and d115.md:53 | viewx115f and the home prompt. The pictured scissors win stops before the required action. |
| X115g | d111.md:44,52 and d115.md:54 | viewx115g and the home prompt. The ticket colors establish the barrier without supplying a changed rule. |
| X115h | d111.md:46-56, d113.md:50-52 and d115.md:54 | viewx115h, opener.md:20-24 and the home prompt. The arrangement is supplied, while the actual invitation and partner-dependent change remain open. |

The nine second-chance prompts in d115.md:96 and `items.csv:576-584` follow the same taught steps on fresh cases. The rugs at `items.csv:586` are explicitly unscored. I found no scored key rejecting a valid equivalent response and no completed answer to the same scored question exposed in the assigned materials. The anticipated misconceptions are from memory as labeled in the plans.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:111": {"courses/social-and-emotional-learning-grades-k-to-2/u11-3/d111.md": "383a96bb2ca36a44"}, "day:social-and-emotional-learning-grades-k-to-2:112": {"courses/social-and-emotional-learning-grades-k-to-2/u11-3/d112.md": "46188392c2bd50f7"}, "day:social-and-emotional-learning-grades-k-to-2:113": {"courses/social-and-emotional-learning-grades-k-to-2/u11-3/d113.md": "c9f592602c71dbc9"}, "day:social-and-emotional-learning-grades-k-to-2:114": {"courses/social-and-emotional-learning-grades-k-to-2/u11-3/d114.md": "9177d65686bf6799"}, "day:social-and-emotional-learning-grades-k-to-2:115": {"courses/social-and-emotional-learning-grades-k-to-2/u11-3/d115.md": "1de1c42c904b6c0f"}} -->
