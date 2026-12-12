STATUS: FAIL
Line: unit health-grades-9-to-12 18

Read docs/courses/health-grades-9-to-12/s18.md in full with its data facts. I checked it against the frame's unit 18 row, the frame lines on doing indicators (S8.12.2, S8.12.5) and the product rule, the end-of-course check (S8.12.3 sampled, the delivery record carried), the scope's unit 18 section and Shorter path (grades 10 to 12 readiness on days 64 and 68), days.csv days 64 to 70, the progression rows g9-v-advocacy-adjust, g9-t-advocacy-levels-assess and their grade 8 assumes rows, the approach, lens and UNIT-PLAN.md. Days, kinds, codes, outcomes (V.HBO3, V.HBO7, T.HBO3, T.HBO4), the retrieval on day 65, self-check 1 on day 67, the card withdrawal before day 67, the public coalition case with source and date, and the check minutes (3+6+9+5+9+8+5=45) agree with the layers above. I found two FIRMs, both now fixed. Verdict as found: FAIL. After the fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s18.md:142 | FIRM | cannot run in its minutes; contradicts days.csv | days.csv day 64's note returns unit 17's marked sheets "with a 5-minute re-try of one not-yet step on the next unit's second day" (day 66), and s17 field 7 plans that re-try for day 66. s18's day 66 already fills 45 minutes (4+7+5+24+5) and has no place for it, so 45 + 5 = 50. | In the delivery block: "(teams not delivering first do unit 17's 5-minute written re-try from their returned sheets, as days.csv day 64 places it)". Seven of the eight teams are idle during each 3-minute delivery. |
| s18.md:49 | FIRM | unit plans contradict each other | Item 1 (NHES.S8.12.2) scored "evidence and a reason". s17's P, the same ask scored on the same day, required a claim, two reasons and evidence with its source, and the meets sample gave one reason with no source. | The look-fors are now "a claim, two reasons and evidence with its source (as unit 17's P)". The meets sample was rewritten with two reasons and a sourced floor plan. |
| s18.md:14 | SOFT | source | F1 is cited "(CDC, 2021)" from a HECAT knowledge expectation (V1.12.28), a curriculum tool rather than a health source. The id was not verified. | Name a CDC or stopbullying.gov page with its date, or mark "source to check". |
| s18.md:113 | SOFT | source | The West St. Paul packet (F2: 2008 policy, Harmon Park) could not be opened here (host blocked). | Mark it "browser check" for the expert read. |
| s18.md:64 | SOFT | item gives answer away | In item 7 the correct bounded claim (rink, during meets) is stated in the stem. | Give the rule in a short excerpt and the flyer claim separately, so the student must find both boundaries. |
| s18.md:63, :65 | SOFT | code tag | Item 6 (a bystander reporting bullying) is tagged S8.12.3, and the valuing item 8 is tagged S8.12.7. Neither measures that indicator. | Tag them as facts-in-use and valuing items. |
| s18.md:63 | SOFT | names | Item 6 reuses "Lee" as a bullied student, the same name as in unit 17's check case. | Use a new name. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: days.csv day 68 sends unit 18's marked sheets back on "the next unit's second day", which is day 70 in sensitive, removable unit 19. s18 already covers students on the unit 10 extension. Optionally, the day 68 note could say "day 70, in whichever unit or extension runs". No change is required.
For the layers below: no section plan or items.csv rows exist for unit 18 yet. s19 (and the unit 10 extension) must hold unit 18's 5-minute re-try on day 70.

Checked:
- Header, day span (65 to 68), kinds and codes; the day list against days.csv (unitplan.py)
- The frame's unit 18 row: revise and two forms (day 65), delivery and levels (day 66), reach and coalition (day 67), scoring on day 68
- Doing evidence for S8.12.2 and S8.12.5: draft, written feedback and revision before the score
- Retrieval on day 65, the grades 10 to 12 readiness on day 64, and the day 68 readiness for unit 19 against the Shorter path
- Behavior outcomes and the three objectives; the speak-up-plan modeled with its steps; card withdrawal
- F1 and F2 with source and year; every check and exit item has look-fors and two samples; the valuing item is scored on the reason
- Minutes for days 65 to 68; marking time (24 + 90 = 114 after class)
- Safety: characters only, no public speaking required, bystander plans general, no substances shown, disclosure steps
- Family note in English and Spanish, sent directly to students 18 or older
- House rules: no em dashes, "Curio Class" in full

Not checked: section plans, days, items. The West St. Paul packet and the HECAT V1.12.28 id were not opened.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s18.md:142, day 66: unit 17's 5-minute re-try placed in the delivery block for teams waiting their turn.
2. s18.md:49, item 1: look-fors and meets sample aligned with s17's P (claim, two reasons, sourced evidence).
unitplan.py check: 0 failures on s18.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-9-to-12:18": {"docs/courses/health-grades-9-to-12/s18.md": "7331c20d8abc91d1"}} -->
