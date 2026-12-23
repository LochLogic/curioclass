STATUS: PASS
Line: section english-language-arts-grade-4 2.7

Read cold: the section plan docs/courses/english-language-arts-grade-4/u02-7.md in full, its two pieces (opener.md, folder-audit.md), the texts the days use (g4-u2-p74, g4-u2-04 2A/3B and About this adventure, g4-u2-03 A and B with Reference card A, g4-u2-01 Overview and Camouflage and mimicry, g4-u2-v, g4-u1-07/08 for day 80), the shared blanks the exits use (u02-1/analysis-strip, u02-5/dictation), against s02.md (fields 2 to 10, the day 74 to 76 component tables, field 7), days.csv rows 74 to 77 and 80, and the items, wrongs, handbacks, materials, sources and skills-sequence rows they name. The plan matches the unit plan and data on days, kinds, codes, owned components (D74a to m, D75a to q, D76a to g, X74, X74-end, X75; 45 rows, 35 text-dependent, as its inventory says), minutes, hand-backs, keys and texts. P74 facts agree with the checked hagfish background in sources.csv. Three hard faults were found and fixed: two quotations of data that did not match the data, and a day 77 part that called partner rereading an exit ticket. Verdict as found: FAIL; after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-4/u02-7.md:37 | FIRM | other (copy of data) | D74g Shape quotes the two prompts as "What do the arrows and labels add to paragraph 1?" and "What does the talk add about why the predator pulls away?"; items.csv s02-A74g and s02-A74g-oral (and s02 field 5) read "What do the arrows and animal labels add to paragraph 1?" and "What does the heard explanation add to paragraph 1 about why the predator withdraws?" | Replaced both quotations with the item wording (done). |
| docs/courses/english-language-arts-grade-4/u02-7.md:269 | FIRM | other (contradicts data) | Field 11 says the P74 background s02-text-18 "remains at browser check in sources.csv"; sources.csv s02-text-18 is "checked: 2026-12-15", with s02-p74-flow and s02-p74-film also checked. | Now reads: "The P74 background for the release path, water flow and withdrawal is checked in sources.csv: s02-text-18, s02-p74-flow and s02-p74-film." (done) |
| docs/courses/english-language-arts-grade-4/u02-7.md:245 | FIRM | engine | Day 77's last part is "Exit ticket: Partner rereading", yet it is paired reading with no item and the same line says "No ... new graded exit". The label claims an I4 exit that no child does alone. The real exit (one audience change) sits in Gallery. | Renamed to "Partners: Partner rereading" (done; day 77 renamed to match). The missing exit row is a data fix (days report). |
| u02-7.md:124, 192 (skills-sequence.csv day 74, 75) | SOFT | rule4 | Day 74 Together reads "visualize" in full and checks its seeing sense; the day 74 Skills exit asks for the parts and sense of "visualized". The day 75 analysis word "revisit" was the day 74 spelling word "revisited". The plan copies data faithfully. | Data fix (see below). |
| u02-7.md:77 to 89 (s02 field 5) | SOFT | other | X74 and X74-end are answered on 3B's first and last prose paragraphs, which print the right order ("Later, the dark cloud thinned. Eli looked at the open patch.") and the closing the X74-end key paraphrases ("Zara closed her notebook..."). Both exits can be passed by copying. The unit plan sets this pairing. | For the layer above. |
| u02-7.md:192 | SOFT | timing | Word and meaning regrouping 10 min: 5 min hold the X73 size/visible inspection (about 1.5 min) plus the vis routine on five words (about 1.5), the boards scan with a possible remodel (about 1), and dictation of two words and a sentence with a dictionary check (about 2): about 6 to 7 min of content in 5. The other 5 are the X73 correction (handbacks row 73 to 74, 5 + 5). | Drop "check against a dictionary" from the regrouping dictation, or let the lead shorten the X73 inspection in handbacks. |
| courses/english-language-arts-grade-4/texts/g4-u2-p74.md (Sources) | SOFT | other | The text record cites only the 2011 Zintzen PDF, marked as never opened ("browser check"). The checked replacements s02-text-18, s02-p74-flow and s02-p74-film are not named there. This is not a 2.7 file, so it was not edited. | The texts owner adds the three checked sources to the record's Sources. |
| u02-7.md:7 | SOFT | other | The header covers days 74 to 77. Day 80 (unit C, course-check respond) sits in this folder and its leans_on names u02-7.md, but no plan, here or elsewhere, holds a day 80 block. | For the layer above. |

Counts: 3 FIRM, 5 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- skills-sequence.csv day 74 together_words: "vision; visual; visualize; visible; invisible" -> "vision; visual; visitor; visible; invisible" (any vis word other than the exit's visualized). Then the u02-7.md:192 list and d074.md:60 change to match.
- items.csv s02-A75n answer, steps and samples: "fulfils" -> "fulfills" (US spelling).
- Day 77 exit row: see the days report (s02-X77).
For the layer above:
- s02 field 5, s02-X74 and X74-end source "g4-u2-04, 3B, first and last prose paragraphs": these paragraphs state the X74 order and the X74-end closing word for word, so the exits test copying. Change the source to a 3B span that does not print the answer (for example the two dialogue paragraphs plus the arrows paragraph), or write draft sentences whose fitting link and close must be inferred. Evidence: g4-u2-04 lines 119 and 129.
- Course check C (days 78 to 80) has no section plan. Day 80 was written in u02-7/ against its days.csv row and items alone. Either a check-C plan is written, or the scope names where day 80's plan block lives.
- Day 77 has no exit item (days.csv exit blank; u02-7 field 6 "No repeat D44l or new graded exit"), while ENGINES.md's respond engine and plan.py ask for one. The owner decides whether s02/the scope adds the ungraded audience-change exit as a row (data fix in the days report).
For the layers below:
- Day 77: daycheck FAIL "no exit question in items.csv". Its Tomorrow had not acted on the audience-change line. Tomorrow is fixed and the part is renamed; the row stays a data fix.
- Day 80: the independent correction had no day 78/79 reading leaves to reread (fixed).
Checked / not checked:
- Checked: every plan field against s02 and days.csv; every quoted prompt and key against items.csv; hand-backs; skills-sequence words; the P74 facts and sources.csv status; the inventory count (45 rows, 35 text-dependent); the opener and folder audit pieces; the texts' cited paragraphs.
- Not checked: the earlier-section pieces the days lean on (u02-1, u02-3, u02-4, u02-5 records), beyond confirming that they exist; the error register as a whole; the source websites (not opened).
The read found 3 FIRM. Fixed and re-checked:
1. u02-7.md:37: D74g prompts now quote items.csv s02-A74g and s02-A74g-oral word for word.
2. u02-7.md:269: the P74 background status now matches sources.csv.
3. u02-7.md:245 (and d077.md:61): "Exit ticket: Partner rereading" renamed "Partners: Partner rereading".
daycheck.py after fixes: FAIL day 77: no exit question in items.csv (a data fix; the plan names no exit for 77, in agreement with days.csv). No plan check line names this section otherwise. dayshape.py names none of these days.

<!-- read-hashes {"section:english-language-arts-grade-4:2.7": {"courses/english-language-arts-grade-4/u02-7/folder-audit.md": "2a9a09696c47d7c1", "courses/english-language-arts-grade-4/u02-7/opener.md": "f59ea2cd93b96070", "docs/courses/english-language-arts-grade-4/u02-7.md": "d18a6380fe531403"}} -->
