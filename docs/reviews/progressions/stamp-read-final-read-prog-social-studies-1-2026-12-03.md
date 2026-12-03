STATUS: PASS
Line: prog social-studies 1
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 21 grade 1 rows in full, with the Kindergarten rows they grow from and the grade 2 and 3 rows that receive them; the C3 K-2 indicators; `progression.py check social-studies` (0 failures); the latest Codex read v121 and the fixes merged since (PR 329).

Verdict: All 21 grade 1 rows have one home unit, and every grade 1 anchor is owned or excluded with a reason. The row-level FIRM items in v121 are fixed on main: ss1-community-problems now works local, regional and another-country cases (D4.7.K-2), and the opportunity-cost ladder now runs grade 1 owns it, grade 2 maintains it in ss2-trade-world, grade 3 retrieves it. One row is thin on environmental features; that is SOFT.

Earlier findings: v121 listed 7 FIRM. Two were row text and are fixed; one (ways of living) is SOFT below. Four are course items: the citizenship shortcut, classifying by discipline, "services everyone uses" as the test for government, and the symbols observation window.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/social-studies.csv:30 | ss1-ways-of-living | SOFT | standards | D2.Geo.6.K-2 asks for cultural and environmental characteristics of places; the row's list is mostly cultural, with weather only through clothing | add: "Name one environmental feature of each place (hot or cold, wet or dry, near water or mountains) beside its customs. Explaining how the environment shapes life is grade 2." | scope day 58 goal and day 67 answer, which ask for the grade 2 explanation |

For the lower layers:
- data/plans/social-studies-grade-1/days.csv:70, frame.md:141, s07.md:162 | "born here, or became one later" leaves out a child born abroad as a citizen; use the row's wording.
- docs/courses/social-studies-grade-1/s01.md:65, :157, :164, frame.md:135, scope-and-sequence.md:27 | do not score naming a branch of social studies; the row does not ask it.
- docs/courses/social-studies-grade-1/frame.md:138, days.csv:37, s04.md:160 | "services everyone uses" is not the test for what government provides.
- docs/courses/social-studies-grade-1/scope-and-sequence.md:119, s06.md:42 | one rule for the symbols check: practice on days 62 to 66, all six items scored on day 67.
- docs/courses/social-studies-grade-1/scope-and-sequence.md (day 58, 67) | weather shaping life is grade 2 explanation; grade 1 identifies and compares.

Counts: FIRM 0. SOFT 1. Lower-layer items 5.

<!-- read-hashes {"prog:social-studies:1": {"data/progressions/social-studies.csv#1": "cf93f6f85f37f54c"}} -->
