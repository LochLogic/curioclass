STATUS: PASS
Line: unit visual-arts-grades-k-to-2 2

Cold contributor read of `docs/courses/visual-arts-grades-k-to-2/s02.md` (Unit 2: Playing for ideas, days 19 to 34) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `APPROACH.md`, `arts.md`, and `UNIT-PLAN.md`. As found, the unit plan aligned cleanly with the layers above on day list, standards, retrieval tasks, timing arithmetic, safety rules, and family notes, with one FIRM (bundled multi-error letters in Field 6 and a mismatched wrong-answer mapping on `VA:Cr1.2.Ka`) and two SOFTs; the FIRM was fixed and re-checked to PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:50-51,86-87 | FIRM | error register | Field 5 maps two distinct `VA:Cr1.2.Ka` errors ("builds solo ignoring partner's bridge" vs. "leaves bridge unfinished without a shared part") to letter B (which only described working solo), and letter C bundles two distinct `VA:Cr3.1.Ka` errors ("gives a broad label" vs. "names a choice without telling a change"), violating one misconception per letter. | Split into single-misconception letters B to E in Field 6, align Field 5 wrong-answer mappings, and update Field 7 response groups (capped at up to four groups on day 34). |
| s02.md:21 | SOFT | discipline words | `frame.md` lists six unit words (`idea, try, together, sketchbook, mix, choose`); Field 2 lists five, omitting `choose`. | Optional: add `choose` with gesture/frame when next edited. |
| s02.md:93 | SOFT | timing clarity | Day 34 response arithmetic (`5 + 4 + 23 + 4 + 4`) did not label its time segments. | Labeled segments while editing line 93 (`set-up 5 + grouping 4 + small-group retry 23 + share 4 + clean-up 4`). |

Counts: 1 FIRM, 2 SOFT.

For the layer above: `frame.md` (Unit 2 row) and `days.csv` (day 19 note) describe Kandinsky's *Improvisation 27 (Garden of Love II)* (Met `488319`) as "open access", whereas the Met's item record lists `isPublicDomain: false`; `s02.md` rightly follows APPROACH "Rights" ("described and linked, not copied"). Update `frame.md` and `days.csv` if the lead aligns those notes.
For the layers below: none

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `arts.csv` (`va-k-ideas`, `va-k-revise`, one hop to `va-g1-ideas`, `va-g1-revise`), and `ncas-performance-standards-words.txt` (all three `.Ka` codes).
- Retrieval tasks (day 20 `va-k-craft` with 10-min reteach; day 24 `va-k-look`) match `days.csv` `retrieves`.
- Works, dates, museum accessions, and rights lines verified (Kandinsky described/linked; Hokusai CC0).
- Check day (day 33: 38 min + 2 slack), showing (day 31: 40 min), respond day (day 34: 40 min), safe-use rules (every day 19 to 34 covered), family notes (EN/ES), and house style rules verified.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Split bundled error letters B and C into single-misconception letters B to E in Field 6, aligned Field 5 wrong-answer mappings, and updated Field 7 response groups and labeled timing (`s02.md:50-51, 86-95`).
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:2": {"docs/courses/visual-arts-grades-k-to-2/s02.md": "01b5e9ad2ff47a3e"}} -->
