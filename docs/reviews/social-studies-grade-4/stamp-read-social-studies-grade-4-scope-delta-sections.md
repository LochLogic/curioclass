STATUS: PASS
RIPPLE: yes (unit 3: day 58 now shows s03-A1d, so the unit 3 plan, sections 3.5, 3.2 and 3.1 and d058 must print, key, own and record it; unit 6: day 131 now asks "a short prompt per part" of the first-half codes rather than one per code, and days 122 and 123 changed their shows mapping, so s06.md, u06-5.md and u06-7.md need a look)

The scope and sequence change (day 131, "one short prompt each" to "a short prompt per part") matches days.csv day 131 goal and note word for word and still fits the unit 6 bullet ("every owned code"). In days.csv, day 30 only lost redundant quotes. Day 58 adds s03-A1d to shows, which matches the goal clause "explain how crossing Beringia could fit either journey" and the items.csv row (s03-A1d, day 58, MA.4.T2.1, routes). Day 122's old mapping was false: s06-P122-1 asks a water-and-work question about P or H and never touched coast or soil. Coast now maps to s06-X122b (dock at the inlet), and that is right. Soil now maps to "none", which is honest, and s06-F4g explicitly does not require a soil zone. Day 123 dropped the practice item s06-P123-1, and s06-X123 still covers industry (the C mill) and trade (the D boards shipped away). No hard fault was found in the node's own rows. unitplan.py check: PASS.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| data/plans/social-studies-grade-4/days.csv:123 | SOFT | Day 122's goal still names "soil", but shows says "soil = none", so no exit or end item checks it. The MA.4.T4a.4 parts (question, explain) are still covered by X122a/X122b and F4q/F4g, and the only soil material is an invented diagram (P122-3). | Owner call: drop "soil" from the day 122 goal, or keep it as taught content and say so in the note. |
| data/plans/social-studies-grade-4/days.csv:124 | SOFT | Day 123's goal says "the other four regions", but X123 compares only C and D with the Northeast. The four-region practice (P123-1) is no longer listed. | Acceptable as shows lists checks. Optionally word the goal "compare ... in other regions". |

For the lower layers
- u06-5.md / d122: shows no longer lists P122-1 for coast or soil. Make sure the day page does not present P122-1 as soil evidence.
- s06.md / u06-7.md: confirm day 131 gives a short prompt per part (F1a to F2d already do), and that the wording matches "a short prompt per part".

<!-- read-kind delta -->

<!-- read-hashes {"ss:social-studies-grade-4": {"docs/courses/social-studies-grade-4/scope-and-sequence.md": "8131bc8b65296b6f", "data/plans/social-studies-grade-4/days.csv": "8fe0cd17e865245f"}} -->
