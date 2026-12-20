STATUS: PASS
Line: delta ss:social-studies-grade-2

Day 66's goal in data/plans/social-studies-grade-2/days.csv changed from "most of them Chinese" to "about a third of them Chinese, were held for weeks, months, and for some people up to two years, because a law kept most Chinese people out; what they said". I read rows 64 to 68, the row 66 `shows` cell, scope-and-sequence.md lines 138 to 160 (unit 5 topics, order, assessment and sensitivity lines), and sources.csv row 66B. I checked the fact against the Angel Island Immigration Station Foundation (aiisf.org/history and aiisf.org/vault/bythenumbers, read 2026-12-19). About 300,000 people were detained, Chinese immigrants were "one-third of all detained individuals" (100,000), and Chinese immigrants were held three weeks to three months on average. The longest known holds were 756 days (25 months) and 600 days (20 months). The 1882 Exclusion Act "halted nearly all Chinese labor immigration". So "about a third", "weeks, months" and "a law kept most Chinese people out" are right and suitable for grade 2. "Up to two years" rounds the 25-month longest hold slightly down, which is acceptable at grade level. The `shows` cell splits the new goal exactly: its seven segments rejoin to the goal text and point to s05-X66 and s05-X66b, which exist in d066.md. The scope and sequence line 159 ("weeks, months, and for some up to two years") agrees. No line in the scope and sequence carries the old claim. `scripts/unitplan.py check social-studies-grade-2` printed PASS on every file. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/plans/social-studies-grade-2/days.csv day 66 goal | SOFT | precision | The AIISF longest known hold is 756 days, a little over two years, so "up to two years" slightly understates it. The cards say "about two years", which matches better. | Optional: "for some people about two years". |
| data/plans/social-studies-grade-2/sources.csv:221 note | SOFT | stale note | The 66B check note still says the plan's "most of them Chinese" is not supported. This is accurate history, but the plan no longer says it. | Optional for the lead: add "(fixed 2026-12)" to the note. |

Counts: 0 FIRM, 2 SOFT.
Data fixes for the lead: optional only: "about two years" in the day 66 goal; date the sources.csv 66B note.
For the layers below: none. No u05-*.md or courses/social-studies-grade-2/u05-*/ page says "most of them Chinese". u05-3.md:14 states the one-third figure and that no page says "most"; cards-day-66.md, d066.md and opener.md say "longer than others", "weeks and months, and a few people about two years".
Fixed and re-checked: none

<!-- read-hashes {"ss:social-studies-grade-2": {"data/plans/social-studies-grade-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "ea0bc1658cd52e55", "docs/courses/social-studies-grade-2/scope-and-sequence.md": "42d1cdce8ee85c0b"}} -->
