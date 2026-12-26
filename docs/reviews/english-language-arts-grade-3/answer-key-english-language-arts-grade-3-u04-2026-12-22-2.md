# Blind key read: English language arts grade 3, unit 4, changed items (2026-12-22, read 2)

Run: english-language-arts-grade-3-u04-20261222-3. Items: 35. Solved cold: 34. Exposed: 1 (s04-A54). Unsolved: none.

## Verdict

One item has a blocking fault: s04-X135. The other 33 cold items agree with their keys. s04-A54 agrees too, but its answer was seen first, so another new reader should solve it.

## Exposure

- **s04-A54** (explain channel from the sentences, before the glossary). Two pages shown by `view` print "a path carrying water": courses/english-language-arts-grade-3/u04-5/d139.md and courses/english-language-arts-grade-3/texts/g3-u4-c137.md. I had both open before I wrote the answer. That also broke the direction to answer s04-A54 to s04-A56 before reading the part headed Glossary.
- s04-A55 is not marked exposed. The same glossary prints "Blocked, stopped from passing", which is one part of its answer. It does not print a meaning for unblocked.
- s04-A56 has nothing in the glossary.

Files opened before reveal: docs/pipeline/briefs/key-read.md, the two job files, the directions file, packet.md, answers.csv, and these pages by `view`: texts g3-u4-p131, g3-u4-p135, g3-u4-p154a, g3-u4-p154b, g3-u4-03, g3-u4-c137; pages d137, d138, d139, d147, dictation-sheet, p154a, p154b.

## Blocking

| Item | What is wrong | Exact change | Made in |
|---|---|---|---|
| s04-X135 | The key's answer is "Watch carefully, or check." and its first step accepts check. The partly sample is "Check it.", so a right answer is scored only partly right. | samples, middle cell: change "Check it." to "They see the gauge." That names looking, but not watching over time. | data |

## Small

| Item | What is wrong | Exact change | Made in |
|---|---|---|---|
| s04-X141 | The step names only the first note, so a reply built on the second note ("a new lid keeps dirt out") could look incomplete. Either note supports the opinion. | steps: change "uses the notes (a cracked lid lets dirt in)" to "uses a note (a cracked lid lets dirt in, or a new lid keeps dirt out)" | data |
| s04-A52 | The partly sample "Paragraph 2 says what happened next." is a thin time link. It is only partly right because it never says what paragraph 1 told, but a marker may waver. | samples: "Paragraph 2 tells about the rain." would be a clearer partly answer. Optional. | data |
| s04-A21 | text_ref says the plurals are written "in a fresh sentence frame". The question asks for two words and prints no frame. | text_ref: "the child's written plural forms" | data |
| s04-A7, s04-A8 | The questions say P131A and P131B. The sheet heads the passages "A. The Repair List." and "B. The Check List.", and side 1 is headed "Sheet 131A". A child can work it out, since only two passages are printed. | d131.md, headings: "P131A. The Repair List." and "P131B. The Check List." | page |
| s04-X147 | The packet names no printed page for this item. The slip is printed in u04-7/cards-exits-146-149.md, and its words match. A filing gap only. | none needed in the item | tool |

## End items s04-A49 to s04-A57

- Each question is truly asked: the day 137, 138 or 139 practice item has the same words, code, answer, steps and samples as its end item. The one difference is s04-A54, whose practice twin adds "on your day 137 page".
- The line numbers in the stems match the printed sheets: day 137 lines 7 to 10, day 138 lines 6 to 8, day 139 lines 5 and 6.
- It is clear to the teacher. The day 154 page says the answers were written on days 137 to 139, children tick each record, and nothing new is written. The child's sheet says "Write nothing new."

## My errors, and what was not checked

- My own errors against the keys: none.
- Samples: apart from s04-X135, no partly sample fully answers its question, and the order is meets, partly, not in every row.
- Not checked: items outside this run, facts against outside sources, the rest of the unit's reuse rules (a full read only), and pictures (none in this run).
- Before the packet I also ran `keyread.py status`, which the brief does not list. The part I saw named other courses only and printed no answers.
