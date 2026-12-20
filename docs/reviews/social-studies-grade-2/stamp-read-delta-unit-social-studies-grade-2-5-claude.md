STATUS: PASS
Line: delta unit:social-studies-grade-2:5

In docs/courses/social-studies-grade-2/s05.md, the day 66 row of the day list (line 192) now carries the new goal: "about a third of them Chinese, were held for weeks, months, and for some people up to two years, because a law kept most Chinese people out". I read that row against days.csv day 66, which matches word for word. I also read every Angel Island or Chinese line in s05.md: line 95 (the day 66 item, "A law kept most Chinese people out, so officers held Lin for months"), line 116 (the day 66 target, "why a newcomer was held on Angel Island and what a law did"), line 165 (AIISF history and Sixteen Questions sources) and line 177 (sensitivity study). None of them restates the share, and none disagrees with "about a third". I checked the fact against the Angel Island Immigration Station Foundation's By the Numbers and history pages. Chinese immigrants were one third of all detained (100,000 of about 300,000), the longest known holds were 756 and 600 days, and the Exclusion Act halted nearly all Chinese labor immigration. The change is right. I also read docs/courses/social-studies-grade-2/u05-3.md (lines 14, 53, 110, 162) and courses/social-studies-grade-2/u05-3/ (cards-day-66.md, d066.md, opener.md, cards-nations-64.md, d067.md). They agree: Chinese newcomers were held longer than others, for weeks and months and a few about two years, and the law kept most Chinese people out. None says "most of them Chinese". `scripts/unitplan.py check social-studies-grade-2` printed PASS on every file. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-2/s05.md:192 | SOFT | precision | "Up to two years" slightly understates the 756-day longest hold. The pages say "about two years". | Optional, and only together with the days.csv goal: "for some people about two years". |
| courses/social-studies-grade-2/u05-3/opener.md:12 | SOFT | completeness | The day 66 summary says "held for weeks and months" and omits the up-to-two-years length that the scope and sequence line 159 says to tell. Line 25 and the cards and d066.md give the length, so this is not wrong. | Optional: "...held for weeks and months, a few about two years." |

Counts: 0 FIRM, 2 SOFT.
Data fixes for the lead: none
For the layers below: none say "most of them Chinese". Optional: opener.md:12 could add "a few about two years".
Fixed and re-checked: none

<!-- read-hashes {"unit:social-studies-grade-2:5": {"docs/courses/social-studies-grade-2/s05.md": "63174998aeda7f54"}} -->
