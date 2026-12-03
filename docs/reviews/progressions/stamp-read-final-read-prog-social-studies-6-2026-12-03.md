STATUS: PASS
Line: prog social-studies 6
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 29 grade 6 rows in full, with the grade 4 and 5 rows they build on and the grade 7 rows that receive them; the C3 6-8 indicators and the Massachusetts grade 6 codes; `progression.py check social-studies` (0 failures); the latest Codex read v50 and the fixes merged since (PRs 397, 400).

Verdict: All 29 grade 6 rows have one teaching unit and together own every Massachusetts grade 6 code. The content and standards faults v50 found in the rows are fixed on main: BCE dating counts intervals with no year zero, Nubia lies through the cataract region, Meroitic signs can be read aloud while much of the language is not understood, Abraham's and the Israelites' routes are separate textual accounts, the barter-to-coins succession and the "more people could write" claim are gone, the North American coordinates no longer claim the whole continent, the Maya book loss no longer asserts a share, the Red Sea is mapped with Mecca and Medina, the lenses apply to a present-day town, and the Caribbean, South America, Africa, Axum and settlement rows carry the parts of their indicators that were missing. One SOFT remains.

Earlier findings: v50 listed 20 FIRM. Eighteen were row text and are fixed; the graphing gap is SOFT below. The counterclaim ladder is course work running ahead of the rows.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/social-studies.csv:147 | ss6-africa-geography | SOFT | standards | D2.Geo.3.6-8 asks for paper and electronic mapping and graphing; the row now has the electronic map but no graph | add: "...and graph one environmental or cultural pattern (rainfall by month, population by zone) beside the map" | unit 9 lines 48, 67, 183 |

For the lower layers:
- docs/courses/social-studies-grade-6/s01.md:208 and the Hammurabi, research and Maya tasks | grade 6 scores answering an opposing claim; grade 7 names one and grade 8 answers it (rows at :179, :185). Score a claim with evidence in grade 6 and leave the counterclaim as practice.
- docs/courses/social-studies-grade-6/frame.md:66-68, s09.md:48, :67, :183 | the frame promises every task on paper; the row now asks for one electronic map on a no-account tool. Owner call on the device route.
- docs/courses/social-studies-grade-6/s05.md:228, day 56 | match the row: Nubia through the cataract region.
- docs/courses/social-studies-grade-6/s05.md:238, frame | match the row on what scholars can and cannot read in Meroitic.
- docs/courses/social-studies-grade-6/s06.md day 78 goal | drop the barter-to-coins sequence; unit 6 lines 27 and 75 already teach coexistence.
- docs/courses/social-studies-grade-6/frame.md:12-15 | archaeological evidence was last taught in grade 4, not used in grade 5.
- docs/courses/social-studies-grade-6/s03.md:94, :95 | days 35 and 36 exits can be met without the D2.Geo.8 settlement and movement reasoning they carry.
- docs/courses/social-studies-grade-6/day 5 | match the row's interval counting; drop the zero-point instruction.

Counts: FIRM 0. SOFT 1. Lower-layer items 8.

<!-- read-hashes {"prog:social-studies:6": {"data/progressions/social-studies.csv#6": "55445f93a106ba5f"}} -->
