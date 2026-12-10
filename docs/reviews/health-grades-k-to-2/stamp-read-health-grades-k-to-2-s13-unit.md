STATUS: FAIL
Line: unit health-grades-k-to-2 13

I read Helpers and emergencies and its generated facts against the course frame, scope and sequence, day records, four grade 2 progression rows, their handoffs and the applicable standards and health guidance. The written plan passes the unit-plan checker. The contributor read fails on three conflicts that need changes outside this plan.

| File and location | FIRM or SOFT | Kind | Finding | Exact fix |
|---|---|---|---|---|
| Rendered s13.md, field 5. `scripts/unit_skeleton.py:2026` and `days.csv:67` | FIRM | Assessment time | The generated instruction tells the teacher to fit the assessment items into five minutes. The day record gives those five minutes to response. The written plan budgets 25 minutes for setup, answers, collection and a scan, plus five minutes for response. | Label the five-minute portion as response in the renderer. Show the first 25 minutes as the assessment block including its setup and collection. |
| Rendered s13.md, field 2. Frame unit rows 6, 7 and 13 | FIRM | Standard ownership | The generated lines say NHES.S3.2.2, NHES.S1.2.3 and NHES.S4.2.3 begin here and are owned later. The frame locates all three in grade 1. Unit 6 owns S1.2.3 and unit 7 owns S3.2.2 and S4.2.3. | Render these as practice of previously owned indicators using the owner grade. Keep unit 13's sole ownership of S3.2.3. |
| Scope and sequence, unit 13, and `days.csv:65` | FIRM | Conflicting directions | The scope settles both fire actions for day 64. The day record makes them conditional on the Safety module listing them. The PreK to 2 table gives a general fire-rules expectation. The two actions are supported by separate federal fire guidance. | Replace the conditional with a settled note for one day 64 fire scene covering leaving and staying out and the clothing-fire action, then regenerate the Day list. [HECAT Safety S-3](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_s.pdf#page=3), [U.S. Fire Administration guidance](https://www.usfa.fema.gov/downloads/pdf/publications/fire_safety_trailer_curriculum.pdf#page=82). |

Counts: 3 FIRM remaining, 0 SOFT.

For the layer above: Apply the day 64 change in the table. Add HECAT.S.HBO7 to the day 62 outcome note to show the helper map's link to getting help, as the progression row already does. The two rendering fixes belong to the shared unit facts. The authored plan uses the earlier owners, all 30 minutes and the settled fire scene.

For the layers below: None.

Checked:

- The Day list matches the original generated table. Retrieval covers the three marked days, and the help card is withdrawn on day 62. The day 65 card turns over before individual rehearsal.
- Day 66 has separate school and nearby helper evidence, emergency and refusal performance, facts in use and a reason-based valuing item. The rule slips receive feedback and revision on an earlier day. Day 66 uses 3 + 18 + 2 + 2 + 5 minutes. Day 68 uses 4 + 6 + 14 + 4 + 2 minutes.
- The emergency, fire, water, bike and household-hazard facts were checked in the sources listed in field 10. The 2025 adult cigarette and e-cigarette figures support the plain norm even allowing no overlap. No source remains marked browser check. Only the predicted errors are marked from memory. [National 911 Program FAQ](https://www.911.gov/calling-911/frequently-asked-questions/), [CDC adult tobacco estimates](https://www.cdc.gov/nchs/fastats/smoking.htm).
- Safety uses calm fictional scenes, a paper phone, pictured hazards and a card playing an offer. The day 62 note is in English and Spanish. `check_safety.py` passed.

Not checked: section plans, day files, item files or local school staffing. The day 61 teacher page was unavailable for checking a Tomorrow line. The runner owns the course gate.

Fixed in the written plan and rechecked: added the sudden-illness case, made the day 63 exit distinct from role rehearsal, and put the medicine and cleaner facts in separate prompts.

`unitplan.py check`: 0 failures on s13.md. The course command exits 1 on the unfinished s14.md starter. Result after fixes: FAIL on the three remaining findings above.

<!-- read-hashes {"unit:health-grades-k-to-2:13":{"docs/courses/health-grades-k-to-2/s13.md":"7613948ad1b61772"}} -->
