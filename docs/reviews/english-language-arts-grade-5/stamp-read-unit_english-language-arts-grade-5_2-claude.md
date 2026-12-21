STATUS: PASS
Line: delta unit:english-language-arts-grade-5:2
RIPPLE: none (sections 2.8 and 2.9, which carry the swapped word, are read in this same pass; days 75 and 76 have no pages yet)

Tree fx-e5u2c. The earlier report at this path is kept as unit_english-language-arts-grade-5_2.prev1.md; it and _2b.md already covered the other hunks in the own diff (day 45 pair, days 52, 56 and 60 rows, packet E folds, 53A, 53C, 54C, 54G). The only new change is in the Foundations paragraph of s02.md, line 86. The hidden day 75 long word "regionality" ("Regionality shaped how each town named the bird") is now "originality" ("The judges praised the originality of her kite design"). I checked the swap against the plan, cards and data. originality is o-rig-i-nal-i-ty, six syllables, said uh-rij-uh-NAL-ih-tee. It is built as origin + -al + -ity, and the stress moves from o-RIG-i-nal to o-rig-i-NAL-i-ty. That suits the Foundations sequence: week 13 suffixes and stress shifts, then week 14 four- and five-syllable words, so a six-syllable word on day 75 is a fair stretch. The base, original, is common, but the -ity form does not appear anywhere earlier in the grade 5 course. The plan's "check prior word logs; a known word supplies review evidence" rule still covers a pupil who knows it. The sentence suits grade 5. Its context, judges praising a design, supports the meaning "new and not copied" without defining the word, which is what a connected-reading card needs. The unit sentence matches sentence-card-75.md word for word, apart from the final period the paragraph's own style leaves off. It also matches u02-8.md line 40, ledger.csv line 754 and items s02-P75WS/WI/WC/WM and A80L1 to L4. Line 345 (row 80) is word-neutral and still agrees. Nothing in s02.md, any section plan or any course page still names regionality. Two stale strings remain in data/ wrongs.csv (below). unitplan.py check: all PASS. Verdict: correct and consistent.

| File:line | Severity | What | Fix |
|---|---|---|---|
| docs/courses/english-language-arts-grade-5/s02.md:86 | none | Swap correct: originality and its sentence match cards, section plan and data | n/a |
| data/plans/english-language-arts-grade-5/wrongs.csv:463, 505 | SOFT (data) | Still say "regional" for the dictation wrong answers | data fix below, not FIXED |

For the layer above: none.

Data fixes for the lead:
- data/plans/english-language-arts-grade-5/wrongs.csv:463 (s02-A80L3): "Writes regional without the ending." -> "Writes original without the ending." (items.csv:415 already says this)
- data/plans/english-language-arts-grade-5/wrongs.csv:505 (s02-P75WS): "statistishun; regional" -> "statistishun; original" (items.csv:456 already says this)
- build/lessons/english-language-arts-grade-5/u02-8/word-card-75-student.html and sentence-card-75-student.html still print regionality. They are build output, so a rebuild clears them. Not a source fault.

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-grade-5:2": {"docs/courses/english-language-arts-grade-5/s02.md": "28dc2b5cc4e6bb86"}} -->
