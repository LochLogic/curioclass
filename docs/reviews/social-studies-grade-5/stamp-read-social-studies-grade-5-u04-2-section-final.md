STATUS: PASS
Line: section social-studies-grade-5 4.2 (trusted final read)

Read cold: docs/courses/social-studies-grade-5/u04-2.md in full and every non-day piece in courses/social-studies-grade-5/u04-2/ (held-exits, opener, practice-47 to 51, recording, teaching-sources; exit-map-47/48.svg opened as text), against s04.md, days.csv 47 to 51, items.csv s04 rows and the read brief. Minutes fit 40 each day (51: 10+12+10+8), errors C, D, E, K, L, M, N, S, U, V, X, Y match s04's days, facts checked (Trenton December 1776, Saratoga 1777, alliance 1778, Valley Forge 1777 to 1778, Yorktown 1781, peace 1783, Texas cattle for Galvez, Onondaga 1775 Fort Pitt neutrality fetched from the Nation's timeline). As found, two exit key copies did not match items.csv and the opener contradicted days.csv; all fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/u04-2.md:28 | FIRM | copy of data | E48 X48b key differs from items.csv (drops "in 1781" and "That surrender did not end the entire war") | Replaced with the items.csv answer word for word (done) |
| docs/courses/social-studies-grade-5/u04-2.md:32 | FIRM | copy of data | E50 X50a key differs from items.csv (scores Bay of Quinte detail, omits "Ancestry alone did not determine allegiance or outcome") | Replaced with the items.csv answer word for word (done) |
| courses/social-studies-grade-5/u04-2/opener.md:20 | FIRM | contradicts days.csv | "Only day 54 has an additional covered Exit box"; days.csv 47 to 50 name X47a, X48a, X49b, X50a in covered Exit boxes | Now: "Days 44, 45, 47 to 50 and 54 also judge a covered Exit box item, revealed with the half slip." (done) |
| courses/social-studies-grade-5/u04-2/held-exits.md:78 | SOFT | teacher note on student page | "omit it from scoring until confirmed" prints on the children's E50 packet | Move the line under a "Teacher:" note |
| courses/social-studies-grade-5/u04-2/held-exits.md:79 | SOFT | evidence form | E50 packet states conclusions ("Service did not ensure freedom") rather than profile details, so X50a's correction is near retrieval | Replace with two short attributed profiles |
| courses/social-studies-grade-5/u04-2/held-exits.md:17 | SOFT | layout | X47a/X48a/X49b/X50a print on the half sheet, days.csv says a covered Exit box; both covered, scored the same | Align wording when day files are built |
| docs/courses/social-studies-grade-5/u04-2.md:127 | SOFT | teaching move | Day 51 models a made-up team case; s04 field 6 E says model Adams and Jefferson. Follows items.csv K51-team (listed above) | none in section |
| courses/social-studies-grade-5/u04-2/teaching-sources.md:28 | SOFT | credit | Day 48 credits s04-T-jadams, which no day 48 line uses | Drop that credit |

Counts: 3 FIRM, 5 SOFT.

Items whose printed task or key changed: none (plan copies now match items.csv; no piece item changed)
For the layer above: (1) s04 field 6 E "Model Adams and Jefferson, then guide a different pair" conflicts with items.csv K51-team (made-up writing/supply team model); pick one. (2) s04 field 5 Owner column: Q2, Q3, Q4 rows should read section 4.2.
For the layers below: exit-map-47/48.svg extents were not rendered (no converter); check that each shows both target states unlabeled.

Checked:
- Plan exits against items.csv, parts against days.csv, held forms, teaching sources, practice prompts against P47 to P51
- Sensitivity: no reenactment or side-taking, nations named, free/enslaved status, Bay of Quinte kept as browser check
- Facts listed above
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. u04-2.md:28 E48 key now matches s04-X48b.
2. u04-2.md:32 E50 key now matches s04-X50a.
3. opener.md:20 Exit box line aligned to days.csv.
Checks: unitplan.py PASS for u04-2.md; plan.py no lines name 4.2 files; printday.py and keypages.py clean; gate.py 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:4.2": {"courses/social-studies-grade-5/u04-2/held-exits.md": "ab466b26a69deb17", "courses/social-studies-grade-5/u04-2/opener.md": "b226551673c6986c", "courses/social-studies-grade-5/u04-2/practice-47.md": "38371caceb8b8a82", "courses/social-studies-grade-5/u04-2/practice-48.md": "3e64fb01ce77c5ec", "courses/social-studies-grade-5/u04-2/practice-49.md": "f59faf5b970b7bfc", "courses/social-studies-grade-5/u04-2/practice-50.md": "d8ed439026690c3c", "courses/social-studies-grade-5/u04-2/practice-51.md": "993404ea00d60679", "courses/social-studies-grade-5/u04-2/recording.md": "4a097d7ef314f638", "courses/social-studies-grade-5/u04-2/teaching-sources.md": "3c085d20682c63e4", "docs/courses/social-studies-grade-5/u04-2.md": "63ab45d1130de44d"}} -->
