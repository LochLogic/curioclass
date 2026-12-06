STATUS: PASS
Line: ss english-language-arts-grade-8 (trusted final read)

Read cold: docs/courses/english-language-arts-grade-8/scope-and-sequence.md in full and every row of data/plans/english-language-arts-grade-8/days.csv (scope columns day to retrieves; the file holds no day-layer columns yet). They were judged against frame.md, the course's rows in frames.csv, course-list.csv and calendar.csv, and the 29 grade 8 rows of data/progressions/ela.csv. ela-excluded.csv has no grade 8 entries. The context files (RUBRIC-ELA, lens, DEFAULTS, CCSS text) were used only for the named codes. The scope matches the frame on units, spans, checks, respond days, minutes, weeks and owned rows. Every owned row is taught before it is assessed, all 28 grade 7 prerequisites plus ss7-greek-myth get retrieval at a confirmed qualifying day, and the arithmetic holds. The read found seven FIRM faults, each in the table below. Unit 2 broke the frame's order for RI.8.6, RI.8.8 and RI.8.9. Section numbering disagreed between the scope and days.csv. The scope's own budgets held a time overrun on day 106 and a lost model in the day 107 fold. The frame's eugenics safety note was not carried, and the unit 2 fix required matching edits to the scope's day references. All are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:5 | FIRM | files of the layer disagree | The scope says each unit uses `<unit>.1` throughout. days.csv numbers sections 1.1 to 1.9, 2.1 to 2.7 and so on. | The sentence now reads: the `unit` column numbers each unit's sections from `<unit>.1`; these are the scope's working sections, and unit planning may refine their boundaries. |
| days.csv days 34, 35, 42; scope :73 | FIRM | contradicts frame (order) | Frame unit 2 says for RI.8.6: "Read the two editorials first. Then ask which of Jefferson's earlier words Banneker quotes...". It also says RI.8.8 is "taught on the two editorials, then applied to Banneker's letter". days.csv taught RI.8.6 on the Banneker/Jefferson letters on 34 to 35, before the editorials on 38 to 39, and never applied RI.8.8 to the letter. Scope :73 also says the editorials establish responses to viewpoints before the primary excerpts, which the old days contradicted. | Day 34 now covers only RI.8.4 (Banneker's allusion) and drops RI.8.6. The Banneker/Jefferson viewpoint day moves to day 42 as RI.8.6 and RI.8.8, with e8-delineate-argument, after the editorials, using the frame's three questions and applying the editorial argument map. The reports day moves into slot 35. Each slot keeps its stretch, section, kind and independent-reading note. Scope :73 now states this order. |
| days.csv day 37 (and 35) | FIRM | contradicts frame | The frame says "RI.8.9 begins on the paired original news reports". days.csv started RI.8.9 on the fever feature on day 37, five days before the reports on 42. | The swap above puts the reports on day 35, so RI.8.9 begins there. The e7-authors-shape retrieval moves from 37 to 35. |
| scope-and-sequence.md:170 (day 106) | FIRM | cannot run in its minutes | The day 106 budget (15 version B, 10 replay, 20 scene work, 5 response) fills 50 minutes. days.csv also gives day 106 a 3-minute weekly word-part return, so the day needs 53. | The budget now reads "17 scene work, 3 weekly word-part return". |
| scope-and-sequence.md:254 (fold of day 107) | FIRM | ladder gap (short path) | The ten-meeting fold removes day 107, which holds the only model for check 2's new sustained literary-claim form on day 125. The frame says "Model on 107 and practice on 120 precede this new form". | The fold row now moves the 8-minute model to day 120, replacing share-out time before the 5-minute return. |
| scope-and-sequence.md:105 | FIRM | safety control not carried | The frame's unit 5 safety note on eugenics (not taught; the teacher names it as a wrong done with false science and points to social studies) was missing. The scope carried every other frame sensitivity note. | Added the frame's sentence to the unit 5 safety sentence. |
| scope-and-sequence.md:41 to 43, :157 | FIRM (consequential to the swap) | files of the layer disagree | After the swap, the retrieval days and paired-text days in the scope no longer matched days.csv. | e7-author-position Retrieval 39 (day 39 note now has it); e7-evaluate-argument Retrieval 38; e7-authors-shape Retrieval 35; paired schedule "meeting reports 35", "Banneker/Jefferson 34/42". |
| days.csv days 35 and 42, kind | SOFT | kind label | After the swap, the first reports day is labeled Application and the letters day Understanding, which reverses the natural labels. Changing them tripped the gate, because s02.md quotes the kinds, so the change was reverted. | None here; listed below. |
| frame unit 2 RI.8.4 order vs days 33, 38 to 39 | SOFT | precision | The frame says RI.8.4 is "taught on the features and editorials, then applied to the Declaration". The Declaration (33) follows the Banneker feature (31) but comes before the editorials, and the editorial days do not code RI.8.4. Original-before-primary holds through the feature. | Accepted. The unit plan may add editorial word choice. |
| days.csv days 86, 123, 153 notes | SOFT | lower-layer detail in scope | The notes name item ids (A123.2, V1), "Bulletin 84, page 8" (day 68 still says the edition is to confirm), and a "day 116 sentence about the blocking plan" that no day 116 text supplies. | Accepted. Listed below. |
| days.csv days 5, 18, 67, 99 and others | SOFT | spelling | UK forms in notes and goals: humour, Summarise, specialised, romanticised. | Not on lines edited. Accepted. |
| scope vocabulary weeks 2 and 3; week 7 label | SOFT | precision | "active voice; passive voice" are listed in week 3, but they are taught on day 9 in week 2. The week 7 label "Banneker/founding texts" now also covers the reports on day 35. | Accepted (commissioning list). |

Counts: 7 FIRM, 4 SOFT.

For the layer above: none.

For the layers below:
- docs/courses/english-language-arts-grade-8/s02.md (day list near :369 to :377 and :497 to :504, retrieval table :55 and :57) still shows the old days 34, 35, 37, 39 and 42. Its goals, codes and retrievals need updating: reports on 35; Banneker/Jefferson RI.8.6/RI.8.8 on 42; e7-authors-shape retrieval on 35; e7-author-position retrieval on 39; no e7-evaluate-argument retrieval on 34. Its next read should also reconsider the kind labels for 35 (first RI.8.9 day, now Application) and 42 (now Understanding). Those changes were reverted in days.csv because s02.md quotes them.
- Day notes 86, 123 and 153 hold item ids and unverified text locations (Bulletin 84 page 8; a "blocking plan" sentence on day 116). The day writer should confirm them or replace them.
- Day 85's findings talk: the frame mentions "a visual" (SL.8.4/SL.8.5 practice). The day 85 note names no visual. The unit 3 plan should add it, unscored.
- Frame unit 2 "Offer rebuttal as an extension" is not named on any day. The unit 2 plan should place it.

Checked:
- Units: 5. Spans 1-30 (30), 31-62 (32), 63-88 (26), 93-124 (32), 129-156 (28) = 148. Checks 89-90, 125-126, 157-158 and respond days 91-92, 127-128, 159-160 = 12. Total 160 = 32 weeks x 5. frames.csv 50 minutes, 5 a week, 32 weeks. calendar.csv rows agree, and the week numbers given in the scope (unit 3 weeks 13-18, unit 4 weeks 19-25, unit 5 weeks 26-32, check 2 weeks 25/26) are right.
- days.csv: days 1..160 with no gaps; kinds valid; stretch values 1-5 and C; every code exists in the CCSS file.
- Every owned row is taught before its end or check day. Every owned code is assessed. Lettered-part rule: L.8.5b on 86/123 and L.8.5a/c on 121; parents listed only where all parts are sampled.
- Independent reading: 64 blocks exactly on the 2nd and 4th day of every week, = 960 minutes. Conference roster 8+7+8+7 = 30, with 3 to 4.5 minutes left over.
- Formal discussions: 10, 20, 29, 30, 40, ..., 150; every gap is 10 days or fewer.
- Minute budgets: day 27 (5+20+10+15), 29 (6x5+5+15), 85 (2+3+15+30), 87 (5+20+10+15), 125 (10+5+30+5), 126 (35+15), 152/154 (22.5+7.5+5+15), 157 (15+15+5+15), 158 (5+20+25). Short-path budgets and moved reading blocks keep two blocks a week. Folds: 500 of 8,000 minutes; 350/400 of 5,600/6,400 minutes.
- Novella: 18 days x 2,000 to 2,500 words = 36,000 to 45,000. Unit 1 load: 12,000-16,000 + 23,600-30,000 = 35,600-46,000.
- Writing shares: 16/16/14 of 46 = 34.8/34.8/30.4; with days 125 and 126, 18/16/14 of 48 = 37.5/33.3/29.2. Anchors: 7 informational of 12 = 58.3 percent, matching the 12 anchor rows in ela-texts.csv.
- Grade 7 last-use days: all 28 claimed days are days on which the row appears in grade 7 days.csv. ss7-greek-myth: day 104 taught, day 114 assessed. Grade 8 retrieval days match days.csv.
- Cross-subject: civics units 2 (16-30), 6 (77-95), 9 (131-144) and 10 (149-160), and civics research starting on day 85. Science genetics 105-131. Other courses' check days are math 70/116, science 75 and civics 48/49, 96/97, 145/146.
- Facts: Banneker's letter and Jefferson's reply (1791); Carey (1793); Jones and Allen (1794); Adams (1905); The Jungle (1906); Wiley Bulletin 84 (1904); Hawthorne's Tanglewood Tales (1853); Bulfinch (1855); Borrow's Turkish Jester (1884). The CCSS wording of L.8.1c, L.8.2a, L.8.3a, SL.8.1b and W.8.9a/b matches its use.
- Safety controls are matched to the frame unit by unit (now including the eugenics note).
- sequence.py check: 0 failures before and after. frame.py check: english-language-arts-grade-8 0 failures (note: 5 units, 160 days).

Not checked: unit plans, section plans, days, items.

The read found 7 FIRM. Fixed in the scope and re-checked:
1. scope :5: section sentence now matches days.csv's sections.
2. days.csv 34, 35, 37, 39, 42 and scope :73: unit 2 reordered to the frame. Editorials (38-39) now come before the Banneker/Jefferson RI.8.6 work, now on 42 with RI.8.8 applied. Day 34 is RI.8.4 only. Kinds, sections and independent-reading notes stay by slot.
3. days.csv 35 and 37: RI.8.9 begins on the original reports on day 35; the e7-authors-shape retrieval moved to 35.
4. scope :170: day 106 budget now fits 50 minutes with its word-part return.
5. scope :254: the day 107 fold keeps the check 2 model by moving it to day 120.
6. scope :105: frame eugenics safety note added.
7. scope :41-43 and :157: retrieval and paired-text days updated to the new day 35/39/42 placement.

SOFT fixes applied: "acknowledgement" changed to "acknowledgment" in the rewritten day 42 note. Kind changes on days 35 and 42 were reverted because they tripped the gate (s02.md quotes them). Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines (6 baseline UK-spelling lines in s01 to s05 unchanged). Result after fixes: PASS.

<!-- read-hashes {"ss:english-language-arts-grade-8": {"docs/courses/english-language-arts-grade-8/scope-and-sequence.md": "de408763aa01d7c5", "data/plans/english-language-arts-grade-8/days.csv": "841e027ac4543a2d"}} -->
