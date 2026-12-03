STATUS: PASS
Line: prog social-studies 11
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 27 grade 11 (US History I) rows in full, with the grade 5, 8, 9 and 10 rows they build on and the grade 12 rows that receive them; the C3 9-12 indicators and the Massachusetts USI codes (data/standards/ma-hss-2018.txt); `progression.py check social-studies` (0 failures); the latest Codex read v55 and the fixes merged since (PR 404).

Verdict: All 27 rows have a home in the course and every USI code has an owner. The content faults v55 found in the rows are fixed on main: the Declaration row gives New Jersey's exception, Dunmore's offer is limited to those held by rebels who would bear arms, the 1993 apology is tied to the 1893 overthrow, the 1877 bargain is no longer stated as a documented deal, Haymarket is a rally and bombing, the child-labor sequence includes the 1919 tax struck down in 1922, the Articles read 1777 and 1781, and the WWI row asks how U.S. credit and supplies sustained the Allies. Three rows still leave out part of what they own or bound the period too tightly; those are SOFT.

Earlier findings: v55 listed 17 FIRM. Ten were row text and are fixed. Three are SOFT below. The rest are course items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/social-studies.csv:304 | us1-civil-war | SOFT | standards | MA.USI.T5.4 asks for the roles and policies of the leaders and the immediate and lasting effects of the battles; the row names Davis, Lee and Grant and maps three battles | add: "For each of Lincoln, Davis, Lee and Grant, one decision and its consequence; for each battle, one immediate and one lasting effect." | s05.md:79, :105 |
| data/progressions/social-studies.csv:298 | us1-westward-expansion | SOFT | ladder | grade 9 already used maps for political and economic dynamics (wh1-empires-1600s); the grade 11 step is not stated, and the cultural relationship D2.Geo.2 names is left out | "Grade 11 depth for D2.Geo.2: compare maps, images and community accounts from two dates to explain political, economic and cultural change in one region." | none |
| data/progressions/social-studies.csv:313 | us1-empire | SOFT | boundary | the row stops at 1914, but the Mexico case it assesses runs from Veracruz (1914) to the 1916 expedition (MA.USI.T7.5i) | "The United States in the world, 1867 to 1917" | frame.md:133, scope-and-sequence.md:119, s09.md:72 |

For the lower layers:
- docs/courses/us-history-i/frame.md and day 86 | drop the 1877 "deal that ended federal protection"; unit 5 already treats the bargain as contested.
- docs/courses/us-history-i/s07.md:23, :180 | Haymarket was a rally and bombing, not a strike.
- docs/courses/us-history-i/s02.md:210 | day 20: Congress adopted the Articles in 1777; ratification in 1781 brought them into force.
- docs/courses/us-history-i/scope-and-sequence.md:11, :69, s04.md:112, :116-122, ELA frame.md:156, s04.md:25 | the shared paper is scored on day 71 in history and submitted on day 75 in ELA; one date.
- docs/courses/us-history-i/s08.md:162, scope-and-sequence.md:9, :123 | news-literacy readiness sits on day 1; day 139 does not need ten more minutes for it.
- docs/courses/us-history-i/s01.md:46 and day 1 ledger | grade 10 maintained the source checks (wh2-historians-interpretations); do not reteach as "last used grade 9".
- docs/courses/us-history-i/frame.md:71, scope-and-sequence.md:113, s08.md:30 | Jim Crow is retrieved from unit 6 on day 133; no new grade 5 readiness check.
- docs/courses/us-history-i/frame.md:107, s03.md:28 | branches-of-government is introduced in grade 3, and unit 3 reuses it on day 38.
- docs/courses/us-history-i/scope-and-sequence.md:34, days.csv:18, s01.md:76-78 | score the revised day 17 portfolio, not the practice proposal.

Counts: FIRM 0. SOFT 3. Lower-layer items 9.

<!-- read-hashes {"prog:social-studies:11": {"data/progressions/social-studies.csv#11": "246926bcf9166b5a"}} -->
