STATUS: PASS
Line: section english-language-arts-grade-5 3.4

Read in full: the section plan docs/courses/english-language-arts-grade-5/u03-4.md, its four pieces (opener, idea-to-source chart, opinion folio, word-transfer-105), and the five day pages for how they carry the plan. Judged against s03.md, the days.csv rows 102-106, items.csv, handbacks.csv, skills-sequence.csv, DEFAULTS, ENGINES and the texts (01, 03, 04, 06, opinion model) for every line the plan cites. The plan is sound in substance: its exits, stems and keys match items.csv word for word, its text lines exist and say what it claims, and the checks' hand-offs match handbacks.csv. Three plan or piece faults were found and fixed in place. Mechanical checks are clean for the plan and pieces.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-5/u03-4.md:18 | FIRM | other | "Instruction here supplies 108A, C, D, E and F and 110A and D" contradicts days.csv `shows`: 102 A108A, A108E; 103 A122P1-4, A110E; 104 A108B; 105 A108A, A110B; 106 A108A, A108F, A110A. C, D and 110D are never shown in 102-106; B, 110B, 110E and the 122 records are. | Changed to "Instruction here supplies 108A, B, E and F, 110A, B and E, and the day 122 discussion records from 103." |
| docs/courses/english-language-arts-grade-5/u03-4.md:125 | FIRM | content | "The supplied line reference 22 and 24 lands on blanks" is stale. items.csv s03-P104C text_ref is "23 and 25", the day uses 23 and 25, and the model file's paragraphs are lines 23 and 25 (22 and 24 are the blanks). The plan contradicted itself (its day 104 block says 23 and 25). | Replaced with "The model's move and work paragraphs are its lines 23 and 25." |
| courses/english-language-arts-grade-5/u03-4/opener.md:12 | FIRM | other | "rotate five, 18 and seven pupils through Words, Choice reading and Evidence" contradicts plan section 6 and day 105: 25 pupils are heard during Evidence, the last five in the Words window, none in Choice reading. | Replaced with "hear 25 pupils during Evidence and the last five in the Words window." |
| u03-4.md:129-244 (days block) | SOFT | engine | The skills catch-up group is "at least 10 minutes" (ENGINES skills row), but the plan's per-day lines are silent on it while the day pages said five; fixed in the days (see the days report). The plan itself says ten. No plan change needed. | none |
| u03-4.md:115 and day 105 | SOFT | timing | Day 105 gives "four minutes to the routine" for five words and three dictation items. About 36 seconds a word plus 60 seconds of dictation fits only if brisk. The five words come from skills-sequence.csv, so the plan cannot drop one. | Lead may move the check minutes or trim words in skills-sequence.csv. |
| u03-4.md:20-22 | SOFT | other | Section 3 lists checks "written first" but the same paragraph says "Unit assessment items owned: none administered here" and then lists instruction-supplied items. Readable, but terse for a teacher. | none |

Counts: 3 FIRM, 3 SOFT (all 3 FIRM fixed).
Items whose printed task or key changed: none
Data fixes for the lead:
- handbacks.csv: add row `106,107,s03-X106,Return,0,P,<same note>`. The plan error table (row P: 106, "You remember" beside context; 107 Return) and wrongs.csv mark P for X106, but handbacks.csv holds only K for 106 to 107.
- days.csv notes for 102, 103, 104 and 105 repeat their last two sentences three times verbatim; trim to one copy each.
- days.csv 104 `shows` reads "logical order = none": no item measures logical order (X104 and X104a measure source support and revision). Either assign an item or reword the goal.
- exit slips for days 104 and 105: see the days report (print overflow; a data or baseline decision).
For the layer above (s03.md; never edited here):
- s03.md line 259 (104) prints "What change helps your reader most?" inside one response; items.csv splits it into X104 and X104a with "Why does your change help a reader?". Change the unit plan row to the item wording.
- s03.md line 260 (105) prints "Replace the plan that gives each source its own paragraph. Use all four sources. Why should your reasons come in this order?"; items X105 and X105a read "Replace the source-by-source plan with reasons in order. Group all four sources under those reasons." and "Why should your reasons come in this order?". Align the unit plan row to the items.
- s03.md line 261 (106) prints "Rewrite this opening for a reader unfamiliar with Robinson's Army work."; X106 reads "Everyone knows he led. Rewrite this opinion opening for someone unfamiliar with Robinson’s Army role. Preview two groups of responsibilities." The key signals two groups, so the item wording is the right one; align the unit plan row.
For the layers below: day faults are in the days report (all fixed except the print-fit lines, which are data).
Checked / not checked:
- Checked: plan against s03.md rows 102-106, days.csv rows (goal, kind, opens minutes), items.csv stems and keys, handbacks.csv, errors table letters, skills-sequence words and exits, every cited text line (01:34-38, 76, 80, 100, 126, 128, 238, 242, 258, 272, 350, 396, 400-404; 03:24-40; 04:30-40; 06:24-40; model lines 23-31); plan 1,600-word cap passes; pieces carry no key or answer.
- Not checked: art; texts beyond the lines cited (02 only by its role); other sections' pieces beyond their names in leans_on; the s03.md discussion tallies for 93 and 120.
The read found 3 FIRM. Fixed and re-checked: (1) plan line 18 owner list, (2) plan line 125 stale line reference, (3) opener.md rotation sentence. Each was re-read after the edit.
Checks after fixes: clean (unitplan.py check: PASS for u03-4.md; daycheck: 0 FAIL; dayshape triage: no line naming the section). The full gate prints no line for the plan or pieces.

<!-- read-hashes {"section:english-language-arts-grade-5:3.4": {"courses/english-language-arts-grade-5/u03-4/idea-to-source-chart.md": "ecdbbed27b3b627d", "courses/english-language-arts-grade-5/u03-4/opener.md": "e7b639146896e439", "courses/english-language-arts-grade-5/u03-4/opinion-folio.md": "21a1ddad74fa90d0", "courses/english-language-arts-grade-5/u03-4/word-transfer-105.md": "1593b182de9ebb5f", "docs/courses/english-language-arts-grade-5/u03-4.md": "0e98717117d9d936"}} -->
