STATUS: PASS
Line: unit visual-arts-grades-k-to-2 1

Cold contributor read of `docs/courses/visual-arts-grades-k-to-2/s01.md` (Unit 1: Art all around us, days 1 to 18) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `APPROACH.md`, `arts.md`, and `UNIT-PLAN.md`. As found, the unit plan aligned cleanly with the layers above on day list, standards, timing arithmetic, safety rules, and family notes, with two FIRMs (a wrong medium for Kusama's Hirshhorn *Pumpkin* and bundled multi-error letters in Field 6) and two SOFTs; both FIRMs were fixed and re-checked to PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:19 | FIRM | wrong fact | Yayoi Kusama's *Pumpkin* (2016, Hirshhorn `hmsg_2020.0002`) is described as "painted bronze", whereas the Hirshhorn catalog lists fiberglass-reinforced polyester with acrylic enamel coating. | Change "painted bronze" to "painted fiberglass-reinforced polyester". |
| s01.md:84-86 | FIRM | error register | Letters B, C, and D in Field 6 each bundle two distinct misconceptions with "or" (B: invents details vs. names only a color; C: tries fewer than four materials vs. repeats one mark; D: picks an unsafe item vs. picks safe items without checking label/tip), violating one misconception per letter. | Split B, C, and D into single-misconception letters B to G in Field 6, update Field 5 wrong-answer mappings, and update Field 7 group mapping (still capped at four groups on day 18). |
| s01.md:22 | SOFT | discipline words | `frame.md` lists six unit words (`picture, look, use, paint, clay, safe`); Field 2 lists five, omitting `use`. | Optional: add `use` with gesture/frame when next edited. |
| s01.md:92 | SOFT | timing clarity | Day 18 response arithmetic (`5 + 4 + 23 + 4 + 4`) did not label its time segments. | Labeled segments while editing line 92 (`set-up 5 + grouping 4 + small-group retry 23 + share 4 + clean-up 4`). |

Counts: 2 FIRM, 2 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `arts.csv` (`va-k-look`, `va-k-craft`, one hop to `va-g1-look`, `va-g1-craft`), and `ncas-performance-standards-words.txt` (all four `.Ka` codes).
- Works, makers, dates, living status (Mahlangu living; Kusama died August 14, 2026), museum accessions, and rights lines verified.
- Check day (day 17: 38 min + 2 slack), showing (day 16: 40 min), respond day (day 18: 40 min), and 5/7 paint-clay vs. 5/4 drawing-talk session minutes verified.
- Safe-use rules copied word for word from `frame.md` and every day 1 to 18 covered; English and Spanish family notes complete; house style rules verified.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Updated Kusama's *Pumpkin* (2016, Hirshhorn `hmsg_2020.0002`) medium from "painted bronze" to "painted fiberglass-reinforced polyester" (`s01.md:19`).
2. Split bundled error letters B, C, and D into single-misconception letters B to G in Field 6, updated Field 5 wrong-answer mappings, and updated Field 7 response groups and labeled timing (`s01.md:44-46, 84-92`).
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:1": {"docs/courses/visual-arts-grades-k-to-2/s01.md": "5a73615c78feeae2"}} -->
