STATUS: PASS
RIPPLE: yes (6.1: courses/social-studies-grade-1/u06-1/record.md:17 still says items 3 and 6 are heard in five groups of about three minutes and has no column for each child's one named ask; 6.4: courses/social-studies-grade-1/u06-4/d067.md hearing minutes and group order follow the old plan; 6.1 day 57 and 58 and 6.4 day 66 and 68 pieces should be confirmed against the new exits)

The own diff rewrites the day 67 hearing plan in field 5 (at most one spoken ask a child, named by the record sheet: s06-E16, one of s06-E6b/E7/E8/E9, or s06-E3b; six closings in item 3's four working minutes at about 40 seconds, twenty-four asks in ten working minutes at about 25 seconds; 4 + 10 = 14 of 25 minutes), softens source A's lunch claim to "its city schools serve a school lunch" (matching the Sapporo page read and items.csv s06-E1), and replaces exits 57, 58, 66 and 68 with the Quarry Town, Sapporo and Nairobi, Larkspur Lane and Aspen Town cards. Each new exit matches its items.csv rows (s06-X57, X58, X66/X66b, X68/X68b) and its days.csv goal and shows cell: day 66's symbol part is shown by s06-E16 in days.csv, as the row now says; day 58's Nairobi exit uses new views, so the "no teaching view reused in a check" rule holds. The minutes add up and run in the item order of days.csv check_min (6, 3, 1, 2, 4, 5), which is what lets item 6's closing be heard in item 3. The Nairobi source line drops "cool highland weather", which no row uses. The parent diff is empty. No hard fault.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/s06.md:42 | SOFT | "Items 1, 2, 4 and 5 are paper only" sits beside item 1's spoken limit ask (s06-E3b); the ids make the intent clear | "Items 1, 2, 4 and 5 are scored on paper, apart from item 1's limit (s06-E3b) for the children asked" |
| docs/courses/social-studies-grade-1/s06.md:77 | SOFT | day 68 exit (codes include MA.1.T3.2) now reads an invented town seal, not a national symbol | none needed; national symbols are rechecked in the day 68 fresh tries |

For the lower layers: u06-1/record.md:17 (6.1) and u06-4/d067.md (day layer) carry the old hearing plan.

Fixed and re-checked: none.
<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-1:6": {"docs/courses/social-studies-grade-1/s06.md": "be234d4fcd69a35f"}} -->
