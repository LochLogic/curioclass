STATUS: FAIL
Line: unit health-grades-k-to-2 6

I read Unit 6 in full with its generated facts, the grade 1 frame and scope, the day rows, the progression handoffs and the health planning requirements. The plan teaches the cough-and-wash routine before children use it independently and judges daily habits from school observations. The read found seven hard faults. Three could be fixed in s06.md. The screening decision, two days' outcome tags and two statements in the generated facts still require changes outside the unit plan. Line numbers below refer to the rechecked files.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:99, s06.md:114 | FIRM | Conflicting screening instructions | The scope retains a sentence about school hearing and vision checks. The day 31 row conditions it on the HECAT PreK–2 list. PHW1.2.6 and PHW1.2.7 cover noise and protection without naming school screenings. The unit follows the day row. | Change scope line 99 to “Day 31 uses the candidate time to practice protecting eyes and ears. No day is added.” |
| s06.md:127 and 128, days.csv:31 and 32 | FIRM | Behavior outcomes | Day 30 claims HBO3 for a germ lesson and omits HBO5. Day 31 teaches eye and ear protection and omits HBO3. The plan copies both rows accurately. | Give day 30 PHW outcomes 1 and 5. Give day 31 outcomes 3, 4 and 5, retaining 5 for cough rehearsal. Refresh the copied rows after the ledger changes. |
| s06.md:45, generated field 5 | FIRM | Check time | The facts view instructs the teacher to fit the items into five minutes. The day 32 row reserves those five minutes for response. The ordinary assessment schedule uses 25 minutes before response. | Have the generated field say “25 minutes for directions, check and collection. Last 5 minutes for guided practice.” Correct the interpretation of the response note at its source. |
| s06.md:8, generated field 2, frame.md:225 and 248 | FIRM | Carried model | The facts view says the frame names no model. The Unit 6 frame row names the cough-and-wash card, and day 58 retrieves it. The frame's model table omits it. | Add the cough-and-wash card to the frame's Models carried table with Unit 6 as its introduction and Unit 12 as its return. Verify that the generated unit facts display it. |
| s06.md:52 and 104 | FIRM | Shorter path | The scope permits folding day 31. The plan left the protections, second self-check and independent rehearsal on that day alone. Its only assessment schedule also required 25 minutes before response, longer than the scope's 20-minute period. | Added the day 29 and 30 placements and a 15-minute group check followed by five minutes of response, with individual access time in the school routine. |
| s06.md:59 | FIRM | Evidence for NHES.S1.2.3 | Day 32 requires “pick the germ-stopping action and say why.” The frame's Unit 6 row also says “pick the germ-stopping action and say why.” Item 4 supplied washing as the action. Item 3 required a sequence only, and item 6 could earn credit for a sun-protection reason. | Give the clean-looking hands and shared-string case with the action left open. Credit washing with a reason about germ transfer. |
| s06.md:39 and 43 | FIRM | Individual retrieval record | Partners shared an action picture. One placement could supply a pair answer, but the teacher was told to record what each child retrieved. | Collect each child's first mark, arrangement or observed point before partners compare. Leave unseen responses blank. |
| s06.md:72 | SOFT | Day 29 exit | The new-game exit samples a friendship strength. It gives little evidence about strengths for body or mind. Those are taught earlier that day. | On a later revision, vary the picture across the class so each child still gives one justified action and the set samples all three areas. |

Counts: 7 FIRM, 1 SOFT.

For the layer above: Revise the day 31 screening decision at scope line 99, correct the day 30 and 31 PHW tags, enter the returning card in the frame's model table, and correct the generated field 5 instruction as specified above. The CDC's PreK–2 list supports the proposed screening decision. [HECAT 2021, module PHW, pp. 3–4](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_phw.pdf#page=3)

For the layers below: none.

Checked:

- Section 6.1 owns days 29 to 32 and every assessment item. All four displayed day rows match days.csv word for word. Checked the daily kinds, goals, skills, codes, assessment, materials and safety notes.
- Traced four incoming kindergarten rows and three outgoing grade 2 rows. Retrieval occurs on days 29 to 31. Days 39 and 55 sample Unit 6, day 39 carries its routine record, and day 40 provides further practice.
- Checked the three NHES indicators, five PHW outcomes, knowing, valuing and doing objectives, pictured steps, teacher model, feedback, card withdrawal, self-checks, unseen scenarios, item keys, sample responses and teacher marking.
- Checked the optional private chart, safe personal strengths, bilingual home task and school-adult option, adult handling of paint and sunscreen, and separation from the removable body-safety unit. The scope sets the short paths. The health lens is present. This band has no DEFAULTS.md.
- Checked the dated fact sources for germ spread, the handwashing steps and scrub time, sun protection and hearing protection. [CDC cough hygiene, 2024](https://www.cdc.gov/hygiene/about/coughing-and-sneezing.html), [CDC handwashing, 2024](https://www.cdc.gov/clean-hands/about/), [CDC sun safety, 2026](https://www.cdc.gov/skin-cancer/sun-safety/index.html), [NIDCD hearing guidance, updated 2025](https://www.nidcd.nih.gov/health/noise-induced-hearing-loss)
- Day 30 uses six five-minute blocks. Six snack observations per school day cover 30 children in five days. Day 32 uses 3 + 4 + 6 + 5 + 4 + 3 = 25 minutes plus 5 for response. Private marking afterward is 30 × 2 = 60 minutes. The short-period check uses 3 + 2 + 4 + 3 + 3 + 5 = 20 minutes.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 4 now requires an individual retrieval response before a partner comparison.
2. Field 5 item 4 now elicits a germ-stopping choice with its reason.
3. Fields 5 and 8 now place the short-period check, protection teaching, self-checks and card withdrawal on the scope's shorter paths.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:health-grades-k-to-2:6": {"docs/courses/health-grades-k-to-2/s06.md": "01c7203f0fdba05d"}} -->
