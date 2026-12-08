STATUS: PASS
RIPPLE: yes (day 65 page for X65c in its exit and evidence; day 68, 5.4, for a small group on K from day 67's X67; the day 67 page for X67's letter)

Small-change read of 5.3 against its own diff and the s05 diff. The fixes split X65 into X65 (what Anna wanted) and X65c (the A on the timeline), added letter P (met day 63, repaired day 64), dropped N from X66b and moved X67's wrong to K in the key. P now matches s05's register ("On 64 sort fresh visitor, born-here and immigrant cards") and item 5's wrong P. s05's changes (day 62 wording and the item 7 sample) do not touch 5.3. One hard fault was found and fixed: the plan still scored X67's "crowded ships" as L while the key and wrongs data score it K, so the section's files disagreed on what is scored. Smaller follow-ons of the split were also brought into line: day 65's exit line and evidence did not name X65c, and the "marks once" line did not allow for day 65's two marks.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-2/u05-3.md:37 | FIRM | X67 wrong scored (L) in the plan, but (K, a choice with no line of the card) in key-exits-63-67.md:66 | Set to (K); the letters-met line now gives K on days 65 and 67 |
| docs/courses/social-studies-grade-2/u05-3.md:105,109 | SOFT | Day 65 exit and evidence named X65 and X65b only, not the new paper mark X65c | Exit: "X65 and X65c"; Evidence: "X65, X65c, X65b" |
| docs/courses/social-studies-grade-2/u05-3.md:26 | SOFT | "Each child marks once" no longer true on day 65 (cards file: two paper rows) | Added "(twice on day 65, X65 and X65c)" |
| docs/courses/social-studies-grade-2/u05-3.md:102 | SOFT | X65c, now an item of its own, places Anna's arrival year on a strip, and day 65's teaching already places "when she arrived" on the strip (rule 4, a copied case). This predates the diff: the same ask was part of X65 when the section passed. | For a later full read: use a different dated person in teaching, or keep Anna's arrival year for the exit only |

## Fixed and re-checked

- u05-3.md X67 wrong letter L to K; letters-met line "K (days 65, 67)". I re-read the lines: they now match key-exits-63-67.md.
- u05-3.md day 65 exit line and evidence now name X65c; the exit-questions lead-in allows two marks on day 65. I re-read them.
- `python -X utf8 scripts/unitplan.py check social-studies-grade-2`: PASS for every plan, u05-3.md included. `python -X utf8 scripts/printday.py check social-studies-grade-2`: "every check item prints on a page of its own day".

## For the lower layers

- Day 67 page: X67's miss is now K, so it goes to the K small group, not the L repair.
- Day 65 page: confirm that X65c prints and that its 1991 miss is tagged K.
- Day 68 (5.4): a K miss from day 67's exit now needs a small group with a card line pointed to. u05-4's day 68 repair names only E or L.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-2:5.3": {"courses/social-studies-grade-2/u05-3/blank-dated-strip-65.md": "ce9596f00d90bf3e", "courses/social-studies-grade-2/u05-3/blank-two-charts-67.md": "4000aaf7563b53f2", "courses/social-studies-grade-2/u05-3/cards-day-66.md": "21dd995b6b7f5041", "courses/social-studies-grade-2/u05-3/cards-exits-63-67.md": "d7f64e237e4a5a70", "courses/social-studies-grade-2/u05-3/cards-immigrant-sort-63.md": "3cd6a0c57b479e57", "courses/social-studies-grade-2/u05-3/cards-nations-64.md": "02f54e3d92fdbac3", "courses/social-studies-grade-2/u05-3/cards-repairs-64-68.md": "0101390da9f38265", "courses/social-studies-grade-2/u05-3/cards-summaries-newcomers.md": "7c56863c5fbd3313", "courses/social-studies-grade-2/u05-3/key-exits-63-67.md": "7f5b30d9905b2ec1", "courses/social-studies-grade-2/u05-3/opener.md": "a4af7cf53cc97cbf", "docs/courses/social-studies-grade-2/u05-3.md": "6a3e4f9b021ad35d"}} -->
