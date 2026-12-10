STATUS: PASS
Line: unit health-grades-3-to-5 2

I did a lead read of unit 2, What shapes my health (days 5 to 9). I read the full plan with its rendered facts, then checked it against the frame row and norm lines, the scope section, the days.csv rows for days 4 to 10, 12 and 15, the four owned progression rows and their one-hop assumes and hands_on rows, the named NHES and HECAT lines, APPROACH.md, the health lens and UNIT-PLAN.md. I also checked the FIRMs from both earlier contributor reports. Six of the seven FIRMs in the later report had already been fixed in the plan: the shorter-calendar fold, the everyday and sometimes foods, the day 8 and day 6 exits, the item 4 serving size and the survey population, which the teaching text now names correctly. The remaining FIRM is the standards ownership wording. It sits only in the generated facts view, so it is a generator note and not a fault in the unit. The plan still had one FIRM. Its day 8 text used only the middle school survey statement and dropped the plain-word norm that the frame (frame.md:60) and the day 8 goal require. APPROACH.md, Kinds of day, allows that norm below grade 6 as long as the nearest figure is named for its own age group, and the g3-t-tobacco-facts row asks for the same. I fixed it. As found, the verdict was FAIL (1 FIRM). After the fix it is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:20 | FIRM | Contradicts days.csv day 8 goal and frame.md:60 | The day 8 goal says the children "hear the norm 'most people your age do not smoke or vape'". The plan replaced that norm with the middle school survey statement alone, so the required plain-word norm was never taught. | Done. Before the survey line, added: "On day 8 say the norm plainly, with no figure: 'Most people your age do not smoke or vape.' No national survey asks children this young (from memory, APPROACH.md), so give the nearest survey with the ages it describes:". The survey line follows unchanged. |
| s02.md, rendered line 14 | SOFT (generator note) | Generated facts view | The rendered ~NHES.S1.5.2 line says "owned and assessed in this unit on its unmarked days". Unit 1 owns it and day 4 assesses it. The authored line s02.md:11 states this correctly. | In scripts/unit_skeleton.py and plan_facts rendering, label a tilde code "practiced here; owned in unit N". Not a unit fault. |
| s02.md:49 (item 5) | SOFT | Prompt wording | The prompt asks about "Jay's plan to quit", but the scene never says Jay plans to quit. | On a later edit, use: "Jay says, 'I'll only vape on weekends, and I can stop whenever I want.' How might nicotine affect that plan?" |
| s02.md:17 | SOFT | Invented label realism | The invented fizzy drink has 8 g of sugar a cup, well below a typical sweetened soda. Children may come away thinking fizzy drinks hold less sugar than milk. | On a later edit, raise it to about 24 g total, 24 g added. The added-sugars comparison stays the same. |
| s02.md:141 (U9) | SOFT | Teacher's own views note | The assumptions note ("Foods, budgets and traditions vary...") does not name the teacher's own views. | Add a short lead-in such as "Your own food habits and views stay out of the room:". |

Counts: 1 FIRM, 4 SOFT (one of them a generator note).

For the layer above: none required. Optional: give days.csv day 8's note the same wording as the progression row g3-t-tobacco-facts, "say that the survey describes those older students", so later readers stop flagging the plain-word norm. Generator note: the field 2 tilde-code label in the facts renderer. The fix is in the table above.

For the layers below: none.

Checked:
- The day list matches days.csv word for word (the checker passes). Section 2.1 owns days 5 to 9 and all eight items. Retrievals fall on days 5, 6 and 8 and match the retrieves column. Day 9 is the only assessed day. The course checks on days 15 and 29 are named, with response on days 16 and 30.
- Skill arc: the influence check card is modeled on day 5, held by pairs on days 6 and 7, and withdrawn for solo work on day 8 and the day 9 check. Self-checks fall on days 7 and 8. The shorter-path fold is covered in U6.
- Items: each asks one new case, and the influence step items are scored separately. There is one facts-in-use item for each of the five unit facts and one valuing item scored on its reason. Every row has look-fors and two samples. No case is reused from the teaching days.
- Facts: food group jobs, the added-sugars line, nicotine, and aerosol in shared air, all named to CDC, EPA, FDA and USDA sources with dates. The survey figures (2025 and 2024 NYTS) are kept in the teacher notes and named for grades 6 to 8. There are no good or bad foods, calories or weight.
- Time: teaching days run 5+10+7+3+5 = 30 minutes with 15 pairs. The check runs 3+6+15+3+3 = 30. Marking takes 30 x 2 = 60 minutes after class. Response comes once, at the day 10 exit, and day 10 keeps its retrieval opener.
- APPROACH fields: outcomes, three objectives, the skill steps, dated facts, scenarios, the family task in English and Spanish, sensitivity flags with the private route, disclosure steps, eight English learner words with sentence frames, and access options.
- Lead pass on both contributor reports: every FIRM is now resolved or is a generator note.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s02.md:20, field 2: added the frame's plain-word norm for day 8, marked from memory, ahead of the middle school survey statement named for its own ages.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:health-grades-3-to-5:2": {"docs/courses/health-grades-3-to-5/s02.md": "640248db22ed4ac6"}} -->
