STATUS: PASS
Line: ss world-history-i (trusted final read)

Read cold: docs/courses/world-history-i/scope-and-sequence.md in full and every row of data/plans/world-history-i/days.csv (scope columns only), against frame.md in full, the course's rows in frames.csv and course-list.csv, the 37 grade 9 rows of data/progressions/social-studies.csv (none excluded at grade 9), the MA 2018 WHI and C3 codes named, AGENTS.md's read rules and CALENDAR.md. The scope and days.csv agree with the frame on unit count, order, names, day spans, weeks, the three course-level checks, readiness days and safety controls. Every owned row is taught before it is assessed, every owned code is placed, and every code exists. The read found five FIRM faults: four false statements in the scope about its own days.csv or arithmetic, and one frame seam (ss8-court-research into unit 1) not carried into days.csv. All five are fixed. The SOFTs are wording and precision only.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:5 | FIRM | scope contradicts days.csv (safety control) | Says days with religious, Native, slavery or hard-history content carry a sensitivity flag in the note column, but many such days carry none (for example 23, 25, 96, 97, 98, 103, 104, 105, 112, 116) | Sentence now reads: "The note column flags the days whose religious, Native, slavery or hard-history content most needs the sensitivity read; the sensitivity agent's read (...) comes with each unit plan and covers every day of the unit, flagged or not." |
| scope-and-sequence.md:106 | FIRM | scope contradicts days.csv and source map | Unit 7 base "on days 94 to 96 and 102 to 106", but day 105 has no ETSU base (source-map.csv lists it as ours) | "on days 94 to 96, 102 to 104 and 106 (source map; day 105 is our own)" |
| scope-and-sequence.md:190 | FIRM | quantity | Shorter path folds 7 days (2, 25, 44, 105, 127, 134, 160), which leaves 153, not "about 154" | "About 153 days." |
| scope-and-sequence.md:197 | FIRM | scope contradicts itself and days.csv | "For the lead" item 2 says day 1 says why there is no readiness check on it, but lines 9 and 34 and day 1 put unit 1's readiness check in day 1's last ten minutes | "day 1 now carries unit 1's readiness check in its last ten minutes, after the hook (the later settled rule);" |
| days.csv day 4 | FIRM | frame seam not carried | Frame seam ss8-court-research, unit 1, wh1-inquiry-questions (the row's `assumes`), and scope line 9 ("grade 8 rows ... open as retrieval tasks"), but no unit 1 day retrieves it | Note prefixed "retrieval task: ss8-court-research (grade 8's research question and report); " |
| scope-and-sequence.md:45 | SOFT | precision | Unit 2 readiness "days 17, 18 and 23 use it"; days 16 and 19 also use it | Accepted |
| scope-and-sequence.md:66 | SOFT | precision | Kamakura topics omit "rebuilding temples destroyed in war" (T3.2f), which day 52 teaches | Accepted |
| scope-and-sequence.md:133; days.csv day 144 | SOFT | wording | "the salon women (Emilie du Chatelet)": du Chatelet is not usually counted among the salon hosts (the frame lists "salons; Emilie du Chatelet" separately) | Accepted; consider "the salon hosts and Emilie du Chatelet" |
| days.csv day 34 | SOFT | cross-reference | Note says "(ss6-axum-swahili, day 31)", but that readiness check is given on day 30 (day 31 uses it) | Accepted |
| days.csv day 145; scope:133 | SOFT | precision | T6.4 names the Bill of Rights; the goal says "amendment" and "the Articles" but not the Bill of Rights by name | Accepted |
| scope and days.csv (several) | SOFT | style | UK spellings ("travellers", "labour", "centring", "neighbouring"); the existing lint baseline already flags these | Accepted |

Counts: 5 FIRM, 6 SOFT.

For the layer above: none. (The frame's unit 8 owned standards list MA.WHI.T5.3 twice. This is cosmetic, not a fault that blocks the scope.)
For the layers below: none found. The unit plans were not opened.

Checked:
- Day counts: units 15, 15, 16, 14, 11, 15, 16, 16, 12 and 18 = 148. Checks 3 + 4 + 5 = 12. Total 160, days 1 to 160 with no gaps. Kinds are only Understanding, Application, Check and Respond.
- Weeks, using week = (day - 1) // 5 + 1: all 10 unit week spans match the frame. Check 1 is days 47 to 49 (week 10), mid-year days 90 (week 18) and 91 to 93 (week 19), year-end days 156 to 160 (week 32). The day 80 claim is due in week 16. The argument is handed in on day 153 (week 31). CALENDAR.md target weeks match.
- Readiness checks fall in the last ten minutes of days 1, 15, 30, 49, 63, 74 and 109, as the frame's Seams set them. Every frame seam row is carried (ss8-court-research for unit 1 after the fix). Each model's first use has a retrieval task. The cross-subject retrievals (3.MD.B.3, 6.RP.A.3c, 7.RP.A.3, s6, s7, s8, MS-ESS3-3) are on the frame's units.
- All 37 grade 9 rows are taught before their end-of-unit assessment. All 87 codes named exist in ma-hss-2018.txt or c3-indicators.txt and are all owned by grade 9 rows. No other grade's row is claimed. Every `assumes` is an earlier-grade row, so no order inside the year depends on it.
- Each unit's arc day counts match days.csv, as do the candidate cells (kept day, or dropped with a reason on its day). Base days for units 8, 9 and 10 match the source map.
- Facts checked: Ottoman rise 1299 and Constantinople 1453; Norman Sicily from 1061; al-Andalus 756 to about 1000; Mongol invasions of Japan 1274 and 1281; Magna Carta 1215; the 1054 split; Rhineland massacres 1096; sack of Constantinople 1204; Black Death 1347 to 1351; expulsion order 1492; Morisco expulsion 1609 to 1614; Banda conquest in the 1620s; Pueblo Revolt 1680; Glorious Revolution 1688 and Bill of Rights 1689; about 12.5 million taken and about 10.7 million landed; al-Qarawiyyin and universities of the 9th to 13th centuries; Maragha corrections to Ptolemy.
- Safety controls match the frame and rows: no role play in units 6 and 8; named hard history (Rhineland and plague massacres, devshirme, Luther's writings against Jews, Banda, Mexica sacrifice, Charles I); no student states their own beliefs; informed action goes through an adult with adult contact details, contacting the keeper is optional, and the student chooses; the paper path for the day 10 map.
- ELA 9 week claims (short research, argument weeks 20 to 24, explanatory writing weeks 24 to 26, literary argument week 30) agree with ELA 9's days.csv closely enough.
- The base text is limited to ETSU chapters 1 to 5, with chapter 8's Russia passage as background on day 141, as the scope says.

Not checked: unit plans, section plans, days, items.

The read found 5 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md line 5: the sensitivity-flag sentence now matches days.csv and keeps the read for every day.
2. scope-and-sequence.md line 106: the unit 7 base days are now 94 to 96, 102 to 104 and 106 (day 105 is our own).
3. scope-and-sequence.md line 190: the shorter path is now "About 153 days".
4. scope-and-sequence.md line 197: the stale day 1 readiness statement is corrected.
5. days.csv day 4: the note now opens with the ss8-court-research retrieval task (csv module, one row changed, column order and quoting kept).
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: world-history-i 0 failures (before and after); frame.py check: world-history-i 0 failures; gate: 0 new failing lines (14 baseline lines unchanged, not blocking). Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 5 FIRM (all fixed), 6 SOFT (accepted). Changed docs/courses/world-history-i/scope-and-sequence.md (lines 5, 106, 190 and 197: the sensitivity-flag claim, the unit 7 base days, the shorter path now 153 days, the stale day 1 readiness note) and data/plans/world-history-i/days.csv (day 4 note: ss8-court-research retrieval, a frame seam). sequence.py and frame.py show 0 failures for world-history-i. gate.py --course world-history-i shows 0 new failing lines.

<!-- read-hashes {"ss:world-history-i": {"docs/courses/world-history-i/scope-and-sequence.md": "0eb79bdc9ef95e0b", "data/plans/world-history-i/days.csv": "223bca333baaea8d"}} -->
