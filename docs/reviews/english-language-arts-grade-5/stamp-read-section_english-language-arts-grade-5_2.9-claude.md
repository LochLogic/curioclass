STATUS: PASS
Line: delta section:english-language-arts-grade-5:2.9
RIPPLE: none (no day 77 to 83 page names either word, so the folio inventory's 80L1 to L4 lines are unaffected)

Tree fx-e5u2c. The parent diff is the s02.md Foundations swap of regionality for originality. The own diff is one line, u02-9.md line 80, row 80L, whose wrong answer is now "Reading original for originality (AD)." I checked it against:
- section 2.8 (u02-8.md line 39, "Wrong: original for originality (AD)")
- the s02.md row 80 at line 345, which is word-neutral, with AD meaning a sound approximation
- items s02-A80L1 to L4, which name statistician and originality. A80L4 says "-ity is a noun ending in originality"
- wrongs.csv lines 461, 462 and 464
- the 80L1 to L4 lines of the folio inventory

Everything agrees, and no section 2.9 file names regionality. daycheck u02-9: 0 FAIL. unitplan.py check: all PASS.

The wording question: the 80L row now reads "Reading original for originality (AD)" and then "Shape: Inspect original and corrected word evidence." A80L2 says "Keep the original connected reading", and A80L3 says "Spell statistician and originality from the original dictation." In every case "original" means the first, day 75 record, as it does across this section (80P, 80U, 80W). Because these are rubric lines, the word being scored now sits beside "original" in its other sense. A teacher still parses them correctly, especially as the row reads "Reading original for originality" and then "Inspect original and corrected word evidence". So this is not a real fault, and I did not reword the plan. Optional SOFT polish for the plan: "Inspect first and corrected word evidence." Optional polish in data is listed below.

| File:line | Severity | What | Fix |
|---|---|---|---|
| docs/courses/english-language-arts-grade-5/u02-9.md:80 | none | Swap correct and consistent with 2.8, s02 and data | n/a |
| docs/courses/english-language-arts-grade-5/u02-9.md:80 | SOFT | "Inspect original ... evidence" sits beside "original for originality". Still clear. Optional: "Inspect first and corrected word evidence" | not FIXED (not a fault) |
| data/plans/english-language-arts-grade-5/wrongs.csv:463 | SOFT (data) | s02-A80L3 wrong still "Writes regional without the ending." | data fix below |

For the layer above: none.

Data fixes for the lead:
- data/plans/english-language-arts-grade-5/wrongs.csv:463 (s02-A80L3): "Writes regional without the ending." -> "Writes original without the ending.", to match items.csv:415.
- Optional SOFT polish, items.csv:414 (s02-A80L2): "Keep the original connected reading." -> "Keep the first connected reading." This is in all three text columns.
- Optional SOFT polish, items.csv:415 (s02-A80L3): "from the original dictation" -> "from the day 75 dictation". This is in all three text columns.

<!-- read-kind delta -->
<!-- read-hashes {"section:english-language-arts-grade-5:2.9": {"courses/english-language-arts-grade-5/u02-9/folio-inventory.md": "49015a9512807c5d", "courses/english-language-arts-grade-5/u02-9/opener.md": "e7de5d9827cd8f71", "courses/english-language-arts-grade-5/u02-9/publication-page.md": "a9b75f5d00a9c71a", "courses/english-language-arts-grade-5/u02-9/reading-leaves-79.md": "26f129a0b8bc8765", "courses/english-language-arts-grade-5/u02-9/research-b1-78.md": "a40feba923de68de", "courses/english-language-arts-grade-5/u02-9/research-b2-78.md": "f502706b79c76fd6", "courses/english-language-arts-grade-5/u02-9/research-b3-78.md": "d5c3afd9789b2b2a", "courses/english-language-arts-grade-5/u02-9/research-folio-78.md": "11fdd5700cb4c83c", "docs/courses/english-language-arts-grade-5/u02-9.md": "fa6911cdbda22cd7"}} -->
