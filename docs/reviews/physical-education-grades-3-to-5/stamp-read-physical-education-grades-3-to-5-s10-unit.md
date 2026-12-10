STATUS: FAIL
Line: unit physical-education-grades-3-to-5 10

I read the full Unit 10 plan with its rendered facts against the green frame, scope and sequence, day ledger, progression and four named standards. The plan as found had the correct 11 day rows and an unfinished teaching and assessment plan. Six findings were fixed in s10.md. One remains on day 95: the stated socks-and-tape route cannot produce the rebound that the hand-dribble task requires. Finding locations below refer to the files as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/plans/physical-education-grades-3-to-5/days.csv:96 | FIRM | Equipment dependency | Day 95 retrieves g3-hand-dribble and introduces dribble then shoot. Rolled socks stay down when pushed to the floor. A teacher using the listed fallback cannot see a hand dribble. | Field 8 now distinguishes what can be seen with socks from what needs a bouncing ball. Amend the day 95 note as specified below. Open. |
| s10.md:10 | FIRM | Teaching sequence and handoffs | Fields 2 and 3 gave instructions to a writer. A teacher had no sequence for introducing moving passes before the pair routine, withdrawing the card, or connecting the work to the checks. | Use the frame's title and question, model before the first try, move from stationary to changing tasks, withdraw the card on day 97, and identify the later uses by day. Fixed. |
| s10.md:35 | FIRM | Retrieval | The four days were right, but none had a prompt or a response to a miss. | Supply the throw/catch, foot-control, key-parts and hand-dribble tasks on days 91, 92, 93 and 95, with a demonstration and retry for each. Fixed in the plan, subject to the equipment finding above. |
| s10.md:47 | FIRM | End-of-unit assessment | All four evidence rows were placeholders. The teacher could not distinguish an individual pass from a partner's missed gather, score the send or explanation, or mark conduct. | Give section 10.1 separate hand and foot trials on day 99 and the send and explanation on day 100. Score each child's actions, observe conduct in practice, and supply look-fors, examples and accommodations. Fixed. |
| s10.md:60 | FIRM | Daily evidence | None of the eight teaching days had an exit. There was no evidence between the first model and the end-of-unit assessment. | Supply eight goal-map rows with a fresh task, a differing practice shape and paired examples for the teacher. Fixed. |
| s10.md:66 | FIRM | Marking and response | The error register and response allocation were empty. The teacher had no way to schedule observations for 30 or to assign the day 101 repairs required by the ledger. | Link six observable errors to repairs, budget the two check rotations and day 101 separately, and give the private record and one-child routes. Fixed. |
| s10.md:78 | FIRM | Safe delivery and access | Fields 8 to 10 were blank. There was no procedure for a loose ball in an active lane, an accessible check, or home practice. Safety and activity sources were missing. | Specify lane spacing, direction and the stop/fetch signal, equipment and weather alternatives, injury roles and private marks. Supply the English and Spanish home activity, the sources used and the safety and access questions still to check. Fixed. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: In data/plans/physical-education-grades-3-to-5/days.csv, day 95, replace “no-equipment path: rolled socks and tape targets” with “low-equipment path: rolled socks and tape targets for catches and foot sends. For the hand dribble, rotate one soft ball that rebounds. With socks only, recall the hand action and practice a foot dribble to shoot today. Record the live hand dribble as pending and revisit it when a bouncing ball is available.” Keep the shared day list synchronized after that change.

For the layers below: none.

Checked:

- All 11 day rows matched the ledger character for character before and after the edits. Section 10.1, the day kinds, goals, progression skills, codes, four retrievals, two checks and one respond day agree. School days 182 to 202 across the band are grade 4 school days 22 to 42.
- Checked the three owned rows, four prerequisites, three receiving progression rows, the reviewed conduct code, the frame's seams and the later course-level checks. The scope names no new cross-subject dependency for this unit.
- Read the subject standard, lens, approach, shared unit fields and the repository's hard-fault and alignment rules. No band DEFAULTS.md was present. Checked the four local standards paraphrases. No named cultural game or outside activity text is used.
- Checked first attempts, baseline and growth, card withdrawal, unaided exits, teacher observations, English and Spanish family copy, adaptations, and the difference between a receiver's ready hands and a target. Checked both 35-minute assessment days on paper: day 99 allows 21 minutes for 15 pairs (84 seconds each), day 100 allows 21 for 30 individual turns (42 seconds each).
- Initial unitplan.py output for s10.md identified TODO(writer) at rendered lines 27 to 30 and 33, summarized the remaining TODO lines at 34, reported missing Spanish at 126, and reported a missing goal map. Final output: PASS docs/courses/physical-education-grades-3-to-5/s10.md. No u10 section-file line was reported.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Fields 1 to 3 now identify the unit, teach its cues in order, and place the handoffs.
2. Field 4 gives all four retrieval prompts and retries.
3. Field 5 gives both check days' items, individual look-fors and examples.
4. Field 5 gives an exit for each of the eight teaching days.
5. Fields 6 and 7 connect the marks to timed observations and day 101 repairs.
6. Fields 8 to 10 give the safety, access, supplies, family and source details. Field 8 records the equipment limit on day 95. The ledger change remains open.

unitplan.py check: 0 failures on s10.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:10": {"docs/courses/physical-education-grades-3-to-5/s10.md": "22884f8ef90d60c8"}} -->
