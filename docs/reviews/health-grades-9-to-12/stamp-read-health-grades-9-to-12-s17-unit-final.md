STATUS: FAIL
Line: unit health-grades-9-to-12 17

Read docs/courses/health-grades-9-to-12/s17.md in full with its data facts. I checked it against the frame's unit 17 row and the frame lines that name the unit (the product rule across units 17 and 18, the ELA W.8.1 lean, the speak-up-plan model), the scope's unit 17 section, the retrieval table and Shorter path, days.csv days 60 to 68, the progression rows g9-s-advocacy-issue and g8-s-advocacy-results, the health approach, lens and UNIT-PLAN.md. Day span, kinds, codes, retrievals, self-checks, card withdrawal (day 63), behavior outcomes (S.HBO8, V.HBO7), the two facts with source and date, the facts-in-use and valuing items, and the minutes (45 on each day, check 6+15+10+8+1+5=45) agree with the layers above. I found two FIRMs. Both were contradictions with s18.md, the other unit plan that scores this unit's team ask, and both are fixed. Verdict as found: FAIL. After the fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s17.md:63, :104 | FIRM | unit plans contradict each other; item owned by the wrong section | Item P (NHES.S8.12.2) is scored on day 68 in section 18.1, but s17 owned it as "section 17.1 with 18.1". Its criteria (two forms delivered) differed from s18 item 1, which scores the same ask on the same day. s17 also put 32 minutes of marking on day 68 "alongside the delivery record", while s18 counts it after class (8 teams × 3). | The owner is now "section 18.1". The row now ends "Drafted here, scored on day 68 as unit 18's item 1 (s18.md)", and "the two forms delivered" is dropped. Field 7 now reads "P is marked after day 68 with unit 18's items (s18.md field 7, 8 teams × 3 minutes)". s18 item 1 was aligned to the claim, two reasons and sourced evidence. |
| s17.md:161 | FIRM | unit plans contradict each other | The grades 10 to 12 readiness check in day 64's last ten minutes belongs to unit 18 (UNIT-PLAN field 4), but s17 wrote its own items (water break to a manager), which differ from s18 field 4's items (the shade prompts). | Replaced with: "Give unit 18's two readiness items (s18.md field 4; g8-fn-advocacy-audience, g8-pa-advocacy-practice), five minutes each; unit 18 reteaches on day 65." |
| s17.md:54, :68 | SOFT | transfer | The day 62 model (choir), exit E62 (orchestra) and check item 2 (tour guides) are all the same story shape: a peer group bullies a student, who writes a private note to the adult in charge. None of the frame's self-advocacy cases (clinic, accommodation, injury) reaches the check. | Optionally, make check item 2 an accommodation or injury request. |
| s17.md:60 | SOFT | code tag | Items 3 and 4 (facts in use) are tagged NHES.S8.12.1 and S8.12.4, although they test F1 and F2 rather than the indicator. | Tag them as facts-in-use items. |
| s17.md:18 | SOFT | supports | "Withdraw it and the sentence frames before day 63" conflicts with U9's sentence frames for English learners. | Withdraw the card only and keep the language frames. |
| s17.md:46 | SOFT | wording | The gap reteach sentence is garbled ("For the whole class above one third, otherwise alongside independent work"). | Use: "Whole class if more than a third missed, otherwise a small group during independent work." |
| s17.md:128 | SOFT | sources | The sensitivity reference names a private individual and a nonprofit site in the body. | Cite it as "a first-person student account (reference only)" with the link. |
| s17.md:68 (guide P) | SOFT | scoring | Guide P's miss (I) still checks delivery evidence, which s18 now scores under item 3 (error C). | Drop miss (I) from P or point it to s18 item 3. |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: no section plan or items.csv rows exist for unit 17 yet. When they are written, item P (S8.12.2) belongs to section 18.1 on day 68.

Checked:
- Header, day span (61 to 64), kinds and codes; the day list against days.csv (unitplan.py)
- The frame's unit 17 row, the product rule (draft day 63, revise day 65, score day 68) and the ELA W.8.1 retrieval on day 63
- Retrieval rows on days 61 and 63, and the grades 10 to 12 readiness on day 60 against the scope's Shorter path
- The 70-day fold-in of day 61 into day 63
- Behavior outcomes, the three objectives, the speak-up-plan steps and the card withdrawal on day 63
- F1 (CDC sun safety) and F2 (HHS stopbullying.gov), each with source and date
- Every check and exit item: one ask, a new case, look-fors and two samples; the valuing item is scored on the reason
- Minutes: days 61 to 64 at 45 and the 40-minute variants; the marking time
- Safety: characters only, no disclosure, bullying handled with a trusted adult, disclosure steps
- Family note in English and Spanish, sent directly to students 18 or older
- House rules: no em dashes, "Curio Class" in full

Not checked: section plans, days, items. The F1 and F2 page dates were not reopened (no web fetch).

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s17.md:63: P owned by section 18.1, pointed to s18 item 1, delivery part dropped.
2. s17.md:104: P marking moved to after day 68, as s18 field 7 counts it.
3. s17.md:161: grades 10 to 12 readiness on day 64 now gives s18 field 4's items.
(Companion edit in s18.md item 1, recorded in that unit's report.)
unitplan.py check: 0 failures on s17.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-9-to-12:17": {"docs/courses/health-grades-9-to-12/s17.md": "9ef7e3ca56da430c"}} -->
