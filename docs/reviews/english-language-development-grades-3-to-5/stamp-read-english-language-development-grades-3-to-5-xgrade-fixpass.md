STATUS: PASS
Line: delta for ss english-language-development-grades-3-to-5 (fixes from the ELD cross-grade scope read)

Fixes from the ELD cross-grade scope read (docs/reviews/scope-group-eld-2026-12-11.md, finding 2 and two SOFTs). days.csv: the codes cells of 184 rows now mark the ids a year only carries with `~`, as eld.csv gives them: grade 4 days 161 to 320 write the cluster 4-5 content ids (LA, MA, SC, SS) as ~ids (grade 5 owns them), grade 5 days 321 to 480 write the SI 4-12 ids as ~ids (grade 4 owns them), including the course-level check days 232, 233, 303, 304, 406, 407, 458 and 459. No id, goal, kind, assess or note changed. scope-and-sequence.md: the stale "Held on C11" banner is dropped (the scope is final-read green, later.csv L159 closed), and a stray period is removed from the course name in 25 Host bullets (E.LA, S.cience, S.ocial studies, M.ath).

RIPPLE: yes (units 9 to 25 copy the changed codes into their day lists and check-item tables, fixed with them; units 1 to 8 take parent-change deltas)

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| none | | | | |

Counts: 0 FIRM, 0 SOFT.

<!-- read-hashes {"ss:english-language-development-grades-3-to-5": {"data/plans/english-language-development-grades-3-to-5/days.csv": "ceb680395b1dfb5a", "docs/courses/english-language-development-grades-3-to-5/scope-and-sequence.md": "68bce65b0634ffa4"}} -->
<!-- read-kind delta -->
