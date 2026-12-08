STATUS: PASS
Line: section social-studies-grade-5 4.3 (trusted final read)

Read cold: docs/courses/social-studies-grade-5/u04-3.md in full and every non-day piece in courses/social-studies-grade-5/u04-3/ (exit-box-54, held-exits, opener, practice-52 to 55, recheck-54, recording, teaching-sources), against s04.md, days.csv 52 to 55, items.csv s04 rows and the read brief. Exit copies E52 to E55 and R54 match items.csv; minutes fit 40 each day; savings arithmetic right (30 tokens: 10 baskets at 3, 6 at 5); facts right (Articles adopted 1777, ratified 1781, Ordinance 1787 with Article III and VI, majority/nine-state/unanimous rules, 1786 court closures, 1787 suppression). Day files 52 to 55 do not exist yet (known). As found, the only FIRM was the shared opener line contradicting days.csv; fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-5/u04-3/opener.md:20 | FIRM | contradicts days.csv | "Only day 54 has an additional covered Exit box"; days.csv 44, 45, 47 to 50 also have one | Now: "Days 44, 45, 47 to 50 and 54 also judge a covered Exit box item, revealed with the half slip." (done) |
| courses/social-studies-grade-5/u04-3/held-exits.md:22 | SOFT | markers | No `<!-- item: -->` lines for X52a to X55b (printday still passes) | Add item markers above each stem |
| courses/social-studies-grade-5/u04-3/held-exits.md:19 | SOFT | evidence form | Timeline prints "for territorial government and a statehood route", the accomplishment X52b asks; the reasoning component is still needed | Show the Ordinance by name and date only |
| courses/social-studies-grade-5/u04-3/held-exits.md:76 | SOFT | evidence form | Strip prints "Reform efforts already existed", one X55b component | Keep as evidence or move to a dated event label |
| courses/social-studies-grade-5/u04-3/teaching-sources.md:12 | SOFT | practice | P52 key "not expressly delegated" is not in the printed clause | Render Article II's retained-powers clause |
| docs/courses/social-studies-grade-5/u04-3.md:8 | SOFT | codes | Names D2.His.14 on 55; not a unit code | Drop or mark informal |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: (1) days.csv opens_min 32 on days 52 to 56 fails plan.py's 30-minute lesson check (baseline); correct the column. (2) s04 field 5 Owner column: Q5a, Q5b, Q6 rows should read section 4.3.
For the layers below: day files 52 to 55 missing; when written, print R54 inside day 54's repair, X54c from exit-box-54.md, and the held-exits item markers.

Checked:
- Plan exits and R54 against items.csv; parts against days.csv; error letters F, G, H, O, P, Q, T, Z
- All pieces; invented figures labeled invented; no personal finance asked
- Facts listed above
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. opener.md:20 Exit box line aligned to days.csv.
Checks: unitplan.py PASS for u04-3.md; plan.py lines for days 52 to 55 are the baseline opens_min fails only; printday.py and keypages.py clean; gate.py 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:4.3": {"courses/social-studies-grade-5/u04-3/exit-box-54.md": "14fafd8169b9e610", "courses/social-studies-grade-5/u04-3/held-exits.md": "b8f3ac5f9bff2f76", "courses/social-studies-grade-5/u04-3/opener.md": "27a8dbb26d300114", "courses/social-studies-grade-5/u04-3/practice-52.md": "d51649c232412d41", "courses/social-studies-grade-5/u04-3/practice-53.md": "d64d02cad64963e9", "courses/social-studies-grade-5/u04-3/practice-54.md": "5c033fe6f2cf9d1c", "courses/social-studies-grade-5/u04-3/practice-55.md": "3a64038f8d986833", "courses/social-studies-grade-5/u04-3/recheck-54.md": "205a1f1522a7236d", "courses/social-studies-grade-5/u04-3/recording.md": "4445d29971b94600", "courses/social-studies-grade-5/u04-3/teaching-sources.md": "3c700a9771120537", "docs/courses/social-studies-grade-5/u04-3.md": "c12473dcc8d25c33"}} -->
