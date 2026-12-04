STATUS: FAIL
Line: scope visual-arts-grades-6-to-8 (trusted final read, align up)

Read the scope and sequence and all 192 rows of days.csv in full against the green frame, the frames.csv row, the 24 va grade 6 to 8 progression rows, the arts lens, STANDARD.md and APPROACH. The structure is sound: unit order, day counts, ids, check weeks and once-a-week counts all match. One wrong fact fails it: the scope says the Benin plaques were made for royal ancestral altars, but the frame says they were made for the palace, and they were.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/visual-arts-grades-6-to-8/scope-and-sequence.md:86 (and data/plans/visual-arts-grades-6-to-8/days.csv:66, day 65 note) | FIRM | wrong fact; contradicts frame | Unit 5 leave-out reads "the Benin plaques include objects made for royal ancestral altars". The cast brass plaques were made to cover the wooden pillars of the Oba's palace (frame line 132: "the Benin plaques, made for the royal palace and taken in 1897"; Smithsonian NMAfA, Met and Art Institute object pages). The altar works of Benin (heads, altar groups) are not studied in this unit. Day 65's note repeats the slip ("objects made for royal ancestral altars are studied by looking only"), although its goal correctly says "palace pillars". | Scope line 86: replace "(the Benin plaques include objects made for royal ancestral altars, studied by looking only)" with "(the Benin plaques, made for the royal palace and taken in 1897, studied by looking only)". days.csv day 65 note: replace "objects made for royal ancestral altars are studied by looking only and never imitated" with "the plaques, made for the palace of a living royal court, are studied by looking only and never imitated". |
| data/plans/visual-arts-grades-6-to-8/days.csv:3 (day 2 goal) | SOFT | differs from frame | Day 2 teaches "a nine-step value scale (the length used through grade 12)". The frame's unit 1 technique is "a ten-step value scale". It changes no id. Under align up, the frame governs unless it is amended. | Make day 2 say "a ten-step value scale" (and drop the grade 12 aside), or have the lead change the frame to nine steps if nine is the band-wide choice. |
| docs/courses/visual-arts-grades-6-to-8/scope-and-sequence.md:174 vs :211 | SOFT | self-contradiction (pacing) | Unit 12's once-a-week path merges days 182 to 185 (four days) into one session. Shorter path line 211 says "no session holds more than three days". | Line 211: change to "no session holds more than four days (unit 12's 182 to 185; elsewhere at most three)". Or name the 182 to 185 session as the one exception. |
| data/plans/visual-arts-grades-6-to-8/days.csv:129 (day 128 note) | SOFT | copy slip | The respond day after the year 7 year-end check says "creating (the planning page)". The VA:Cr1.2.7a item on day 127 is criteria for a given aim, not a planning page. | Replace "creating (the planning page)" with "creating (the criteria for an aim)". |
| docs/courses/visual-arts-grades-6-to-8/scope-and-sequence.md (unit 7 section) | SOFT | content-note flag | Minard's map shows the army's losses (mass death in war). Unit 5's 1897 taking of Benin was a punitive expedition. APPROACH "Content notes to families" may call for a note. The scope names none. This is settled at the unit plan level. | Add to unit 7's section: "Minard's map shows the army's losses; the unit plan decides whether a content note to families is needed (APPROACH)". Do the same for unit 5's 1897 taking. |
| docs/courses/visual-arts-grades-6-to-8/scope-and-sequence.md:83 | SOFT | tight session | Day 110 holds the poster-map showing plus 15 minutes of partner-marked practice. With set-up 4 and clean-up 3, the showing has 18 minutes. Once a week, days 108 to 110 merge further, so critique, revision, showing and practice share 40 minutes. It is runnable but tight. | No change needed. Optionally name day 110's practice as the first part cut on the once-a-week path. |

Counts: 1 FIRM, 5 SOFT.

Checked:
- frames.csv row: 12 units, 192 days, 40 minutes, 2 a week, 96 weeks. days.csv has 192 rows. Unit spans are 1-16, 17-32, 35-48, 49-62, 65-82, 83-96, 99-112, 113-126, 129-146, 147-160, 163-178 and 179-190. Unit day counts are 16/16/14/14, 18/14/14/14 and 18/14/16/12, as in the frame.
- Check days are 33/34, 63/64, 97/98, 127/128, 161/162 and 191/192 (weeks 17 and 32). The two end-of-unit check days in unit 11 are 176 and 177.
- school_day is 160y + ceil(2.5n) on every row (script). frame.py check reports 0 failures. frame.py calendar prints no failure or break for this course. stale.py has 0 failures and check_safety is clean.
- Every id is placed in its own year (15/15/15). There are no foreign-year codes. Each unit's codes and skills match the frame's owned ids and the progression rows. All 45 ids carry an "end" assessment.
- Ladder: for every assessed code, an earlier day in its unit teaches it (script plus a read).
- Course-level samples match the frame's check table. Each has 3 ids or fewer and at most 3 written items. Check minutes are 3/5/27/3/2, including day 191's 10 + 17.
- Once-a-week session counts by unit match the frame (8/8/6/6, 9/7/6/6, 9/7/7/5). The unit 11 check days merge. Sessions 17/18 and 31/32 hold the checks.
- Cn10 and own-life tasks (days 21-22, 37, 63, 101, 168) carry an invented or public option, marked the same.
- Safety lines match the frame: adult-only blades, no heat, water-based inks, dust control and foam trays.
- Facts checked: Lawrence, Street to Mbari 1964 (NGA); Matisse, The Snail 1953 (Tate); Sher-Gil, Three Girls 1935 (NGMA); Leang Tedongnge 45,500 years (2021); Rockwell 1943; Fan Kuan; Caillebotte 1877 (AIC); Minard 1869; Smith, State Names 2000 (1940-2025); Mondrian 1942-43 (MoMA); Fort Marion 1875-78; Rigaud 1701; Wiley 2018; Codex Arundel c.1478-1518; Baca 1974/1976 (Tujunga Wash); Corita Kent 1918-1986; Lam, The Jungle 1943 (MoMA); Davidson pole 1969 (Old Massett); Nation to Nation 2014. The Benin plaques' function was checked by web search.
- Cross-subject leans and their school days: day 43 is school day 108; days 49, 105 and 172 were also checked.

Not checked:
- unit plans, sections and days pages (below; align up)
- museum link pages for works the unit plan has yet to pick (rights lines)

<!-- read-hashes {"ss:visual-arts-grades-6-to-8": {"data/plans/visual-arts-grades-6-to-8/days.csv": "700f13da8c0a009e", "docs/courses/visual-arts-grades-6-to-8/scope-and-sequence.md": "c8dec2b93f419fce"}} -->
