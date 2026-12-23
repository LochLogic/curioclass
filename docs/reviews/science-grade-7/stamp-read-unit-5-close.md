STATUS: PASS
Line: delta unit:science-grade-7:5
RIPPLE: none

Second read, at commit b6dbd8437. 0 FIRM, 0 SOFT. The first read, at 1bfdf6827, failed on the day list.

## The first read's faults, in docs/courses/science-grade-7/s05.md

| Line | Now |
| --- | --- |
| Day list, ten old notes (FIRM) | Fixed. A script compared goal, codes, kind and note for all 32 days (97 to 128) with days.csv. None differs. |
| :19, closing day | Fixed. Day 128 answers the question after the last arrow on day 126, as the pages do. |
| :49, unit 6 readiness | Fixed: "three-part question", which matches s06-R1 (a) to (c). |
| :84 and :95, E2 feedback | Fixed. Written on day 123, handed back and revised on day 124, before scoring. |

The diff from 1bfdf6827 touches only these lines.

## Still true from the first read

- The other lines changed since 43a603473 (E1 to E5, goal map, repairs, marking minutes, supplies, paper rule) agree with the pages, section plans and item rows.
- No standard, point total or scored demand got weaker. E1 to E5 keep five two-point parts each, 50 end points in all. The midpoint keeps two items of four points.
- The blank assess cells of days 123 to 126 are allowed by data/plans/README.md.

Not checked: the page behind the Ancrenaz link (:192).

<!-- read-kind delta -->
<!-- read-hashes {"unit:science-grade-7:5": {"docs/courses/science-grade-7/s05.md": "39e080e9c67f53d3"}} -->
