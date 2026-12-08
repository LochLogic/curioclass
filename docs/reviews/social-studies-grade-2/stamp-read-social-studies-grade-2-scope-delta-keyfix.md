STATUS: PASS
RIPPLE: yes (s07.md section 7's thirty-minute path still says "about fifteen children a day" on days 89 and 90, against days.csv row 89's seven, nine and the rest at day 91)

Small-change read of the scope and sequence and days.csv. The unit 7 topic line now counts Australia with the wider Oceania region, which matches s07.md's menu table. Row 13's coverage map moves "symbols for the key" onto s01-X13 and the picture graph onto s01-E14 only, which matches the day 13 page (error P on the X13 card is about key symbols). Row 65 now says "recorded memories (rights confirmed before printing)", which fits the scope's "Ellis Island and Angel Island newcomers in their own words". One FIRM: row 89's new note puts seven children at the device on day 89, nine on day 90 and the rest at day 91. The scope's unit 7 order paragraph still said "Days 89 and 90 add a digital version ... made in a rotation", so the node's two files disagreed about when the digital version is made. I fixed it in the scope text, and it now matches days.csv rows 89 to 91 and the d089 and d090 pages.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-2/scope-and-sequence.md:197 | FIRM | "Days 89 and 90 add a digital version ... made in a rotation" contradicted days.csv row 89 ("seven children (nine on day 90, the rest at day 91)") | Now "Days 89 to 91 add a digital version ... made in a rotation (seven children on day 89, nine on day 90, the rest at their day 91 showing)" |
| data/plans/social-studies-grade-2/days.csv:91 (day 90 note) | SOFT | "finish the digital rotation while others practice" reads as if the rotation ends on day 90, but row 89 sends the rest to day 91 | Next edit: "continue the digital rotation (nine) while others practice". Not edited here because the generated day list in s07.md would drift |

For the lower layers
- s07.md section 5 "Thirty-minute teaching path": "about fifteen children a day" on 89 and 90, and "the exit-reason hearing moves to days 88 and 91, where no rotation runs". Both now disagree with days.csv rows 89 to 91 and d089/d090 (7, 9, then 14 at the day 91 showing). The day 91 timing (16 minutes for about thirty 30-second showings) also needs a check now that 14 entries are made at the showing.
- s07.md day list row 89 still shows the old note ("about fifteen children"). Regenerate the table with plan.py tables.

Fixed and re-checked
- scope-and-sequence.md:197, the rotation days. Re-read against days.csv rows 89 to 91, d089.md and d090.md, and they agree. unitplan.py check: PASS. printday.py check: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"ss:social-studies-grade-2": {"docs/courses/social-studies-grade-2/scope-and-sequence.md": "42d1cdce8ee85c0b", "data/plans/social-studies-grade-2/days.csv": "96dfce659189814a"}} -->
