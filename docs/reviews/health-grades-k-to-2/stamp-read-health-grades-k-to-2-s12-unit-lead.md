STATUS: PASS
Line: unit health-grades-k-to-2 12

Lead read of Staying well (days 57 to 61), done after three contributor FAIL reads. I read s12.md in full with its facts from data, plus the frame row and seams, the scope section and shorter path, the five days.csv rows, the four owned progression rows and one hop each way, and the health STANDARD, lens and APPROACH. The contributors' unit-plan FIRMs (day 57 exit key, step 3 effect in the day 60 retrieval, both shorter paths) are fixed and still hold. The plan's own prose is sound: five day rows match days.csv word for word, the decision card is taught, rehearsed and withdrawn before day 61, all seven items are taught first and have look-fors and two samples, and both the teaching days and day 61 fit 30 minutes. Three FIRMs remain. None can be fixed in s12.md: two come from the facts renderer (scripts/unit_skeleton.py) and one is a conflict between days.csv and the scope. The read stays FAIL until the layer above changes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md rendered field 5 "Time" (scripts/unit_skeleton.py:2026) | FIRM | Check timing | The renderer says "The note budgets its own minutes (five minutes): fit the items to those." The day 61 note gives those five minutes to response. Following that line leaves 0 minutes for seven items. Field 7 needs 2 + 4 + 18 + 1 = 25 minutes before the 5-minute response. | Layer above: when a MINS match is in a "Response:" clause, render "30 minutes in all; the last five minutes are for response, so the items have 25." |
| s12.md rendered field 2, ~NHES.S1.2.1, ~NHES.S1.2.3, ~NHES.S7.2.2 (scripts/unit_skeleton.py:1770-1772) | FIRM | Indicator ownership | The renderer prints "(begun here; the full expectation is owned and assessed later)". The frame row (frame.md:254) says that grade 1 unit 6 owns all three. Field 2 prose (s12.md:19) says the same, so the rendered plan contradicts itself. | Layer above: when the frame names an earlier owner for a ~ code, render "(practiced here; owned and assessed in grade 1 unit 6)". |
| days.csv day 59 note vs scope-and-sequence.md:137 | FIRM | Dental sentence | days.csv keeps the dentist sentence "if the HECAT PHW read lists it". The HECAT PHW PreK-2 expectations (fetched 2026-12-10) name brushing and flossing (PHW1.2.1) but no dental checkup, so the condition fails. The scope says "Candidate settled: dental checkups kept". The plan follows the scope (s12.md:14), so it breaks the days.csv condition. It cannot satisfy both. | Layer above: in the day 59 note, replace "Candidate kept (0 days added): one sentence that dentists give checkups too, if the HECAT PHW read lists it." with "Candidate kept (0 days added): one sentence that dentists give checkups too (scope settles it; HBO11 checkups)." Then refresh the copied day list in s12.md. |
| s12.md:107 | SOFT | Source line | It said only "HECAT PHW-3 lists tooth care", which leaves the unmet condition unclear. | Fixed: it now says the sentence is kept because the scope settles it, and that HECAT's PreK-2 list names brushing and flossing but no dental checkup, with HBO11 covering checkups in general. |
| s12.md:65 | SOFT | Day 59 exit | "Planned visit" cues the decision to go. | Ask "Lee feels well. When might a visit with a grown-up still be useful?" |
| s12.md:57 | SOFT | Valuing item | Item 4 (germs from a shared stamp before snack) gives item 7 its likely reason. | In a later revision, give Bea a different decision that a unit fact can support. |
| s12.md:41-43 | SOFT | Double fold | When days 58 and 59 both fold, day 57 carries retrieval, the germ route, staying home, two care cases and the self-check, and the staying-home part gets no stated minutes. | State minutes for the staying-home question, for example 2 of the 7 modeling minutes. |
| s12.md:105 | SOFT | Source fit | The pediatrics link is the immunization schedule page, not a page about how vaccines work. The CDC page does support the fact. | Point to the association's page on how vaccines work, or drop the link. |
| frame.md:287 | SOFT | PE timing label | "Needed by" says Week 1, but the snack day is day 60, week 4. Both come before PE week 13. | Layer above, advisory: "Health day 60, week 4, before PE week 13." |

Counts: 3 FIRM, 5 SOFT (plus 1 SOFT fixed).

For the layer above:
1. scripts/unit_skeleton.py, field 5 Time line: when the named minutes are the day note's response minutes, render "30 minutes in all; the last five minutes are for response, so the items have 25." Do not say "fit the items to those".
2. scripts/unit_skeleton.py, field 2: for a ~ code the frame names as owned in an earlier unit (here NHES.S1.2.1, NHES.S1.2.3, NHES.S7.2.2, owned in grade 1 unit 6), render "(practiced here; owned and assessed in grade 1 unit 6)", not "begun here; ... owned and assessed later".
3. days.csv day 59 note: replace the conditional dental sentence with the wording in the table above. Change the frame.md:254 candidate cell to match ("dental checkups kept as one sentence on day 59, 0 days").
4. Advisory: frame.md:287 "Needed by" becomes "Health day 60, week 4, before PE week 13."

For the layers below: none.

Checked:
- Contributor reports (three) and their FIRMs: the unit-plan fixes hold; the three open items above are the ones they left open.
- All five day-list rows match days.csv exactly (checked with a script). Section 12.1 owns days 57 to 61 and all seven items. Retrieval is on days 57, 58 and 60, matching the scope. Self-checks are on days 58 and 60. The card is face down for the last rehearsal on day 60.
- Shorter path: the day 58 fold follows scope-and-sequence.md:268. The day 59 fold is allowed by "second-to-last teaching day of unit 12".
- Seams: days 62, 67, 68 and 83 in grade 2, and PE unit 18 weeks 13 to 16. Grade 1 handoffs (units 6 and 8) and the grade 3 hands-on rows match health.csv.
- Codes NHES.S1.2.1, .3, .5, .7, S5.2.4, S7.2.2 and HECAT PHW HBO1, 2, 5, 11 and FN HBO1, 3 match the standards files and the frame.
- Time: teaching days 5 + 7 + 10 + 5 + 3 = 30. Day 61 is 2 + 4 + 18 + 1 + 5 = 30, and scanning 30 slips at 15 seconds takes 7.5 of the 18 minutes. Marking is 60 minutes after class.
- APPROACH fields: three objectives, decision steps written out, dated facts with sources, scenarios, facts-in-use items, valuing scored on the reason, teacher marking, tools that collect no health data, and the bilingual home task with a school-adult option.
- Safety: food only in pictures, no ranking or weight talk, no own-visit questions, vaccine kept to a plain fact, and disclosure handled by the school's procedure.
- unitplan.py check: PASS on s12.md; no u12 lines.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked: none (all three need the renderer or days.csv). One SOFT clarified at s12.md:107.
unitplan.py check: 0 failures on s12.md. Result after fixes: FAIL (3 FIRM open in the layer above).

After the lead: the days.csv day 59 FIRM is fixed upward (dentist sentence settled by the scope, HBO11; frame candidate cell matches; stamp-read-health-grades-k-to-2-above-fixpass.md) and the Day list is refreshed. The two generated-view FIRMs are fixed in scripts/unit_skeleton.py (response minutes; ~ ownership now follows days.csv: these codes also stand unmarked on unit 12's own days, so the view says they are owned here). Result: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:health-grades-k-to-2:12": {"docs/courses/health-grades-k-to-2/s12.md": "8ebaedde2b095da2"}} -->
