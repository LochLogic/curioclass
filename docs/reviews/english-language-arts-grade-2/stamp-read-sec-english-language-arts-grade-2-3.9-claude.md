STATUS: PASS
Line: section english-language-arts-grade-2 3.9

Read: docs/courses/english-language-arts-grade-2/u03-9.md in full, its nine pieces (opener, cards-exits-104-108, oral-card-cycle-19, picture-cards-day-104, plan-card-day-106, poster-planning-sheet-day-105, sort-cards-cycle-18, sort-strips-day-104, written-check-sheet-cycle-18), the texts g2-u3-01, -02, -cr18, -tp18, -cr19, -bats, the unit plan lines for 104 to 108, and the days.csv, items.csv, errors.csv and handbacks.csv rows. Bare first read. The plan agrees with the unit plan and days.csv on days, kinds, goals, exits and minutes (60 + 60 on every day). Content checks out against the articles and story. Four plan faults and three piece faults were found and fixed in place; no FIRM remains.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-9.md:9, 209 | FIRM | other | "Children read at most 150 printed words a day" and "no day asks for more than 150 words" contradict the days, which have children reread whole articles 01-b to 01-e (about 150 words each) as days.csv requires | Reworded to "the student page prints at most 150 words; the articles are the sources reread in parts" (DEFAULTS caps the student page) |
| u03-9.md:11 | FIRM | other | Day 105's code W.2.6 (days.csv, the shared keyboard) is not in the plan's standards | Added the W.2.6 bullet, quote from the unit plan, day 105 |
| u03-9.md:87, 134-135, 155-157, 176 and day mirrors | FIRM | engine | Plan lines carried the same faults as the days (see days report): day 104 Together had no per-child mark, day 104 On your own asked a reread of a story children only hear, day 105 small group not from the last exit, day 107 model paragraph unnamed and exit with no work named for the other 29, day 108 Together used 01-a that children do not hold, and day 108 used a code "AO" for the wrong error | Each line rewritten to match the fixed day (R or I on a scratch sheet; choose a scene from the story heard; group flagged by day 104's exit; Bats Help Flowers at Night named, own paragraph for the stops; rest rereads quietly; fact from 01-b displayed, child finds one in own article; swapped ending) |
| u03-9.md:165 | FIRM | key | The check sheet shows the entry "edible" (A48) while A45 asked the child to spell edible: the entry gives away the spelling written earlier | Plan line: collect part 1 after A45 and A46 before the entry is given; piece written-check-sheet-cycle-18.md gets a cut or fold line |
| cards-exits-104-108.md (day 107) and plan day 107 | FIRM | one-adult | One-at-a-time exit (30 x 8 s = 240 s = 4 min, plus 1 min directions) left 29 children with no named work | Added: the rest rereads their own paragraph quietly |
| u03-9.md:64-65 | SOFT (fixed) | content | Error rows Y and AN for day 107 used washable and bendable, words the plan does not check | Changed to terribl and terribel beside terrible |
| sort-strips-day-104.md | SOFT (fixed) | other | Strips unnumbered while the day asks for marks on strips 1 to 6 | Numbered 1 to 6 (no key printed) |
| u03-9.md:197 (and days) | SOFT | other | Rotation lines say "hear three due children" while groups are chosen by need; Together on 105 to 108 repeats "Keep first-day patterns unscored" | Left; a lead call |
| u03-9.md:47 | SOFT | other | L.2.6 on day 108 is thinly taught (precise words are asked only in the exit) | Left |

Counts: 5 FIRM (all fixed), 4 SOFT (2 fixed).
Items whose printed task or key changed: none
Data fixes for the lead:
- handbacks.csv row 107,108 "cycle 18 check misses": error AO is the vowel-team error; the cycle 18 misses are endings. Change AO to Y (or AN).
- items.csv s03-A48: the draft and entry reuse A45's word edible. Optional: use another -able or -ible word (for example draft "washabel", entry "washable, able to be washed", key washable, which the unit plan used); the day now collects part 1 before the entry, so this is not required.
For the layer above:
- courses/english-language-arts-grade-2/texts/g2-u3-cr19.md header "section 3.9 reads it on 108": the unit plan (s03.md line 431, Dawn in the Garden (109)), section 3.10 day 109 (first reading, page 1 read in Teach) and section 3.9 all say first reading is 109. Change the `use`/`days` lines to 109.
- s03-X104 reuses the day 103 exit case (a moth on a pale flower, pollen on its body; s03-X103 on day 103) one day later, and s03-X106 reuses the moth and pollen words: a weaker exit (SOFT). Prefer a different animal for X104.
For the layers below: see the days report.
Checked / not checked:
- Checked: unit plan agreement, all copies of item stems and keys in section 3, piece content (strips, cards, sort cards, check sheet, oral card), story and article facts for each day, minutes of every part, child pages for keys (none printed).
- Not checked: art; the cycle 18 oral card (another section); the unit plan's other sections.
- I ran git status once by mistake (read-only, nothing else).
The read found 5 FIRM. Fixed and re-checked: (1) 150-word line in plan section 1 and section 9; (2) W.2.6 added; (3) plan day lines for 104, 105, 107, 108 aligned with fixed days; (4) check sheet collected in two parts (plan and piece); (5) day 107 exit work for the rest (plan and card piece).
Checks after fixes: clean (daycheck 0 FAIL lines; check_plans ok; dayshape triage names no 3.9 lines)

<!-- read-hashes {"section:english-language-arts-grade-2:3.9": {"courses/english-language-arts-grade-2/u03-9/cards-exits-104-108.md": "e5f5e9192efb491d", "courses/english-language-arts-grade-2/u03-9/opener.md": "5a7231494372b4e9", "courses/english-language-arts-grade-2/u03-9/oral-card-cycle-19.md": "ba74e09e15508a95", "courses/english-language-arts-grade-2/u03-9/picture-cards-day-104.md": "14ca33b5fe74f8ab", "courses/english-language-arts-grade-2/u03-9/plan-card-day-106.md": "5b9ad34006c81be9", "courses/english-language-arts-grade-2/u03-9/poster-planning-sheet-day-105.md": "02f854a47bd5711d", "courses/english-language-arts-grade-2/u03-9/sort-cards-cycle-18.md": "228efb49428c2b94", "courses/english-language-arts-grade-2/u03-9/sort-strips-day-104.md": "96a8484d704a40cd", "courses/english-language-arts-grade-2/u03-9/written-check-sheet-cycle-18.md": "6948823c4c00e829", "docs/courses/english-language-arts-grade-2/u03-9.md": "929304bdd10dc945"}} -->
