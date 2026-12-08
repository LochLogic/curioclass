STATUS: PASS
RIPPLE: yes (section 7.1 for the day 82 and 84 exits and the Japan hook now from sources.csv 82J1; 7.2 for the day 85 to 87 exits; 7.3 and 7.4 and day pages 89 to 91 for the digital rotation split of seven, nine and the rest at the day 91 showing)

The diff aligns s07 up to the key-read fixes: the Japan hook now rests on the Statistical Handbook (row 82J1 exists and supports islands, seas and mountains), the exit rows for 82 and 84 to 88 match the section exits and keys, the goal map rows for 87 and 88 match, the pencil-mark wording matches the day 92 sheet, and the scope and sequence (parent) states the same seven, nine and rest-at-91 split as s07 and days.csv. Two hard faults came in with the rotation change, both inside s07's own teaching path paragraph, plus a read date the ledger does not support; all three are fixed. Nothing else in the diff contradicts the parent or the sections.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-2/s07.md:86 | FIRM | The paragraph put the rotation "during supported work on days 89 to 91" and in the same paragraph said 91 is a day "where no rotation runs"; day 91 has no supported-work block (ten, sixteen, two, two). | Rotation now says seven during supported work on 89, nine on 90, the rest at their own showing on 91; the hearing sentence says no rotation runs during supported work on 91, the last entries being made inside the showings. |
| docs/courses/social-studies-grade-2/s07.md:86 | FIRM | "On 89 and 90 the rotation takes about one minute a child" no longer fits the seven and nine split, which 7.3 times at about 2.5 minutes each (17.5 of 19 minutes on 89). | Changed to about two and a half minutes a child. |
| docs/courses/social-studies-grade-2/s07.md:138 | FIRM | "Sources read, 14 November 2026" covered the Statistical Handbook, which sources.csv 82J1 records as read 2026-11-20. | Added "read 20 November 2026" to the 82J1 citation. |
| docs/courses/social-studies-grade-2/s07.md:69 | SOFT | The daily-evidence rule says every exit is a circle, point, token or one mark on a printed picture; the new 87 and 88 rows ask the child to finish a line or a claim (written or said). | Name "finish a line" (written, dictated or by placing fact cards) as an allowed exit form, or say how 87 and 88 are marked. |
| docs/courses/social-studies-grade-2/s07.md:88 | SOFT | "First attempts without a revision chance are practice", but the fourteen children who first direct a digital entry at the day 91 showing have no earlier digital attempt and no day 90 note card on it; item 4 still scores their digital medium. The day 89 written claim feedback covers the content, so it can stand, but the plan does not say so. | Say that a first entry made at the day 91 showing counts because its claim and facts were revised from the day 89 feedback (an owner call on scoring). |
| docs/courses/social-studies-grade-2/s07.md:130 | SOFT | One adult-run shared device, with two showing circles running at once on 91 and seven children in each circle directing an entry. | Say the device moves between circles, or the circle order puts the entry makers in turn. |

For the lower layers
- s07 item 1 still words the map part as a child ask ("Use the key to show where the water is on your map"); 7.4's E5 now checks the kept report page and 7.3's report page asks for the water symbol in the key. Same thing scored; the lower pages are better, no change needed here.

Fixed and re-checked
- s07.md:86, rotation days and the no-rotation sentence made consistent; minutes per child set to about two and a half. Re-read: the paragraph now agrees with the scope and sequence, days.csv day 89 note and u07-3.
- s07.md:138, 82J1 read date added. Re-read against sources.csv row 82J1.
- `python -X utf8 scripts/unitplan.py check social-studies-grade-2`: PASS on every file. `python -X utf8 scripts/printday.py check social-studies-grade-2`: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-2:7": {"docs/courses/social-studies-grade-2/s07.md": "3c849d4ef4afbd16"}} -->
