STATUS: FAIL
Line: unit health-grades-3-to-5 2

I read the complete Unit 2 plan, including its embedded section and rendered facts, against the frame, scope and sequence, day rows, progression, standards and health planning guidance. The skill sequence and assessment dates held. The cold read found seven hard faults. Five could be fixed in the unit. The day 8 survey claim and the rendered description of an earlier assessment still conflict with their sources.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:158, frame.md:60 and :309, days.csv:9 | FIRM | Survey population | The copied day 8 goal tells third graders that most people their age do not smoke or vape. Its cited survey measured middle school students. The teaching text at s02.md:20 uses the correct population. | Change the grade 3 wording in the frame and day 8 goal to the grades 6 to 8 statement below. Then refresh the copied day row. |
| s02.md:6, rendered field 2, and s02.md:11 | FIRM | Standard ownership | The rendered facts say the full NHES.S1.5.2 expectation is owned and assessed later. The day 4 end-of-unit row already assesses the full indicator. Unit 2 practices it. | Have the shared renderer describe this tilde code as practice here and identify the earlier owner, or use timing-neutral wording. |
| s02.md:125 | FIRM | Shorter calendar | The plan put its only two-label rehearsal and first private self-check on day 7. When the shorter calendar folded that day, the scope specified one label on day 6 and moved the ad to day 8. The check still required comparison of two labels. | Save the first label, compare it with the second during the day 8 ad rehearsal, and place the self-checks on days 6 and 8. |
| s02.md:16 | FIRM | Untaught part of the day 6 goal | The day row and progression call for “foods for every day and foods for sometimes.” The teaching text gave examples of the food groups but made that distinction only for drinks on day 7. | Give one everyday food example and one sometimes food example with a reason in the day 6 breakfast case. |
| s02.md:113 and :18 | FIRM | Exit prompt and key | A child could fully explain that the medal makes vaping look like winning. The prompt asked only about that push, but the key and goal map also required a choice grounded in a vaping fact. | Rehearse giving advice from the ad and one fact. Ask for that same reasoning on the new medal poster. |
| s02.md:111 | FIRM | Exit prompt and key | The old puppet breakfast question allowed a reason about staging the play. Its key required the job of a food group. | Ask how the chosen food's group helps the character's body. Keep the food choice open. |
| s02.md:48 | FIRM | Assessment givens | Item 4's key compared grams per equal serving. The prompt gave two labels but never established the serving size for both. | State that each label gives amounts for one cup. Keep both sugar lines and the reason in the key. |
| s02.md:112 | SOFT | Day 7 exit evidence | The exit supplies the two added-sugar values directly. It shows whether a child can use the numbers, but gives little evidence of finding the right line. Item 4 checks that independently. | On a later edit, show two fresh labels with total and added sugars and keep the same recommendation prompt. |

Counts: 7 FIRM, 1 SOFT.

For the layer above:

1. In frame.md:60 and :309 and the day 8 goal in days.csv:9, replace the grade 3 prevalence claim with “In the 2025 US National Youth Tobacco Survey, most students in grades 6 to 8 said they had neither smoked cigarettes nor vaped in the past 30 days.” Use the same population and period for the plain-word norm in scope-and-sequence.md:111. The progression row g3-t-tobacco-facts already requires the actual survey ages. [FDA 2025 survey results](https://www.fda.gov/tobacco-products/youth-and-tobacco/results-annual-national-youth-tobacco-survey-nyts)
2. In the shared plan-facts rendering of field 2, give this indicator the wording “practiced here, previously assessed in unit 1 on day 4.” A shared timing-neutral alternative is “practiced in this unit.” The frame, progression and day 4 assessment data already support the authored plan.

For the layers below: none.

Checked:

- All five printed day rows matched days.csv word for word after the edits. Section 2.1 owns days 5 to 9 and all eight assessment items. Retrieval falls on days 5, 6 and 8. Day 9 is the only assessed day in the unit. Course checks on days 15 and 29 return to the skill, with response on days 16 and 30.
- Checked four owned progression rows, their three grade 2 prerequisites and four grade 4 handoffs, plus both named NHES indicators and the PHW, FN and T outcomes. The teacher models on day 5, pairs hold the card on days 6 and 7, and children work independently on days 8 and 9.
- Solved the retrievals, four embedded exits and eight end-of-unit items against their look-fors and sample answers. The day 9 goal calls for “the everyday drink from two labels with the reason.” Item 4 still requires the child to choose the relevant line and explain why drink L fits.
- Thirty children can work in 15 simultaneous pairs. A teaching day uses 5 + 10 + 7 + 3 + 5 = 30 minutes. The check uses 3 + 6 + 15 + 3 + 3 = 30 minutes. Private marking takes an estimated 30 × 2 = 60 minutes after class. One retry fits the next lesson's exit, preserving its retrieval opener.
- Checked fictional scenarios, the private alternative for flagged topics, no tasting, teacher-supplied clean containers, tobacco and food safeguards, disclosure steps, access options, and the English and Spanish home task with a school adult available.
- Confirmed the 2025 survey's 4.1% current tobacco use and 2.6% current e-cigarette use in middle school, and the 2024 table's 12.9% ever use of any tobacco product in grades 6 to 8. The unit keeps figures in teacher notes. [FDA 2025 results](https://www.fda.gov/tobacco-products/youth-and-tobacco/results-annual-national-youth-tobacco-survey-nyts) and [CDC 2024 table 1](https://www.cdc.gov/mmwr/volumes/73/wr/mm7341a2.htm)
- The USDA lesson PDF and alternate program page did not open during this read. Field 10 retains the source as “browser check” for the dated expert read. [USDA lesson 1](https://fns-prod.azureedge.us/sites/default/files/resource-files/dmp-tg-lesson1.pdf)
- The course checker printed `PASS docs/courses/health-grades-3-to-5/s02.md` on the final run. It printed no lines for separate Unit 2 section files.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. U6 now carries the label comparison and both self-checks through the shorter calendar.
2. Field 2 teaches the day 6 everyday and sometimes distinction using breakfast foods.
3. Field 2 and U3 now rehearse and ask for the same kind of fact-based advice on different vape ads.
4. U3's day 6 prompt now asks for the food-group link in its key.
5. Both item 4 labels now specify the same one-cup serving.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:health-grades-3-to-5:2": {"docs/courses/health-grades-3-to-5/s02.md": "3c90b737cb6cd2b6"}} -->
