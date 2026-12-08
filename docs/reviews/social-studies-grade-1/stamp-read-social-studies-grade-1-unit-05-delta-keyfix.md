STATUS: PASS
RIPPLE: none

Small-change read of s05.md against its last full read. The parent diff is empty. The changes come up from the grade 1 key-read fixes: field 5 now splits item ownership by part (section 5.3 runs the sitting), map C loses its ocean band and item 3 drops its ocean question, the item 2 key follows C (river from the mountain through the lake), item 4 has no paper mark of its own, the day 50 exit circles our continent and asks one record-sheet question, day 55 minutes add up to 30 (5 + 10 + 10 + 3 + 2), and day 48 (Jefferson plan) and day 49 (Werpoes) cut material that has no checked source. The new text agrees with section 5.2 (u05-2.md field 3 and field 11), which was checked for context. One internal contradiction was fixed. Nothing below needs a new look because of this diff: the changes came from those lower layers.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/s05.md:23 | FIRM | Anchor parts still said "Owners follow the section that teaches an item's parts last", which contradicted the new field 5 split (line 48) and the table's "5.2 and 5.1", "5.1 and 5.2" and "5.3 and 5.2" owners. | Fixed: "Owners are split by part: each part belongs to the section that teaches it, as field 5 and the items.csv `unit` column give it." |
| docs/courses/social-studies-grade-1/s05.md:48 | SOFT | Item 4 is now spoken only, but the paper-part minutes still give "item 4 three". Most children will be heard on capitals only in day 55's fresh try. | Optional: call those three minutes hearing time, or give item 4 a small paper mark (circle the capital, not the bigger city). |
| docs/courses/social-studies-grade-1/s05.md:48 | SOFT | "the stars were circled in item 3" is only partly true: item 3 circles three cities, and New York City is a dot. | Optional: "the two starred cities were circled in item 3". |
| docs/courses/social-studies-grade-1/s05.md:75 | SOFT | The day 50 spoken ask says "the blue part named Indian". This depends on color and on a shortened label. | Optional: "the part named Indian Ocean". |
| docs/courses/social-studies-grade-1/s05.md:125, 170 | SOFT (for the layer above) | Werpoes and the village sites are cut because no source row is checked. The days.csv note for day 49 ("Native towns and trails named") now gets only Manahatta and an approximate trail. | For the layer above: either re-word the day 49 note in days.csv or check a source row for Werpoes. |

For the lower layers: u05-2.md row H says "point to one town or trail named as approximate", but no village site is drawn now. Its repair should point only to the trail or to Manahatta.

Fixed and re-checked
- s05.md:23 ownership sentence. Re-read against line 48 and the table: they agree now. `unitplan.py check social-studies-grade-1`: all PASS. `printday.py check social-studies-grade-1`: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-1:5": {"docs/courses/social-studies-grade-1/s05.md": "9d4aec41e4ce8361"}} -->
