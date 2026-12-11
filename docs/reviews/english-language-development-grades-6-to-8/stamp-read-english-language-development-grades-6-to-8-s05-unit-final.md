STATUS: FAIL
Line: unit english-language-development-grades-6-to-8 5

Read cold: s05.md in full with its plan_facts view, against the frame (unit 5 row, seams, text map, cross-subject rows 340 and 343 to 345, grade 6 year-end check), the scope (unit 5 section, readiness table, band rules, course-level checks), days.csv rows 84 to 100, progression rows g5-la-inform, g5-si-inform, g6-la-inform, g6-si-inform, g7-la-inform, g7-si-inform, the ELD approach, lens, UNIT-PLAN fields and the WIDA words for the three codes. As found the read FAILED on one FIRM: the forecast host was named as *From Weather Map to Forecast*, "original Curio Class prose" with a "book swap opening" and "rain patch", but `g6-u3-01` in data/plans/ela-texts.csv (and the ELA grade 6 unit 3 plan) is a set of NOAA and National Weather Service explainer pages on fronts, radar, forecasts, and watches against warnings. Fixed in the unit plan. Everything else holds: the day list matches days.csv word for word, kinds (5/3/6/2/1), codes, retrieval on day 85 (g5-la-inform, g6-si-inform, e6-pronouns) and the SI review on day 86, frame withdrawal days (5 and 6 after day 86, 3 and 4 and the cloze on day 97), end-test minutes and items.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:9, 100, 148, 153 | FIRM | wrong fact / source not supported | Host `g6-u3-01` named *From Weather Map to Forecast*, a Curio Class original with a book swap opening and a rain patch; the record is National Weather Service web pages (fronts, radar, forecasts, watches and warnings). | Line 9: the forecasting explainers the ELA unit reads (`g6-u3-01`, National Weather Service pages), heading modeled on the radar page's precipitation, fronts and radar pages mapped on day 85. Line 100: "an earlier forecast page". Line 148: the record as filed, agency credit carried, headings and excerpt boundaries "source to check". Line 153: "the forecasting pages (`g6-u3-01`)". Done. |
| s05.md:43 | SOFT | time | Day 98 gives the whole interpretive item (central idea, two sections, the grouping phrase, a referent) 7 minutes; tight at levels 1 and 2, though waiting students may keep writing. | Let students not yet called continue item 1 during the 30-minute talk block. |
| s05.md:149 | SOFT | host timing | ELA opens the scripts booklet (`g6-u4-02`) on day 89 (profile `g6-u4-01` days 87 and 88); ELD takes the booklet apart on days 87 and 88. The host note asks for a preview, so it runs. | None needed; keep the preview request. |
| s05.md:21 | SOFT | wording | "All cards and strips for levels 5 and 6 are withdrawn after day 86" also takes the word cards, wider than the scope's "drop the frame". | Optional: "frames and strips". |
| s05.md:39 | SOFT | readiness | The day 86 three-minute recall sits under field 4; it is the SI review retrieval days.csv places on day 86, so it is placed, not an extra readiness check. | None. |
| s05.md:88 | SOFT | sample | Level 5 and 6 "Not yet" for item 3 says a shift mark "sits next to" a row mark; the text says only "on the same card". | "A shift mark goes on the card with a row mark." |
| s05.md:117-124 | SOFT | error reasons | Error reasons are all "from memory"; none names home-language transfer where it plausibly applies (pronoun reference, "you"). | Add a transfer note to C or G when next edited. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: section plan 5.1 and day 84 to 97 materials should use the National Weather Service pages of `g6-u3-01`, not an invented "From Weather Map to Forecast"; check any section or item file that carries that title.

Late leans:
- g6-la-inform on ela:e6-section-structure (ELA grade 6 unit 4, week 18, overlap note): (d) it stands as written; days 84 to 86 work from the forecast pages and the day 87 Language Dive teaches the heading and classifying sentence directly.

Checked:
- Day list vs days.csv (scripted compare: 17 rows, no drift); kinds, codes, school days.
- Frame row 5, scope unit 5, retrieval day 85, SI review day 86, cross-subject rows, text map seam (day 121), year-end check days 158 and 159, unit 10 days 187 and 194, unit 18 days 325 to 328.
- Withdrawal days against the scope's entry-point rule.
- Items 1 to 3: one ask each, new invented texts, referents and samples true to the texts, look-fors and two samples per level.
- Minutes: day 98 5+7+30+3=45; day 99 5+32+5+3=45 (15 x 2 = 30 inside 32); day 100 5+28+9+3=45; marking 30 x 2 = 60 a day.
- APPROACH fields 1 to 10, sensitivity (equal scripts, showing a script voluntary), family note EN/ES, host-teacher note.
- Host text records in data/plans/ela-texts.csv and ELA grade 6 days.csv.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s05.md lines 9, 100, 148 and 153: the forecast host renamed to its filed record (`g6-u3-01`, National Weather Service explainer pages), invented "book swap opening", "rain patch" and "original Curio Class prose" removed, headings marked source to check.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-6-to-8:5": {"docs/courses/english-language-development-grades-6-to-8/s05.md": "fa9ce1a80ab0bb7d"}} -->
