STATUS: PASS
Line: section english-language-arts-grade-4 1.5

Read cold: the section plan (u01-5.md) and all 19 pieces (opener, record, sign, source-tags, feedback, word-cards, exit-cards, exit-texts, exit-018 to 022, reading-018 to 022, quote-strips, faulty-essay, skills-paper, skills-key, inspection-cards, inspection-key, exit-key, extra-records and key). I checked every reading, exit and key against texts g4-u1-01, -02, -03 and -07. The plan was already in the KIT-20 shape: unit block 60, skills block 30, minutes sum to 90 on every day, item counts 4/7, 5/8, 4/7, 3/6, 6/10 (22/38) match items.csv, and unitplan check passes. Pieces carry no keys on child pages and the facts match the sources. Two small plan edits were needed (below), both inside u01-5.md. Verdict: PASS after fixes. The days under it were rewritten (see the days report).

| file:line | FIRM or SOFT | kind | what is wrong | exact fix |
|---|---|---|---|---|
| u01-5.md day 19 Together | FIRM (small) | page contradicts a row | Modeled speech "The reader said, “I see red.”" is word for word the P19-1 stimulus, so the model gives away practice | Changed to "The guide said, “Please wait here.”" (done) |
| u01-5.md day 21 Together | FIRM (small) | same | Modeled capitals "Mina reads Hope" matched practice row P21-2 "mina rereads hope" | Changed to "omar rereads sing-song" (done) |
| u01-5.md days 19, 21, 22 skills Warm-up | FIRM (small) | row used nowhere / warm-up names no row | s01-W21-2 had no plan home; the skills warm-ups of days 19, 21 and 22 named no row, which lesson.py fails | Added "then read replay with re-" (19), "then read play and blend replay" (21), "then read photograph and photography" (22) (done) |
| exit-018.md, exit-key.md vs s01.md:491 | SOFT | wording differs | X18-2 claim 2 reads "probably wanted children to read her poems" in data and pieces but "wanted young readers to enjoy her poems" in the unit plan | None here; see layer above |
| reading-021.md para 2 s4 | SOFT | sentence length | One source sentence is 16 words, verbatim from the text | None; verbatim source |
| exit-key.md X21 | SOFT | stretch | Linking the repeated line to "speech rhythms" asks a little more than the text states | None needed; key accepts any supported link |
| items K22-3 vs P21-1 | SOFT | near duplicate | Both ask whether a medical-training note fits "Poem features" | None; retrieval is the point |
| skills day 22 | SOFT | no free-choice slot | No Friday free choice | None |

Counts: 3 FIRM (all fixed, all small), 4 SOFT.

Items whose printed task or key changed: none.

Data fixes for the lead
- days.csv opens/opens_min/check_min for days 19 (25), 20 (20) and 22 (25) are old shape. The plan has Teach+Together = 15, 18 and 17 min. Set opens_min to 15, 18 and 17 (days 18 and 21 already match). Until then lesson.py fails days 19, 20 and 22 ("parts after the warm-up do not add to the opening's N min").
- items.csv X18-2 claim 2 stem and answer: "probably wanted children to read her poems" vs s01.md:491 "wanted young readers to enjoy her poems". Choose one.
- handbacks.csv row 14→19 has where=Reread; the plan puts the P14 hearings (children 16 to 20) in On your own, minutes 1 to 5.

For the layer above
- s01.md field-6 "Parts:" lists for days 18 to 22 (about lines 614 to 618) are old shape and disagree with the section plan and the new days.
- d023 (u01-6, not mine) never hands back the day 22 items s01-X22-2, P22-1, P22-2, R11 and the four P22 word rows (8 FAIL lines named under d022).

For the layers below
- None. The day pages now follow the plan part for part.

Checked / not checked
- Checked: plan, all pieces, facts against four source texts, items.csv and handbacks.csv rows for these days, minute sums, item counts.
- Not checked: art, anything outside this section, other sections' pages.

The read found 3 FIRM. Fixed and re-checked:
1. Day 19 modeled speech sentence no longer equals the P19-1 stimulus.
2. Day 21 modeled capitals no longer equal the P21-2 stimulus.
3. Skills warm-ups of days 19, 21, 22 now carry the rows (W19, W21-2, W22) the pages use.

Checks after fixes
- unitplan check: PASS for u01-5.md.
- dayshape triage: no lines for days 18 to 22.
- daycheck u01-5: 11 FAIL lines remain, none fixable inside this section: 3 days.csv opens_min (days 19, 20, 22) and 8 d023 hand-back lines.

<!-- read-hashes {"section:english-language-arts-grade-4:1.5": {"courses/english-language-arts-grade-4/u01-5/exit-018.md": "9d4816f369b76e09", "courses/english-language-arts-grade-4/u01-5/exit-019.md": "e153a1d4a6a7a3ba", "courses/english-language-arts-grade-4/u01-5/exit-020.md": "84af5a18afaf2a05", "courses/english-language-arts-grade-4/u01-5/exit-021.md": "0975dcfdf588899c", "courses/english-language-arts-grade-4/u01-5/exit-022.md": "40f7da763b0565a0", "courses/english-language-arts-grade-4/u01-5/exit-cards.md": "0cc75b66a1eb8222", "courses/english-language-arts-grade-4/u01-5/exit-key.md": "c07613da9fec5bfc", "courses/english-language-arts-grade-4/u01-5/exit-texts.md": "40028f8d765498d0", "courses/english-language-arts-grade-4/u01-5/extra-records-key.md": "74a428169a679abe", "courses/english-language-arts-grade-4/u01-5/extra-records.md": "1fa3202e361f84dc", "courses/english-language-arts-grade-4/u01-5/faulty-essay.md": "8d724b0ceafd55c9", "courses/english-language-arts-grade-4/u01-5/feedback.md": "40cf5b39e28d1992", "courses/english-language-arts-grade-4/u01-5/inspection-cards.md": "32cd8fb302bdaf26", "courses/english-language-arts-grade-4/u01-5/inspection-key.md": "f4138917fff9d462", "courses/english-language-arts-grade-4/u01-5/opener.md": "d103f9746d954fe4", "courses/english-language-arts-grade-4/u01-5/quote-strips.md": "2d006ab8b2f57c71", "courses/english-language-arts-grade-4/u01-5/reading-018.md": "3b85c41e1639e23a", "courses/english-language-arts-grade-4/u01-5/reading-019.md": "36f296bfc612feb4", "courses/english-language-arts-grade-4/u01-5/reading-020.md": "7d4215719780f111", "courses/english-language-arts-grade-4/u01-5/reading-021.md": "2be5d5dd856362f0", "courses/english-language-arts-grade-4/u01-5/reading-022.md": "4a3c1b8e2edce0d2", "courses/english-language-arts-grade-4/u01-5/record.md": "97c06b13dcd40ee0", "courses/english-language-arts-grade-4/u01-5/sign.md": "8a548990b5bf8f42", "courses/english-language-arts-grade-4/u01-5/skills-key.md": "3797f2c4c72b446f", "courses/english-language-arts-grade-4/u01-5/skills-paper.md": "07360da01e900be0", "courses/english-language-arts-grade-4/u01-5/source-tags.md": "b1276de0a95e967a", "courses/english-language-arts-grade-4/u01-5/word-cards.md": "f0bfe7943e544e8e", "docs/courses/english-language-arts-grade-4/u01-5.md": "109e2e2124459174"}} -->
