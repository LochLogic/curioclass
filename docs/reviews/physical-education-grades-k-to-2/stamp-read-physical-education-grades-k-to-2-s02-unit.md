STATUS: FAIL
Line: unit physical-education-grades-k-to-2 2

I read the written and rendered Unit 2 plan against the PE guidance, the course frame and scope, the day ledger, the relevant progression rows and the three named indicators. The balance and movement checks fit the calendar. The low-equipment directions lost the picture used on day 16, and the rendered plan placed ownership of the conduct indicator after Unit 2. The first fault is fixed. The second remains in the shared renderer.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:13, rendered field 2 | FIRM | Indicator ownership | The generated line says the full SHAPE.S3.2.4 expectation is owned and assessed later. The frame places it in Unit 1, and the Unit 2 prose correctly describes a review. | Render “review of signals from Unit 1” for this use of the indicator. |
| s02.md:86 | FIRM | Day 16 task | The room-with-nothing directions substitute a live practice model and reserve the sketch for the knowledge check. The day 16 goal requires children to copy a picture balance card. | Draw the practice shapes on the board or scrap paper and reserve a separate drawing for day 22. |
| s02.md:35, rendered field 5 | SOFT | Timing label | The rendered phrase “three minutes” drops the unit of rotation from the ledger. | Display “two to three minutes per group of five.” |
| s02.md:57 | SOFT | Exit precision | The day 20 exit leaves open who decides when to freeze. | End the exit with “freeze in your chosen balance on the stop signal.” |

Counts: 2 FIRM, 2 SOFT.

For the layer above: The frame, scope, progression and ledger agree. In the shared facts renderer, identify SHAPE.S3.2.4 as a review when the owning unit precedes this one. Preserve “per group” when rendering the day 22 timing note.

For the layers below: none.

Checked:

- All 10 printed day rows matched days.csv word for word. Section 2.1 owns days 14 to 23 and all four items. Day 14 retrieves two Unit 1 skills and records an unscored baseline. Days 21, 22 and 23 carry the closure watch, check and response.
- Confirmed the kindergarten counting support, days 43 and 44, and the grade 1 movement, balance, rope and dance handoffs. Checked SHAPE.S1.2.4, SHAPE.S1.2.5 and SHAPE.S3.2.4 against their local entries.
- Traced first tries, picture game, changing beat, independent routine and card withdrawal. Compared each exit with practice and checked the skill, knowledge and conduct prompts, look-fors, samples, error groups and feedback.
- Day 21 allows six groups at 45 seconds each, or 4 minutes 30 seconds in a five-minute closure. Day 22 uses six groups at 2.5 minutes plus two minutes for directions and transitions, or 17 minutes of focus in 30.
- Checked soft flooring and standing alternatives, private marks, spacing, partner contact, medical and rest roles, water and weather breaks, family activity and named sources. The course checker printed no section-file findings.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:

1. Field 8 now gives a teacher without printed cards a way to run the day 16 picture game. Field 2 already states the correct ownership. Rendering it again confirmed that the generated line still contradicts it.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:2": {"docs/courses/physical-education-grades-k-to-2/s02.md": "7f75dcaf29181e49"}} -->
