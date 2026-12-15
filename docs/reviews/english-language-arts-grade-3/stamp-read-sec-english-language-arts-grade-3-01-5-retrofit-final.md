STATUS: PASS
Line: section english-language-arts-grade-3 1.5

Section 1.5 (days 20 to 25) plans a grouped informative paragraph from a model and notes, drafts, revises, checks it on day 24 and responds on day 25. FIRM fixed: the day 20 model and note strips stated things the article does not (boats "the best way to travel", reference books, roads as a project), and the plan called day 28's explanation unscored where s01.md and days.csv score it.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/english-language-arts-grade-3/u01-5/note-strips-and-frame-day-20.md:26 | FIRM | content | Strip 8 "Roads were one of those projects": outside fact; Plan A notes not source-true. | Strip 8 now Kentucky; notes 1 to 8 rewritten from g3-u1-05 (rain, school books, flat floors, stories, boat, computer, shallow water, solar panels). (done) |
| docs/courses/english-language-arts-grade-3/u01-5.md:21, 32, 227 | FIRM | consistency | Says day 28 explanation is unscored practice; s01.md and days.csv score it. | Say scored on day 28. (done) |
| docs/courses/english-language-arts-grade-3/u01-5.md:5 | SOFT | plan form | "## Header" empty; planned questions lost their "?". | Lead: restore across unit 1 plans. |

Counts: FIRM 2 (fixed), SOFT 1.

Retrofit verdict per day: see the days report.

Items whose printed task or key changed: none printed; the day 20 model text on the student page changed.

Data fixes for the lead:
- d020 model still differs from texts/g3-u1-mod1; print mod1 and adjust K20-1, or update mod1.
- s01-K20-3, K20-4 text_ref "solar panels on the roofs" not in the article.
- skills-sequence day 22 SK22 exit and day 23 use misplace, a day 30 word.

For the layer above: reserve list vs CSV (see 1.3).

For the layers below: print a checked model text as filed; never re-draft it.

Checked / not checked: plan fields 1 to 11, opener and every piece against s01.md, the texts as cited and the skills sequence; minutes; engine shape. Not checked: art files, Chrome sides.

The read found 2 FIRM. Fixed and re-checked:
1. Note strips and Plan A notes source-true.
2. Plan lines 21, 32, 227: day 28 scored.

Checks after fixes: `python3 -X utf8 scripts/dayshape.py report --course english-language-arts-grade-3 --verbose` and `--plans --verbose` name no unit 1 day or plan. `python3 -X utf8 scripts/lesson.py check` gives 0 failure(s) for every page under u01-5/; NOTEs only (respond groups not named for some end-item errors). Parts re-added to 90 minutes per day; Unit 60 and Skills 30 on teaching days.

<!-- read-hashes {"section:english-language-arts-grade-3:1.5": {"courses/english-language-arts-grade-3/u01-5/audit-card-day-24.md": "7cb43582b9be3667", "courses/english-language-arts-grade-3/u01-5/cards-exits-20-25.md": "67a6f1aa87d5220d", "courses/english-language-arts-grade-3/u01-5/day-25-picture-and-graph-art-spec.md": "f07294f57d216764", "courses/english-language-arts-grade-3/u01-5/note-strips-and-frame-day-20.md": "e91cf94a499f11d4", "courses/english-language-arts-grade-3/u01-5/opener.md": "9a65340e92298d1a", "courses/english-language-arts-grade-3/u01-5/repair-cards-day-25.md": "d036783aa3c9f376", "docs/courses/english-language-arts-grade-3/u01-5.md": "b390a8dd0d88e77a"}} -->
