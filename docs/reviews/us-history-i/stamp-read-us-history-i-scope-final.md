STATUS: PASS
Line: ss us-history-i (trusted final read)

Read cold: docs/courses/us-history-i/scope-and-sequence.md in full and every row of data/plans/us-history-i/days.csv (scope columns only), against frame.md, the course's frames.csv and course-list.csv rows, the 27 grade 11 progression rows (none excluded at grade 11), the assumed grade 5, 8, 9 and 10 rows where named, DEFAULTS.md, AGENTS.md's read rules and the MA standards text for the codes in doubt. The units, day spans, checks, readiness and retrieval placements, owned codes, sensitivity controls and facts hold. Three FIRM faults were found and fixed: the shared reform paper was said to be scored on day 71 though days.csv and ELA 11 put its one hand-in on day 75; unit 5's arc counted 23 days in a 21-day unit; day 122 named a progression row that does not exist. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:11, :66, :69, :172; days.csv day 71 | FIRM | assessed before handed in / scope against days.csv | The scope says day 71 scores the reform paper, and day 71's goal says it scores "from the single final artifact submitted on ELA day 75". Day 75 comes after day 71, and day 70's note and ELA 11 both put the only hand-in on day 75. | :11 now says the paper is handed in once on ELA 11's day 75, day 71 gives draft feedback, and history scores it after day 75 with no added day. :66 now reads "closing with the assessment and its respond day". :69 now says day 71 gives draft feedback and the paper is scored from the day 75 final, and that without ELA 11 the paper is handed in day 69 and scored day 71. :172 changed to match. Day 71 goal now reads "historical reasoning is scored after ELA day 75 from the single final artifact handed in then". |
| scope-and-sequence.md:76 | FIRM | quantity, scope against days.csv | Unit 5's arc counts 6 + 6 + 7 days, plus days 89 to 92, which makes 23 days in a 21-day unit. Days.csv has 72 to 77, 78 to 82 and 83 to 88. | Now reads "six ... (days 72 to 77), five on the war with essay 1's second draft among them (days 78 to 82), six on Reconstruction with essay 1's final (day 84) and ending in essay 2's first draft (day 88)". |
| days.csv day 122 | FIRM | wrong row id (readiness placement) | Unit 8's readiness check names "ss5-women-suffrage". The row is ss5-womens-suffrage, so the check pointed at nothing (sequence.py flagged unit 8 under rule 2). | Changed to ss5-womens-suffrage. The rule 2 note for unit 8 no longer appears. |
| scope-and-sequence.md:11 | SOFT | precision | "question by the end of week 12 (day 56)": day 56 opens week 12. ELA 11 approves the question on day 60. | Accepted. |
| days.csv day 30 | SOFT | content from the progression notes | us1-early-republic's notes name the Virginia and Kentucky Resolutions. Day 30 names the Alien and Sedition Acts but not the Resolutions. These are notes, not an owned code. | Accepted; listed for the unit plan. |
| days.csv day 79 | SOFT | control wording | The frame's unit 5 rule "no homesteading or land-claim simulation" is not repeated in day 79's note. The note does carry the Native-nations sensitivity read and "no battle role play". | Accepted; listed for the unit plan. |

Counts: 3 FIRM, 3 SOFT.

For the layer above: The frame's course-in-brief says a readiness check opens the unit "on its first day". The scope gives each check in the last ten minutes of the day before, citing Cory, 2026-11-14 (unit 1's check is in day 1's last ten minutes). The frame's wording could be brought in line. The frame's title says "1763" but its units run from 1754. Neither makes the scope impossible.

For the layers below:
- s02 / day 30: place the Virginia and Kentucky Resolutions (progression notes).
- s05 / day 79: say "no homesteading or land-claim simulation" (frame unit 5).
- s04 / days 69 to 71: in a paired school the history "final draft" on day 69 is not the paper handed in on day 75. Check that the unit plan's scoring timing matches the corrected day 71.
- ELA 11 days 60 to 75 notes say "Shared history-row correction is pending the structure pass". The day 71 fix answers it. ELA's own notes are not this read's to edit.

Checked:
- Units 9, in frame order and with frame names. Day counts 19+15+13+21+21+13+13+17+16 = 148, plus 12 check and respond days = 160. 50 minutes, 5 a week, 32 weeks (frames.csv). Days run 1 to 160 with no gaps. Every stretch and unit value matches the scope. Kinds and assess values are valid. school_day is blank (meets daily).
- Week claims follow week = (day-1)//5+1: units close in weeks 4, 7, 10, 15, 19, 22, 25, 28 and 31. Check 1 is week 10, mid-year 19 to 20, year-end 32. Milestones fall on days 56, 61 and 66 (weeks 12, 13, 14) and day 71 (week 15). Report due day 153 (week 31).
- Check day and respond day counts are 2+1, 3+1 and 3+2, as the frame has them. No check repeats the unit assessment just before it.
- The other units' arcs add up: 4+6+3+4+2, 6+3+4+2, 5+6+2, 6+5+2, 6+4+3+2+2, 4+3+war/drafts+2.
- All 27 owned rows are taught and assessed, and every owned code is on an end-of-unit day. T7.5 is the one-case report, with a to k as its options (standard text checked). No row from another grade is claimed.
- Readiness checks fall on days 1, 19, 34, 50, 71, 96 and 122. Retrievals fall on days 4/144 (news literacy), 16 (significance), 102/104, 123 and 133, as the frame seams place them. "Last used" grades were checked against the assumes column (ss5-republic-growth last used grade 6 is correct).
- Nothing is assessed before it is taught: D1/D3 on days 2 to 4 and 13 before 18, D4.2 on 76 before 89, D2.His.12 on 82/87 before 89/95, NML.T4.1/T4.2 on 145 before 158.
- Since Time Immemorial sits on days 25 and 104 to 105 with the credit line. The sensitivity controls match the frame unit by unit: the Declaration slur, the slavery clauses, removal, no role play, slurs not printed, the boarding school choice of text, immigrant families, Lost Cause, informed action through an adult, and the paper path.
- Facts checked: Articles 1777/1781; 1797 and 1801 transfers; Worcester 1832; McGirt 2020; War of 1812; Monroe Doctrine 1823; Dakota War 1862; Sand Creek 1864; Wounded Knee 1890; Elk 1884; Yick Wo 1886; Wong Kim Ark 1898; 1877 strike; Haymarket 1886; Homestead 1892; Pullman 1894; Triangle 1911; Rock Springs 1885; NWSA 1869; influenza 1918 to 1920; T2.3, T3.3 and T7.5 to T7.8 and NML texts.
- sequence.py check: 0 failures. frame.py check: us-history-i 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 3 FIRM. Fixed in the scope and re-checked:
1. Reform paper scoring: scope-and-sequence.md lines 11, 66, 69 and 172, and the days.csv day 71 goal. Draft feedback is on day 71, and the paper is scored after ELA 11's day 75 hand-in, with no added day.
2. Unit 5 arc counts: scope-and-sequence.md line 76. The arc now gives 6 + 5 + 6 days with day ranges.
3. days.csv day 122 note: ss5-women-suffrage changed to ss5-womens-suffrage.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures (the unit 8 rule 2 note is now gone). gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS PASS for ss us-history-i. 3 FIRM, all fixed; 3 SOFT accepted. FIRM 1: the scope said the reform paper is scored on day 71, but its only hand-in is on day 75; scope lines 11, 66, 69, 172 and the day 71 goal now put scoring after day 75. FIRM 2: unit 5's arc summed to 23 days. FIRM 3: day 122 named a row that does not exist. Files changed: docs/courses/us-history-i/scope-and-sequence.md and data/plans/us-history-i/days.csv. sequence.py: 0 failures. Gate: 0 new failing lines.

<!-- read-hashes {"ss:us-history-i": {"docs/courses/us-history-i/scope-and-sequence.md": "1c6347bd7d80ad5e", "data/plans/us-history-i/days.csv": "0b0d5b4b17cce119"}} -->
