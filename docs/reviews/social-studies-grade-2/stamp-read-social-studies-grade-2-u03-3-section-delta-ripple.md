STATUS: PASS
RIPPLE: none

Small-change read of section 3.3: its own diff (key-exits-37-41.md: the X37, X37b and X37c wrongs went from error O to no letter, and X39's wrong is now "G under the pressing plant and B under the shop", no letter) and the s03.md diff since the last full read. The parent's day 37 to 41 exit rows now carry only F (day 37), L, N and G (day 38), C plus a no-letter wrong (day 39), H or I (day 40) and J (day 41). It adds kiln fuel or power to the brick cost. The Work Card caption no longer states renewal or costs, and the Connections Map has a telephone arrow. As found, the plan disagreed with its own key and with the parent in three places. It still gave X37b and X37c's wrong worker the letter O. It said the far stage (M) is heard in X39b, whose only letter is C. Its X40c answer left out kiln fuel, which the key and parent now accept. Its day 38 and day 40 repairs also claimed O and M "from X37" and "from X39", which no longer carry those letters. All of this was fixed in the plan, and the read passes. Items 5 to 7 still rest on what days 37 to 41 teach: coal as non-renewable on day 38, materials, equipment and workers' time on day 40, equipment and learned skill on day 41. The Work Card picture shows the timber, saw, workers, pond and coal those answers need.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-2/u03-3.md:30 | FIRM | X37b wrong "(O)" and X37c "another worker (O)" against key-exits-37-41.md:25 and 28 (no letter, record not yet seen) and s03.md's day 37 row (F only) | Done: no letter, record not yet seen; the X37 mark's wrong (the baker) is said to have no letter |
| docs/courses/social-studies-grade-2/u03-3.md:32 | FIRM | "The far stage (error M) is heard in X39b", and X39's wrong has no letter given. The key gives X39 no letter and X39b only C; s03.md's day 39 row has C and a no-letter wrong, and no M | Done: X39's wrong is marked no letter, record not yet seen; "The far stage is heard in X39b" |
| docs/courses/social-studies-grade-2/u03-3.md:33 | FIRM | X40c answer "clay, tools or workers' time" against key-exits-37-41.md:63 and s03.md's day 40 row "Clay, fuel or power for the kiln, tools or workers' time": plan and key score different answer sets | Done: the plan's answer matches the key |
| docs/courses/social-studies-grade-2/u03-3.md:80, 106, 156 | FIRM | The day 38 repair "O (from X37)", the day 40 repair "M (from X39)" and plan point (3) "E39 is where they arise" say that letters come from exits which no longer carry them | Done: the day 38 repair is O, taught on day 37, run if many missed X37; the day 40 repair is M, taught on day 39, run if many missed X39; plan point (3) says so. The day files (d038.md:23, d040.md:23) already run these same repairs |
| docs/courses/social-studies-grade-2/u03-3.md:34 | SOFT | X41b answer "more honey"; the key and s03.md say "Honey" | Say "honey" at the next edit |
| docs/courses/social-studies-grade-2/u03-3.md:5, 155 | SOFT | "the federal energy and agriculture pages ... not yet checked" and "until the energy page is checked"; sources.csv 37B and 38A to 38C are now checked rows | Name the rows at the next edit |

For the layer above: none.
For the lower layers: wrongs.csv rows for s03-X37, X37b, X37c and X39 now carry no letter. The record sheet for days 37 and 39 should record those wrongs as not yet seen, with no letter column, if it keeps one.

Fixed and re-checked:
1. u03-3.md:30: X37b and X37c wrongs have no letter. Re-read against key-exits-37-41.md and the s03.md day 37 row: they agree.
2. u03-3.md:32: X39's wrong has no letter and M is no longer claimed for X39b. Re-read against the key and the s03.md day 39 row: they agree.
3. u03-3.md:33: the X40c answer includes kiln fuel or power. Re-read against the key and the s03.md day 40 row: they agree.
4. u03-3.md:80, 106, 156: the repairs no longer claim letters from X37 and X39. Re-read against d038.md and d040.md: unchanged and consistent.
Checks: `python -X utf8 scripts/unitplan.py check social-studies-grade-2` PASS for every plan, u03-3.md included; `python -X utf8 scripts/printday.py check social-studies-grade-2` reports every check item printing on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-2:3.3": {"courses/social-studies-grade-2/u03-3/blank-cost-chart.md": "61e68614a0b3614d", "courses/social-studies-grade-2/u03-3/blank-gardener-strip.md": "d10511b7d9520af9", "courses/social-studies-grade-2/u03-3/blank-local-resource-card.md": "0c19fa2c30459714", "courses/social-studies-grade-2/u03-3/cards-exits-37-41.md": "90158b01780b566c", "courses/social-studies-grade-2/u03-3/cards-food-chains-day-39.md": "088829000626dbe6", "courses/social-studies-grade-2/u03-3/cards-goods-services-day-40.md": "2615c20e3993e321", "courses/social-studies-grade-2/u03-3/cards-learning-day-41.md": "e427a1fe00dd0d40", "courses/social-studies-grade-2/u03-3/cards-repairs-37-41.md": "771c36881231c9a6", "courses/social-studies-grade-2/u03-3/cards-resources-day-38.md": "a667d40b0fa08bfa", "courses/social-studies-grade-2/u03-3/cards-strips-day-37.md": "47033d7b31f32832", "courses/social-studies-grade-2/u03-3/key-exits-37-41.md": "0e2619df80360cd3", "courses/social-studies-grade-2/u03-3/opener.md": "4aa9184739a19014", "docs/courses/social-studies-grade-2/u03-3.md": "eca9678cc31e06cc"}} -->
