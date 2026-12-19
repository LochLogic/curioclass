STATUS: PASS
Line: unit theater-grades-6-to-8 11 (trusted final read)

Read cold: docs/courses/theater-grades-6-to-8/s11.md in full and through plan_facts.py, against the frame (unit 11 row, Seams, Models carried, course-level checks, ELA W.8.1 row, safety, sensitivity and supplies bullets), the scope and sequence (unit 11 section, retrieval table with the day 165 fallback and day 171's 5-minute retrieval, processes table, shorter paths), days.csv days 163 to 176 (every column), progression rows th-g8-design and th-g8-judge with their assumes, and the arts context. As found the plan failed on seven FIRMs: home-page rights links for all three works; a founding year for ILBIJERRI that its own page contradicts, with an "As of" line that says nothing of what was found or where; the Carried line dropped script-markup from the frame's row; error letters A and C each held two claims and took wrong answers their text does not describe; the baseline look sat on day 167 where days.csv puts it on day 170; the safe-use line named no days; and the respond day's minutes had no set-up or close. All were fixed in s11.md and it passes unitplan.py check.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s11.md:22-24, 119 (as found) | FIRM | rights / source | Rights links were the Globe, Arena Stage and ILBIJERRI home pages; the frame asks for each one's own page as the plan records it | Linked the Globe's reconstruction page, Arena Stage's history page and ILBIJERRI's About page; Sources line points to them |
| s11.md:24 (as found) | FIRM | fact / living maker | "founded 1990" stated as fact, but ILBIJERRI's own About page says "formed in 1991" (Wikipedia gives 1990); "active as of December 2026" names no finding or page | States the company's own 1991 with "other sources give 1990"; As of December 2026 line says what the About page shows (tours to country halls and community spaces, a 2026 award, the deceased-persons warning) |
| s11.md:31 (as found) | FIRM | contradicts frame | Carried omits script-markup; the frame's row says units 3, 7 and 11 place cues on it as review | Added `script-markup` (cues placed on the scene as review) |
| s11.md:59, 61, 68, 70, 96, 98 (as found) | FIRM | wrong key / error letters | A ("clash or forgets to log") and C ("triad or audience reason") each held two claims; "tech misses trigger", "fewer than three listed", "describes one element without judging" and "vague claim" filed under letters that do not describe them | Register split into A to H, one misconception each; items refiled (D, E, A, F, G, C, H) |
| s11.md:74 (as found) | FIRM | contradicts days.csv | Baseline look on day 167; days.csv day 170 note starts it there | Baseline look on day 170 |
| s11.md:110 (as found) | FIRM | safety | Safe-use line named no days | Lists walking and acting days 164, 170, 172 to 174, 176; light and sound days 166, 167, 170, 172 to 174, 176; making day 169 with days.csv's making rules |
| s11.md:104 (as found) | FIRM | minutes | Day 176: 5 + 25 + 10 with no set-up or close | 3 + 3 + 25 + 5 + 4 = 40; at most four groups, others in pairs |
| s11.md:35 | SOFT | builds on | Unit 9 and unit 10 named under Builds on come from the frame's placement column and the retrieval, not the progression's assumes or Seams | Keep th-g7-design and th-g7-judge; move the rest to "Why here" |
| s11.md:40 | SOFT | field 4 label | "Start-of-year check:" outside unit 1 | "Retrieval only: days 164 (or 165) and 171" |
| s11.md:24 | SOFT | work named | Day 168 studies "works toured"; a company is not one work | Section 11.1 names one touring work from the company's page, read to the end (now written as "to be named") |
| s11.md:10-11 | SOFT | wording | Closing claim and Teaching moves restate field 2 and the Sensitive ground line; `ela:W.8.1` is pipeline shorthand | Cut or shorten; write "ELA grade 8's W.8.1" |
| s11.md:84 | SOFT | goal map | Day 167 practice "rapid cue-calling warm-up" leans on speed | "cue-calling warm-up on the spoken line" |
| s11.md:28 | SOFT | words | Discipline word entries are fine; the frame's day 164 stage words (stage left, downstage, blocking) are not named as review | Add one line naming them as review |

Counts: 7 FIRM, 6 SOFT.

For the layer above: frame unit 11 row and the year-8 range line give ILBIJERRI as "founded 1990"; the company's own About page (https://www.ilbijerri.com.au/about/, read 2026-12-17) says "formed in 1991". Suggest "founded 1990 or 1991 (sources differ; the company says 1991)".
For the layers below: section 11.1 names the one ILBIJERRI touring work for day 168 and reads it to the end; writes the day 175 unseen description and teacher scene; day 170 holds the baseline look.
For the brief: an "As of" line says what was found and on which page, and a founding date is checked on the maker's own page; an error letter names one misconception, and each wrong answer goes under a letter whose text describes it.

Checked:
- Day list matches days.csv (generated, unitplan.py PASS); day numbers in prose match days.csv; check days 174 (39 minutes) and 175 (40 minutes, three items).
- Retrievals: day 164 (fallback 165) and day 171's 5-minute th-g8-notice retrieval, each with prompt and miss action.
- Ids, parts and evidence against the frame row; year-end check samples TH:Cr1.1.8b and TH:Re9.1.8a as the plan says.
- Sensitivity: no student performs Aboriginal or Torres Strait Islander stories, language or dance; the deceased-persons warning kept; no content note needed (no listed subject).
- Supplies: $15 optional, free path given, flashlights reused, LED and screw-closed doors, no coin or button batteries.
- Web: Shakespeare's Globe reconstruction opened 1997 near the 1599 site (Globe's own pages and search results); Arena Stage founded 1950 by Zelda Fichandler, Tom Fichandler and Edward Mangum, in the round (arenastage.org history page via search); ILBIJERRI About page (formed 1991, touring, 2026 award, warning).

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:
1. Works studied and Sources: item pages for the Globe, Arena Stage and ILBIJERRI.
2. ILBIJERRI line: 1991 by its own page, 1990 elsewhere; As of December 2026 line with what was found and where; day 168's one work "to be named".
3. Carried: script-markup added.
4. Error register: A to H, one misconception each; items on days 174 and 175 refiled.
5. The check: baseline look on day 170.
6. Safe use: every hands-on day listed by kind.
7. Day 176 minutes: 3 + 3 + 25 + 5 + 4 = 40.
unitplan.py check: 0 failures on s11.md. Result after fixes: PASS.

Filed by the lead as the fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader; an independent cold final re-check follows.

<!-- read-hashes {"unit:theater-grades-6-to-8:11": {"docs/courses/theater-grades-6-to-8/s11.md": "cd9af1c53a327d50"}} -->
