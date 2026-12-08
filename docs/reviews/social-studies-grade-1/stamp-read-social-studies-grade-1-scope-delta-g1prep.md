STATUS: PASS
RIPPLE: none

The own diff edits only the `shows` column of data/plans/social-studies-grade-1/days.csv on days 9, 17 and 40, adding the split item ids: s01-E4b, s01-E4c and s01-E7b (day 9), s02-X17b (day 17), s04-E3b (day 40). The file still parses (97 rows, 13 columns each), and every id cited in `shows` across the file exists in items.csv. Each new citation fits its phrase: s01-E4b is what members gain, s01-E4c a rule with its reason, s02-X17b the day 17 spoken source choice with a reason, s04-E3b how voting helps a group decide. Goals, codes, minutes and notes are unchanged, and the unit plans s01, s02 and s04 already cite the same ids. The parent diff is empty. Nothing below needs a look.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| data/plans/social-studies-grade-1/days.csv:10 | SOFT | "including someone who is not in charge" cites s01-E6 s01-E7b; s01-E6c ("Why do volunteers matter when they are not in charge?") is the closer item and is not cited. | Consider citing s01-E6c there. |
| data/plans/social-studies-grade-1/days.csv:19 | SOFT | Day 18 cites no s02-E5b, the new split item for the big-question source; the day's goal names only the two-source choice. | Cite s02-E5b if the day 18 goal is meant to cover it. |
<!-- read-kind delta -->

<!-- read-hashes {"ss:social-studies-grade-1": {"docs/courses/social-studies-grade-1/scope-and-sequence.md": "7fc90c44968bd4a3", "data/plans/social-studies-grade-1/days.csv": "57d2a4d30003972a"}} -->
