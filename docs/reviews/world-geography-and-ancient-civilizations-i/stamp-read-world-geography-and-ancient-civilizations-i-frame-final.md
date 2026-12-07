STATUS: PASS
Line: frame world-geography-and-ancient-civilizations-i (trusted final read)

Read cold: docs/courses/world-geography-and-ancient-civilizations-i/frame.md in full, against its frames.csv row (11 units, 160 days, 50 minutes, 5 a week, 32 weeks, year) and course-list row (`grade:6`). I also read all 29 grade 6 rows of data/progressions/social-studies.csv (no grade 6 code is in social-studies-excluded.csv), the one-hop assumes and hands_on rows (grades 3 to 5 and 7 to 9, and the cross-subject rows named), the social studies lens, DEFAULTS.md, the AGENTS.md rules, and every Massachusetts, C3 and CCSS literacy code the frame names. As found, the frame agrees with the layers above. The day arithmetic adds up. Every owned row is placed exactly once, and every owned code sits in its row's unit. Every earlier-grade `assumes` appears in the seams, and every `hands_on` matches the later row. I found no false fact, unsafe control or self-contradiction that rises to FIRM. The read passes as found. The faults below are all SOFT: sub-day splits that leave no stated room for the assessment, loose labels, and two UK spellings.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:136 | SOFT | internal precision | Unit 1's "about 3 days", "about 4 days" and "about 3 days" add up to all 10 unit days. That leaves no room for the end-of-unit assessment and respond day that line 11 puts inside every unit. The scope and sequence already resolves it as 3, 3 and 2. | "about 3 days ... about 3 days ... about 2 days, then the end-of-unit assessment and its respond day" |
| frame.md:143 | SOFT | internal precision | Unit 8's "about 5 days" plus "about 9 of the 14 days" also uses up all 14 days, so the assessment and respond day are not visibly placed. | Add "(the 9 counting the end-of-unit assessment and respond day)" |
| frame.md:143 | SOFT | ambiguity | "using unit 7's community sources first (days 105 to 111)" reads as if 105 to 111 were unit 7's days. Unit 7 runs 85 to 99, and days 105 to 111 are unit 8's research days. | "(on unit 8's research days, about 105 to 111)" |
| frame.md:140, 152, 153 | SOFT | loose label | Unit 5 "closes the first third", but check 1 falls at days 71 to 74 of 160 and is labeled "mid-year". Check 2 (days 114 to 117) is also labeled "mid-year". | "Closes the first of the year's three blocks"; label check 2 "(after unit 8)" |
| frame.md:136 | SOFT | claim about another course | "Math 6 opens negative numbers on this timeline" is stated as fact. The cross-subject table (line 163) only says math "may" do so. | "Math 6 may open negative numbers on this timeline." |
| frame.md:136 | SOFT | check-set note | "California 6.1 ... match": California 6.1 covers early humans from the Paleolithic to the farming revolution, which is unit 2's ground more than unit 1's. | "California 6.1's archaeological framing and New York's grade 6 opening match" or move the note to unit 2 |
| frame.md:180 | SOFT | US spelling | "honoured" | "honored" |
| frame.md:3 | SOFT | US spelling | "catalogue id" | "catalog id" |
| frame.md:194 | SOFT | lead note | "Units 1, 6, 7 and 8 have no matching topic". The module "Border Trade Post" (money, trade costs) matches unit 6 in part. | "Units 1, 7 and 8 have no matching topic; unit 6 in part (Border Trade Post)" |

Counts: 0 FIRM, 9 SOFT.

For the layer above: none.

For the layers below:
- Scope and sequence: the unit 3 look-back on day 55 is described as "about three and a half weeks" after the share day. The frame says "about four weeks". Both are approximate and consistent.
- Scope and sequence: it already turns unit 1's "about 3, 4 and 3" into 3, 3 and 2, and counts unit 8's research as 9 days including the assessment and respond day. No change is needed below.

Checked:
- Units: 11 = frames.csv. Unit days 10+15+14+16+15+10+15+14+14+11+14 = 148. Course-level checks 3 x (2 check + 2 respond) = 12. Total 160 = frames.csv. 160 / 5 = 32 weeks. Minutes 50 to 50. Year term. No unit is over 16 days, so no mid-unit assessment is needed (rule: over 25).
- Unit ranges: 1 to 10, 11 to 25, 26 to 39, 40 to 55, 56 to 70, check 71 to 74, 75 to 84, 85 to 99, 100 to 113, check 114 to 117, 118 to 131, 132 to 142, 143 to 156, check 157 to 160. Each day reference falls in its unit's range: day 11 (unit 2's retrieval), day 78 (unit 6's money day), days 105 to 111 (unit 8), and the cross-subject ranges (first 25; 26 to 39; 40 to 55; 75 to 84; 100 to 113; the last 14 unit days).
- Placement: all 29 grade 6 rows appear exactly once in the Skills column. Each unit's Owned standards list equals the union of its rows' codes. Each unit's C3 column equals its rows' C3 codes, and unit 7's rows own none. The 60 Massachusetts codes the rows cite plus the parts 6a to 6g carried by MA.6.T2.6 make all 67 grade 6 codes (84 lines less 17 topic headers). No code is claimed from another grade. No `~` partial codes are used.
- Every C3 code named exists in c3-indicators.txt. Every CCSS literacy code named (RH.6-8.1, .2, .4, .6, .7, .9, .10; WHST.6-8.2, .6, .7, .8, .9, .10) exists, and the per-unit literacy claims match the rows' `lit:` cross-subject entries.
- Seams: every earlier-grade `assumes` is listed in the seams table with the right row: ss5-civil-rights-research, ss5-sourcing-corroboration (all five rows that assume it), ss5-revolution-causes, ss4-exploration, ss4-first-peoples-evidence, ss5-republic-growth, ss5-colonial-regions, ss5-new-england-industry, ss3-money-saving, ss5-informed-action. No grade 6 row assumes another grade 6 row, so there is no within-year order to break.
- Readiness check versus retrieval: the frame's treatment matches the rows' handoff notes. Grade 4 archaeology is reactivated in unit 1 before unit 2. Grade 3 money is used in grade 5, so it opens as retrieval.
- Handoffs: all 23 `hands_on` targets match the handoff table, and each later row's `assumes` names the grade 6 row: ss7-time-zones, ss7-indus-valley, ss7-comparing-societies, ss7-qin-unification, ss7-latin-legacy, ss7-oceania-geo, ss7-rome-fall, ss7-research-greek, ss7-south-asia-geo, ss7-athenian-democracy, ss7-buddhism-empires, ss8-civic-action, s8-fossil-record.
- Models carried: each model's source row has it as model_out, and each "used again" unit's row lists it as model_in.
- Cross-subject leans: the leans claimed for s6-geologic-time, s6-climate-circulation, m6-negative-numbers, m6-four-quadrants, m7-scale-drawings, e6-reading-range (law codes and writing systems), e6-argument-writing and e6-short-research are all confirmed in those rows.
- Facts: Jebel Irhoud (Morocco, redated in 2017 to about 300,000 years), Catalhoyuk, the Nile flowing north (Upper Egypt in the south), the Giza workers' town, kandake queens and the 25th dynasty, the Meroitic signs, a Phoenician alphabet of about 22 consonants, Lydian coins, Carthage, the "eye for an eye" principle applied by class, Abraham via Haran, the second temple in 70 CE, Muhammad 570 to 632 and the hijra in 622, Axum's turn to Christianity in the 300s, Ghana's trade in gold, ivory and salt, the Kalinago Territory in Dominica, and the Spanish burning of Maya books.
- Values and safety controls: these match the rows' teacher notes. Slavery is named plainly with no role play. Religions are taught as history, with no devotional practice and no images of Muhammad. Human origins come from the scientific record, and no student states a belief. Indigenous peoples appear in the present tense, with sacred knowledge left out. No student shares family water or energy use. Unit 9's electronic map has a paper path and needs no account.
- `python -X utf8 scripts/frame.py check`: "frame world-geography-and-ancient-civilizations-i: 0 failure(s)", with the note "11 units, 160 days (148 in units, 12 for checks and respond days)".

Not checked: scope and sequence, days.csv, unit plans, days. The scope and sequence was opened only to confirm the unit 1 and unit 8 SOFTs.

## Fixed and re-checked
none (no FIRM found; frame.md not edited)
`frame.py check`: 0 failures.

Final message to the lead: STATUS: PASS. 0 FIRM found, 0 fixed. 9 SOFT: unit 1 and unit 8 sub-day splits leave no stated room for the assessment, an ambiguous "days 105 to 111", the "first third" and "mid-year" labels, "Math 6 opens" stated as fact, the California 6.1 match, "honoured" and "catalogue", and a topic-on-file note. frame.md was not edited. For the layer above: none.
<!-- read-hashes {"frame:world-geography-and-ancient-civilizations-i": {"docs/courses/world-geography-and-ancient-civilizations-i/frame.md": "7e2a9dd3babe5c13"}} -->
