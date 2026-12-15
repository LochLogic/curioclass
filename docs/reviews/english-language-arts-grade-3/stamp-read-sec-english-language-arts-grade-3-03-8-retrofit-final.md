STATUS: PASS
Line: section english-language-arts-grade-3 3.8

Read in full: docs/courses/english-language-arts-grade-3/u03-8.md and its seven pieces (cards-exits-108-113, g110-sheet, g112-sheet, opener, peer-question-card, scene-audit-card, scene-plan-card), against s03.md (113 rows and timing, G110 and G112), days.csv 108 to 113, skills-sequence 108 to 112, items.csv and the script g3-u3-03. The Unit block is a `writing` run ("Run: d108 to d112, writing", Phase lines), On your own 25, 31, 33, 26, 32 (147 of 300 minutes, 49%); day 111 puts Partners before On your own with its reason ("the writer needs a real reader's question"); every Together carries `Show: boards` and a move. Day 113 is the 40-minute portfolio audit (10 + 20 + 40 + 12 + 8, as s03). Two FIRMs found in field 3, both fixed: the E108 entry had the teacher read the strip aloud with the pause (the answer acted out), and the E110 key printed a stray period after the closing quotation mark on a punctuation item.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-8.md:38 | FIRM | key | E108: "The teacher reads it aloud with a pause and does not say the bracket" acts out the answer to "what does a reader's voice do at the bracket" (L.3.3b), and the strip differed from items.csv s03-X108. | Fixed: strip as items.csv ("[Wren pauses.] Wren: Did you take the mittens?"), "The teacher reads only the question aloud; children read the strip silently." |
| u03-8.md:97 | FIRM | key | Day 108 exit line: "read it aloud twice" on a bracket strip either voices the bracket or acts the pause. | Fixed: "Read only its question aloud twice; children read the script line silently, so the bracket is neither voiced nor acted". Same change in d108. |
| u03-8.md:42 | FIRM | key | E110 key: Then he said, "Let us measure it.". (a period after the closing mark) on the L.3.2c dialogue-punctuation item; items.csv has no stray period. | Fixed: Then he said, "Let us measure it." |
| u03-8.md:183 | SOFT | engine | Day 112 Skills On your own becomes the G112 record (2 minutes reading, 5 minutes G112, then "one written line" in 7 minutes); the engine's solo part is the text set or a sort. | Keep the G112 record in the Unit block's 32 solo minutes and give the Skills solo part back to reading or a sort. |

Counts: 3 FIRM, 1 SOFT.
Items whose printed task or key changed: none (plan copies of s03-X108 and s03-X110 brought into line with items.csv; the items are unchanged)
Data fixes for the lead: items.csv s03-X109b and s03-X110b: `check` practice to exit (as s03-X117b and s03-X118b are), or give each Exit box its own strip. lesson.py's copied-exit gate fails d109 and d110 because each exit shares its invented strip with a "practice" row; the days and plan are right.
For the layer above: none
For the layers below: d108 exit read-aloud (FIRM, fixed); copied-exit FAIL on d109 and d110 (data only).
Checked / not checked:
- Checked: run and phase lines, floors over the run, the 111 order swap and reason, Show moves, keys E108 to E113 against items.csv (script), the 113 audit minutes (8 + 8 + 3 + 3 + 4 + 4 + 5 + 5 = 40), Pond Voices readers 6 to 30 across 108 to 112 (five a day, 3-minute turns, 15 minutes on one recorder), skills rows 108 to 112.
- Not checked: printed sides; EL base lessons.
The read found 3 FIRM. Fixed and re-checked: 1. u03-8.md field 3 E108 strip and read-aloud line; 2. u03-8.md Day 108 exit line, and d108.md:74, question-only read-aloud; 3. u03-8.md field 3 E110 key period. Keys script re-run: no mismatch; dayshape and lesson.py re-run.
Checks after fixes: clean for the plan (dayshape --plans names no 3.8 day)

<!-- read-hashes {"section:english-language-arts-grade-3:3.8": {"courses/english-language-arts-grade-3/u03-8/cards-exits-108-113.md": "d6b387da6074f990", "courses/english-language-arts-grade-3/u03-8/g110-sheet.md": "bcfd4ee1de98a0c4", "courses/english-language-arts-grade-3/u03-8/g112-sheet.md": "80f8b8a6f3e4a132", "courses/english-language-arts-grade-3/u03-8/opener.md": "8d8129776a804853", "courses/english-language-arts-grade-3/u03-8/peer-question-card.md": "a831d75673f747cc", "courses/english-language-arts-grade-3/u03-8/scene-audit-card.md": "4e14674621e5b533", "courses/english-language-arts-grade-3/u03-8/scene-plan-card.md": "198a81d5757c0c1c", "docs/courses/english-language-arts-grade-3/u03-8.md": "605e1fced3c4810c"}} -->
