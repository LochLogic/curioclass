STATUS: PASS
Line: ss world-history-ii (trusted final read)

I read docs/courses/world-history-ii/scope-and-sequence.md in full and all 160 rows of data/plans/world-history-ii/days.csv in the scope columns (day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves). I judged them against frame.md, the course's frames.csv, course-list.csv and calendar.csv rows, the 43 grade 10 progression rows (none are excluded at grade 10), the standards text for every code used, and the AGENTS.md read rules. The unit count, order, names and day spans agree with the frame, and so do the check days, the week arithmetic, the owned rows and codes, the assessment blueprints and the safety controls. The read found four FIRM faults. Each was a contradiction between the scope's two files, or between them and the frame or a progression row: an unwanted readiness check on day 144, a stale retrieval-day claim for unit 3, a Tanzimat claim that contradicted the scope's own note, and a hard-history day with no sensitivity note. All four are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 144 | FIRM | contradicts frame, progression and scope | assess = readiness, and the note gives a readiness check in the last ten minutes on ss8-civic-action "(last used grade 8)". The frame's seam says ss8-civic-action was kept in use in grade 9 and opens as retrieval. wh2-global-problems' handoff kind is "maintained skill", and the scope gives unit 11 "Readiness: none", with retrieval on day 153 | assess set blank; note set to "response time for unit 10" |
| scope-and-sequence.md:55 | FIRM | scope and days.csv disagree | "Days 28, 29 and 31 retrieve World History I's empire map and slave trade rows": day 31 retrieves nothing, the colonial Americas retrieval is on day 33, and wh1-graphic-displays (day 28) was left unnamed | "Days 28 and 29 retrieve World History I's empire map, graphic display and slave trade rows, and day 33 its colonial Americas row." |
| days.csv day 33 | FIRM | scope and days.csv disagree | Note: "Ottoman reform returns with the fall of empires in unit 4". The scope (lines 57 and 169) says day 50 gives Ottoman decline as background and does not teach the Tanzimat | changed to "Ottoman decline returns as background to the fall of empires on day 50, without the Tanzimat" |
| days.csv day 83 | FIRM | safety control missing | Scope line 5 says every war or hard-history day carries a sensitivity note, and the frame's unit 6 says casualties are named plainly and no images are chosen for shock. Day 83 (the bombing of cities, 70 to 85 million dead) had an empty note | note set to "casualties named plainly; no images chosen for shock" |
| scope-and-sequence.md:109; days.csv day 112 | SOFT | ambiguous wording | "South Africans' resistance to the negotiated end" can be read as resisting the settlement. The frame says "resisted it, to its negotiated end" | Fix in a later pass: "South Africans' resistance, to the negotiated end" |
| scope-and-sequence.md:41, 57, 65, 85, 170 and some notes in days.csv | SOFT | spelling | UK "labour"/"labourers" (US: labor) | accepted (not on an edited line) |
| days.csv days 9, 16, 68, 98 | SOFT | control wording | Days that touch slavery or political violence without being centered on it carry no sensitivity note. The frame names no control for them | accepted |

Counts: 4 FIRM, 3 SOFT.

For the layer above:
- wh2-decolonization's notes say India's independence and partition "come first as background, not as the depth case". The frame's unit 8 row lists "India and partition" as a depth option, and the scope follows it (days 109 and 108, with Gandhi carried by the India option and the Salt March candidate dropped on that basis). The frame and the progression row disagree, so the scope cannot match both. An owner should decide.

For the layers below:
- docs/courses/world-history-ii/s10.md:191 quotes day 144's old note (the readiness check on ss8-civic-action). It should now match "response time for unit 10".
- Check s03.md for day 33's old Tanzimat wording, if it quotes it.
- sequence.py now prints a non-blocking note, "unit 11 (rule 2): ss8-civic-action (last used grade 8)". Its rule cannot see the grade 9 use that the frame and the progression row record. The day 153 retrieval is correct, so the note can be ignored or the script taught the maintained-skill handoff.
- Day 64 names Mussolini's rise but not his repression of dissent, which day 71 tests under T4.9. The unit plan should make sure day 64 or 65 covers it.

Checked:
- Unit days 15+11+13+16+14+16+15+14+12+11+13 = 150; check and respond days 3+4+3 = 10; total 160. 50 minutes, 5 a week, 32 weeks. These match frames.csv (11 units, 160 days, 50 minutes, 5 a week, 32 weeks) and calendar.csv row by row.
- Days are numbered 1 to 160 with no gaps. Stretch and unit values match the units, check days are C, kinds are valid, and school_day is blank (the course meets every day).
- Weeks = (day-1)//5+1. Every unit and check week claim holds: unit 3 weeks 6 to 8, days 40 and 41 in weeks 8 and 9, day 91 in week 19, day 145 in week 29, day 148 mid week 30, days 151 and 152 in week 31, day 156 in week 32, days 158 to 160 in week 32.
- Each unit arc's day counts add up to its span (for example unit 4: 2+3+2+4+3+end+respond = 16; unit 10: 1+4+1+1+2+1+1 = 11, as the frame's budget says).
- All 43 grade 10 rows are taught before they are assessed, and each owned code is assessed on an end-of-unit day or, for D2.Geo.3, on check day 41, as the scope says. Every code in days.csv exists in ma-hss-2018.txt or c3-indicators.txt, and the lettered parts are used as they are worded. No other grade's row is claimed as owned.
- The assumes orders hold: wh1 retrievals on days 1, 3, 4, 8, 9, 10, 16, 28, 29, 33, 43, 54 and 153; the ss5 and ss8 civil rights readiness check in day 107's last ten minutes, used on day 117.
- Facts are right: the Haitian indemnity in 1825; abolition in Brazil in 1888; Adwa in 1896; the Herero and Nama genocide 1904 to 1908; the Armenian genocide 1915 to 1923; influenza 1918 to 1920; Mussolini from 1922; Lenin's death in 1924; Iran 1953, Guatemala 1954, Chile 1973; Berlin crises 1948 and 1961; Hungary 1956, Czechoslovakia 1968; UNDRIP 2007; Srebrenica 1995; the Genocide Convention 1948; 70 to 85 million war dead. The ETSU base text and its authors (John Rankin and Constanze Weise, World History Since 1500, CC BY) were confirmed by web search.
- The safety controls match the frame: no role play or simulation; Haiti as self-liberation; more than one account of each contested event, with no side asked; court findings followed; informed action through an adult; the paper path.
- frame.py check: "frame world-history-ii: 0 failure(s)". sequence.py check: 0 failures, before and after the fixes.

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. days.csv day 144: the readiness check removed (assess blank; note "response time for unit 10").
2. scope-and-sequence.md:55: unit 3's retrieval days corrected to 28 and 29, plus 33.
3. days.csv day 33: the Ottoman note now agrees with the scope (decline as background on day 50, no Tanzimat).
4. days.csv day 83: sensitivity note added ("casualties named plainly; no images chosen for shock").
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failure(s); gate: 0 new failing lines (1 new non-blocking note line, from fix 1). Result after fixes: PASS.

Sources: [ETSU Digital Commons, World History Since 1500](https://dc.etsu.edu/etsu-oer/13/); [Open Textbook Library entry](https://open.umn.edu/opentextbooks/textbooks/world-history-since-1500-an-open-and-free-textbook)

Lead's follow-up on "For the layer above" (India): row wh2-decolonization rules India out as the depth case, so the frame, scope and days.csv were aligned to the row: day 108 now teaches India's independence (Gandhi, the Salt March) and the 1947 partition as background, and day 109's depth options are Ghana, Kenya, Algeria or Vietnam. Frame re-check: stamp-read-world-history-ii-frame-delta.md. sequence.py check and gate re-run: 0 new failing lines.

<!-- read-hashes {"ss:world-history-ii": {"docs/courses/world-history-ii/scope-and-sequence.md": "f3b8e5f77a614f7e", "data/plans/world-history-ii/days.csv": "2e0534a1fb8eabc7"}} -->
