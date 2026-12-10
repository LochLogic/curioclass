STATUS: FAIL
Line: unit health-grades-k-to-2 4

I read “Helpers and choices” in full, including its rendered facts, against the course frame, scope, day rows, progression and health requirements. All six day-list rows matched. The read found nine hard faults. Seven were fixable in s04.md. The rendered plan still assigns the response minutes to the assessment items and identifies a retrieved skill as owned here. Locations below refer to the text as first read, with generated lines identified separately.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:59 | FIRM | Safety key | Item 6 asks for a waiting place and a path. A route through smoke to the fountain earns credit under the endpoint-only key. | Start Lou in clear air. Have the child trace a route and score it from start to finish. The two samples reach the same fountain by different paths. |
| s04.md:41 (rendered line 68) | FIRM | Generated timing | Field 5 directs the teacher to fit the items into five minutes. The day 24 ledger reserves the **last** five minutes for response. | In the shared generator, treat this duration as response. Print “30 minutes total, including the last five minutes for response.” |
| s04.md:8 (rendered lines 21 and 72) | FIRM | Generated ownership | Field 2 includes `k-meh-feeling-words` under “Progression skills owned.” Field 5 flags its NHES.S4.2.1 as owned without a Unit 4 assessment. Unit 3 owns both. Day 20 retrieves the skill and gives feedback. | Derive unit ownership from the unit's frame row. Show the skill and code as earlier practice and omit the code from Unit 4's assessment-gap list. |
| s04.md:57 | FIRM | Missing assessment evidence | Both wrong endings handle the pill and cleaner. A child can identify the keyed ending solely by leaving the objects alone, even if they believe telling is unnecessary. | Offer three endings covering both parts: carry and tell, leave and walk away, or leave and tell. Record omitted telling separately from handling the objects. |
| s04.md:16 and 102 | FIRM | Missing hands-on practice | The progression has children practice fitting and buckling. The teacher models both, but the timed pupil turn covers only the buckle. | Give each child a fit-and-buckle turn on a doll whose head fits the helmet, with an option to direct the teacher. Budget handovers with the turns. |
| s04.md:17 | FIRM | Missing rehearsal | Pairs turn the cards over and sort objects. They can finish by sorting on sight without noticing the choice moment or recognizing a helper by an action, the two steps they must use unaided at the fair. | Within the sort, one partner stops the story at the choice, the other identifies a helper by a sign, and they reverse roles on another case. |
| s04.md:29 | FIRM | Short-year sequence | Folding day 20 moves the ask but leaves the named I-statement retrieval and first of the two private self-checks on the removed day. | Move the retrieval and card-supported ask into day 21's opening and the first self-check into its close. Keep day 23's rehearsal and second self-check. |
| s04.md:94 and 96 | FIRM | Response allocation | Scanning 30 strips at eight seconds uses all four minutes assigned to collection and tally. Counting the “most frequently missed” step can also send a larger partly group ahead of the step most often marked not yet. | Reserve one minute for collection and four for tally. Count each child once per skill step using the scoring guide. Rehearse the step with the most not-yet marks. |
| s04.md:71 | FIRM | Exit key | The day 21 key accepts “before I run through.” This locates the moment but omits the safety reason required at the end of an Understanding day. | Keep the thought bubble and require the child to connect the pause to the road hazard. The sample about the ball's color still misses. |
| s04.md:56 | SOFT | Picture cue | For the child passenger, the seat in the scene can be matched to the seat in the bank by outline alone. | When illustrating, show the same harness seat with the straps fastened and loose so the fastening carries the evidence. |
| s04.md:118 | SOFT | Health wording | “Smoke and vapor from a vape” can be heard as attributing both to the vape. | Say “Cigarette smoke and the cloud from a vape can hurt lungs.” Call the cloud an aerosol in the teacher note. |
| s04.md:118 | SOFT | Source currency | The 2022 estimate matches the cited source and the scope. A newer directly comparable national estimate is available for the teacher background. | At the expert read, retain the scope's dated reference and add the 2023 estimate of 19.5% for current use of any tobacco product among US adults. Keep figures off the children's cards. [CDC survey report, 2025](https://www.cdc.gov/mmwr/volumes/74/wr/mm7407a3.htm) |

Counts: 9 FIRM, 3 SOFT.

For the layer above: Correct the shared unit-facts generator in `scripts/unit_skeleton.py` at the timing, skill-ownership and assessment-gap lines (2026, 1815 and 2090). For this unit, render five as the response minutes and list the five skills and two owned indicators in frame.md's Unit 4 row. Keep the day 20 I-statement under retrieval. The existing frame, scope, progression and day rows supply these facts.

For the layers below: none.

Checked:

- Compared all six displayed day-list columns word for word with days.csv. Checked section 4.1, days 19 to 24, kinds, skills, codes, assess and retrieval columns, and the materials and safety controls in the notes.
- Traced the five owned progression rows, the Unit 3 retrieval and their one-hop handoffs. Checked the SEL timing, day 27 sampling, day 28 response, and the short-year and Unit 5 leave-out paths.
- Checked each named NHES indicator and HECAT outcome, objectives, modeling, rehearsal, feedback, card withdrawal, exits, teacher-judged items, sample answers and error letters. The frame and scope place the I-statement judgment on days 17 and 18.
- Checked private and character-based participation, pictured hazards, doll-only helmet handling, neutral body and family language, bilingual home practice, both family-notice schedules, the supervised alternative and disclosure steps. No course DEFAULTS.md was present.
- Checked the decision facts and dates against the cited sources. The 2022 survey supports 19.8%, and the HECAT tobacco module distinguishes smoke and aerosol. The scope's car-seat and Poison Help browser checks remain listed for the lead. [CDC adult survey summary](https://www.cdc.gov/tobacco/php/data-statistics/adult-data-cigarettes/index.html) and [HECAT tobacco module, page 3](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_t.pdf#page=3)
- Checked both schedules for 30 children. Day 22 allows 3 + 4 + 18 + 4 + 1 = 30 minutes, including 36 seconds per helmet turn. Day 24 allows 2 + 7 + 1 + 11 + 4 + 5 = 30 minutes. After-class marking is 30 × 45 seconds = 22.5 minutes. These are planning estimates.
- The course checker printed `PASS docs/courses/health-grades-k-to-2/s04.md` and no Unit 4 section-file lines. Rendering the plan separately reproduced both outstanding faults.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, item 6 now scores the whole route away from smoke.
2. Field 5, item 4 checks leaving and telling. Field 6 records the missed telling step under K.
3. Fields 2 and 8 give each child a doll-based helmet-fitting and buckling turn.
4. Field 2 uses the decision card on day 21 and rehearses both owned steps without cards on day 23.
5. Field 3 places both the retrieval and the first self-check on the short-year path.
6. Fields 5 and 7 define each step's judgment and budget collection, tally and response separately.
7. Field 5's day 21 exit now requires a safety reason at the moment the child can pause.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:health-grades-k-to-2:4": {"docs/courses/health-grades-k-to-2/s04.md": "4f9d1e7d942da900"}} -->
