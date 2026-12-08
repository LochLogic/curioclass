STATUS: PASS
RIPPLE: none

The diff brings the readiness example, the day 9 paper parts, the source packet, items 1, 2, 4 and 5 and the exits for days 4, 5, 7 and 10 into line with the key-read fixes already in items.csv (s01-E1 to s01-E7c, s01-X4 to s01-X10b). The new ids match items.csv, and the field day, caption-only and telescope and bird-watching cases match the printed items. The section plans already carry the new cases, so nothing below needs a look. One FIRM came from the surrounding text. The packet now says item 5 is scored from the caption alone, but the day 9 paper-parts sentence still told children to "match each person in the photograph" to a task card. That is a contradiction inside the node on what is scored. I fixed it in place, so the read passes.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/s01.md:57 | FIRM (fixed) | Day 9 paper parts had item 5 "match each person in the photograph", against the packet (line 59) and item 5 (line 69): scored from the caption alone. | Reworded to the caption volunteers plus the invented-case marks (s01-E5 to s01-E7c). |
| docs/courses/social-studies-grade-1/s01.md:57, 69 | SOFT | Item 5 is now seven one-ask marks (with two drawn volunteers) inside "about three minutes each". That is tight for grade 1. | At the next timing pass, give item 5 about four minutes and item 6's drawing two. |
| docs/courses/social-studies-grade-1/s01.md:84 | SOFT | Day 5 still lists D1.3.K-2, but the new spoken part no longer asks a supporting question. | Drop D1.3 from the day 5 exit codes or note that the day's D1.3 is not exited. |

Fixed and re-checked
- s01.md:57: the item 5 paper part now matches the caption-only scoring and the s01-E5 to s01-E7c marks. Re-read with lines 59 and 69. unitplan.py check: PASS. printday.py check: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-1:1": {"docs/courses/social-studies-grade-1/s01.md": "46d149b2c13cffce"}} -->
