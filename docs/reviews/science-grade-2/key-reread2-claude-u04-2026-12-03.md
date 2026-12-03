<!-- Added 2026-12-03 by the lead. Round 2 blind key re-read by a fresh Claude reader (no prior context; keyread.py pack --ids, view and reveal on lead/sg2-reread at 34bb0609). Codex was at its weekly limit; the owner chose a fresh Claude reader. The reader's report follows unchanged. -->

# Science grade 2, unit 4: blind key re-read, round 2

## Lead calls

Every item passed; record them all with `keyread.py accept`. Small faults are left for the next edit.

## Reader's report

STATUS: DONE
Run: science-grade-2-u04-20261203-1
Course: science-grade-2  Unit: 4

Opened before reveal: every file and view, in order
1. python -X utf8 scripts/keyread.py pack science-grade-2 4 --ids s04-E13,s04-E14,s04-E15,s04-E16,s04-E17,s04-E18,s04-E19,s04-E21
2. _scratch/keyread/science-grade-2-u04-20261203-1/packet.md (and the blank answers.csv)
3. keyread view ... courses/science-grade-2/u04-2/argument-records-day46.md --for s04-E13,s04-E14,s04-E15,s04-E16,s04-E17,s04-E18,s04-E19,s04-E21
4. keyread view ... courses/science-grade-2/u04-2/d046.md --for s04-E13,s04-E14,s04-E15,s04-E16,s04-E17,s04-E18,s04-E19,s04-E21 (keyread showed only the Student page)
After reveal: _scratch/keyread/science-grade-2-u04-20261203-1/reveal.md

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s04-E13 | Returned; after cooling the butter is solid again, in a different shape | Returned. After cooling the butter is solid again, though the outline is different. | PASS | Card picture 3 shows it; key matches. |
| s04-E14 | Heat melted the solid butter into a flowing liquid | Heating changed the solid butter into a liquid. | PASS | Matches. |
| s04-E15 | Remained; after cooling still a firm cookie, not dough | Remained. After cooling it is still a firm cookie and is not soft dough again. | PASS | Matches. |
| s04-E16 | Heat baked the soft dough into a firm cookie | Heating changed the soft dough into a firm cookie. | PASS | Matches. |
| s04-E17 | Returned; after warming the juice flows again | Returned. After warming the juice flows again as before. | PASS | Matches. |
| s04-E18 | Cold froze the liquid juice into a solid block | Cooling changed the liquid juice into a solid. | PASS | Matches. |
| s04-E19 | Remained; after thawing the slice is soft and droops, not firm | Remained. After warming the slice is still soft and is not firm again. | PASS | Matches. |
| s04-E21 | Some changes go back (butter, juice), some stay (cookie, cucumber) | Some changes go back, like the butter and the juice, and some stay, like the cookie and the cucumber. | PASS | Matches; steps accept the answer without naming records. |

Blocking faults: none.

Small faults: wording only.
- s04-E19 (items.csv row, wrong answer C): "Returned, because cooling always fixes it." The cucumber's attempted return was warming, not cooling (argument-records-day46.md card 4). Suggest: "Returned, because warming always fixes it."
- s04-E19 key says "After warming the slice is still soft"; the card says "warmed and thawed". Fine, but "After thawing" would mirror the card.
- Samples fields (E13 to E21) put a right and a wrong sample side by side with "|" and no label; a teacher may read both as acceptable. Suggest labelling them, for example "right: ... | wrong: ...".
- packet.md lists no page under "Pages the items print on", though the items print on d046.md Student page Side 2 (the returned/remained table). The table rows carry no [[s04-E..]] markers.

Adult text seen (no answer):
- argument-records-day46.md, drawing style paragraph (line 3): print and drawing directions only.
- argument-records-day46.md, "Five record cards, one packet per child... Read each label aloud once." and "Say for each: the asks of items s04-E13 to s04-E22, read one at a time.": delivery directions, no answer. The card descriptions themselves are what the child sees.

Refused by keyread: none.

Held back: none listed in reveal.md.

Not checked: s04-E20 and s04-E22 (not in this run, including the "Butter two" item on d046 Side 2); the Side 1 bus items; other unit pages (familiar-cards-days-45-46.md, bus-set-and-record-day46.md and the rest) were not opened; actual drawings not seen, only their written descriptions.
