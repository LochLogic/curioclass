STATUS: FAIL  
Line: days health-grades-k-to-2 60-61

I read both days in full and checked their engine substance, goals, teaching, assessment evidence, materials, individual access, timing and hand-offs against the section and higher layers. Day 60 teaches the fourth decision step and removes the card as required, but explicitly directs scoring on its first teaching day. Day 61 preserves independent assessment and separates the coached rehearsal from the fresh retry. I found one blocking fault on day 60 and none on day 61.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d060.md:97 | FIRM | content | “Score pick and benefit separately” conflicts with frame.md:72 and scope-and-sequence.md:27, which prohibit a score on the day a topic is first taught. `days.csv:61` expressly introduces decision step 4 today. The same scoring direction appears in the exit key. The separate observations and instructional grouping are appropriate. | Replace the scoring sentence with “Record the pick and benefit separately for feedback only. Leave the unit score for day 61.” Retain the three observation categories, separate evidence, private cue and repair routing. Make the corresponding exit-key wording changes below. |
| d060.md:17-18,64 | SOFT | other | The independent work is to be covered in folders, but the supply and print lines do not name individual folders. The available paper can provide privacy, so the activity remains runnable. | Add “individual folders or folded scrap covers” to materials and use that same choice at line 64. |
| d060.md:83 | SOFT | other | The home version writes a fresh wording of the next-step question instead of referring to the existing practice question. LESSON-DAY.md:54-57 calls for questions to come from data. | After naming the first three steps, use `[[s12-P60-2]]` for the spoken question and keep the expectation of picking with a reason. |
| d061.md:49 | SOFT | timing | The full-period Bea directions do not specify how to divide the five slip scans between her action and reason. The short path already gives a workable split. | Specify two scans during the action and three during the reason. Keep one 45-second private hearing after the second cue and the 15-second switch. The block remains 30 + 30 + 15 + 45 + 45 + 15 = 180 seconds. |

Counts: 1 FIRM, 3 SOFT.

- Day 60: 1 FIRM, 2 SOFT.
- Day 61: 0 FIRM, 1 SOFT.

Data fixes for the lead:

- `items.csv:609`, `s12-X60a`, fields `answer` and `steps`, and `wrongs.csv:503`, field `note`. Replace “Score the pick alone.” with “Record the pick alone for feedback.”
- `items.csv:610`, `s12-X60b`, fields `answer` and `steps`, and `wrongs.csv:504`, field `note`. Replace “Do not score the choice again.” with “Record the benefit separately for feedback.”
- Keep both existing prompts, accepted responses, error letters, item IDs and the day 61 assessment criteria. Apply the existing version rule when changing the item rows.

For the layer above: The section report identifies the unit assessment wording discrepancies and the allocation clarification. The second-cue timing clarification originates in the section plan and is counted there once.

Checked / not checked:

- **Mechanical checks.** Both verbose day-shape reports returned zero off-engine findings. The frame check passed. The full lesson checker encountered the sandbox temporary-directory failure described above. Direct `lesson.check_day()` and `new_day_gates()` checks returned no failures for either day. Notes concern unwritten days 62 and 68 and the later response groups. Print fit was not verified.
- **Day 60 engine.** Lines 34-38 retrieve day 44's first three steps. Lines 48-52 provide `Show: cards`, scan all 30, model a missed pick and rescan. Lines 54-60 preserve the final unaided Bo rehearsal. Lines 62-64 provide five independent minutes and the Lee group. Lines 66-70 and 97 provide the exit, private self-check and hand-off.
- **Day 60 arithmetic.** Fifteen simultaneous pairs take 2 × 45 = 90 seconds a round. Warm-up takes 120 + 90 + 90 = 300 seconds. Teach and Together take 240 + 120. Partners takes 30 + 90 + 60 + 180 + 90 + 30 = 480 seconds. The many-miss branch replaces 180 with 60 + 90 + 30. Independent work takes 300 seconds. The exit and face check share 360 seconds. Marking takes 30 × 20 = 600 seconds.
- **Day 60 shorter paths.** The ordinary short period takes 3 + 4 + 2 + 5 + 6 = 20 minutes. With both preceding days folded, it takes 3 + 5 + 2 + 5 + 5 = 20. Eight partner minutes remain in the weekly routine. The folded story repair takes one minute followed by four independent minutes applying the contrast to Bo. Lee's additional 30 messages require ten extra marking minutes.
- **Day 61 engine.** ENGINES.md:107 exempts Check days from retrieval, instructional `Show:` and an ordinary exit requirement. Lines 35-39 establish independent response procedures. Lines 41-53 administer and collect the check. Lines 55-61 add the required response and separate retry. Line 95 carries the record and return forward.
- **Day 61 arithmetic.** The full schedule is 2 + 4 + 18 + 1 + 3 + 2 = 30 minutes. Item 1 takes 20 + 90 + 10 + 90 + 30 = 240 seconds. Each remaining block takes 45 + 5 × 15 + 45 + 15 = 180 seconds. Six blocks cover all 30 slips and six private hearings without simultaneous adult listening. The response uses 90 seconds for return and modeling and 90 for simultaneous pairs. The independent retry takes two minutes with the cue clarification above. Marking takes 30 × 2 = 60 minutes.
- **Day 61 short path.** The classroom period takes 1 + 4 + 14 + 1 = 20 minutes. Six blocks of 45 + 75 + 20 = 140 seconds cover 840 seconds. The weekly routine supplies 6 × 45 = 270 seconds of hearings, additional access time where needed, and the full five-minute response after completion.
- **Reading load.** Using `lesson.words()`, the longest day 60 combination of the displayed student page, applicable picture-piece titles, face strip and two blank slips totals 34 words. Day 61 totals 38 with the displayed student page, slip, boxes and kite picture. Both remain below 60 even adding their 15 spoken exit words. The adult assessment script is correctly recognized as a teacher key.
- **Hand-offs.** Checked `handbacks.csv:273-289`, day 59's Tomorrow, the alternate day 57 return, the private Teo cue and Lee return, and the day 68 allocation in `s13.md:113`. Days 62 and 68 are unwritten, so their eventual receiving-page execution could not be verified.
- **Safety and sources.** The fictional cases, pictured foods, adult clearance, private responses and support procedures preserve the course safeguards. The substantive health claims are supported by the linked sources in the section report. No independent classroom trial, rendered-print review or full blind key read was performed.

**Question-by-question teaching and answer exposure**

| Item | Where taught | Where checked for an exposed answer |
|---|---|---|
| X60a, Teo's pick | d060.md:42-46,52,56-60 | Lines 60-68, student page, `foods.md`, `pick.md` and blank slips. Neither offered snack is selected for Teo. |
| X60b, effect during the wait | d060.md:42-46,56 | Lines 66-70 and the same materials. Hunger is supplied as the need. Its relief must be connected to the child's choice. |
| E1a, Amira's pick | d060.md:44-46,52,56-60 | d061.md:31-43 and key-checkscript61.md:17-23. The pick is secured before the color suggestion. |
| E1b, benefit for dancing | d060.md:42-46,56-60 | key-checkscript61.md:23-25, blank slip and covered earlier work. Color supplies the distractor only. |
| E2, Dev's benefit from rest | d057.md:44-48,60 | key-checkscript61.md:29-31. The restful night is given. Its useful effect is left for the child. |
| E3, Rosa's timing for help | d059.md:42-46,56-62, or opener.md:33 on the folded path | key-checkscript61.md:35-37. The two pain moments supply the evidence for the child's message. The script supplies no decision to seek help now. |
| E4, interrupting transfer | d058.md:42-44,50-56, or opener.md:30-31 | key-checkscript61.md:41-43. The shared stamp and snack establish the route without naming the protective action. |
| E5, protecting other singers | d058.md:46,58, or opener.md:31 | key-checkscript61.md:47-49. The recording establishes a new situation. The reduced-exposure explanation is absent. |
| E6, later vaccine protection | d058.md:46,58, or opener.md:41,49 | key-checkscript61.md:53-55. The well child's objection does not supply the future protection explanation. The timeline is away. |
| E7a, Bea's proposed action | d058.md:44,50-56 and d060.md:42-46 | key-checkscript61.md:59-63. The prompt leaves the action open. The item is recorded without rating the choice. |
| E7, Bea's reason | d057.md:44-48, d058.md:42-56 and d060.md:42-46 | key-checkscript61.md:59-65. Earlier boxes are covered. The reason must support the child's own action with a unit fact. |
| X61a, Uma's pick | d060.md:44-60 and d061.md:57 | d061.md:57-61 and `kite.md`. The model has different foods and is removed before Uma's decision. |
| X61b, benefit for winding yarn | d060.md:42-46 and d061.md:57 | d061.md:57-61, blank scrap and the new yarn scene. The child applies the benefit to a different activity. |

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:health-grades-k-to-2:60": {"courses/health-grades-k-to-2/u12-1/d060.md": "bdb6f69693c85a76"}, "day:health-grades-k-to-2:61": {"courses/health-grades-k-to-2/u12-1/d061.md": "af2424363298d2f5"}} -->
