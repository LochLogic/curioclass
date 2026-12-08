STATUS: PASS
RIPPLE: none

Small-change read of s07.md against its last full read. The parent diff is empty. The day 79 paper minutes now fit: 4 x 2.5 + 2 x 3.5 = 17, plus 3 minutes in a spoken group, with the rest for handing in. Item 1 adds that Colorado is a state in our country. Item 2 asks "what a good community member does" and accepts any fitting quality card. The day 69 and day 75 exits were rewritten to match items.csv s07-X69, s07-X69b and s07-X75. Two faults were found in the changed rows and fixed. After the fixes the unit agrees with items.csv.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/s07.md:70 | FIRM | Day 69's card said "Omar was born in another country and is a citizen now", with Omar as the key to "who became a citizen later". The unit's own Limits (line 26: birth abroad does not prove noncitizenship) mean the card does not support that key, because a person born abroad can be a citizen from birth. The spoken key ("followed the steps the law sets") also had no support on the card. items.csv s07-X69 already says he became a citizen as an adult. | Fixed: "Omar was born in another country and became a citizen as an adult, by following the steps the law sets." |
| docs/courses/social-studies-grade-1/s07.md:76 | FIRM | Day 75 accepted only "cooperation or helpfulness". items.csv s07-X75 scores any fitting quality card (cooperate, fair, helpful or caring), so the unit contradicted the scoring. | Fixed: "Accept any quality that fits, such as cooperation, fairness, helpfulness or caring, with the shared-tub detail." |
| docs/courses/social-studies-grade-1/s07.md:58 | SOFT | Item 2 names "the six quality cards", but the unit never lists or introduces them. | Optional: name the six cards once, in field 2 or field 8. |

For the lower layers: none.

Fixed and re-checked
- s07.md:70 day 69 Omar card. Re-read against line 26 and s07-X69: they agree now.
- s07.md:76 day 75 accepted qualities. Re-read against s07-X75: they agree now.
- `unitplan.py check social-studies-grade-1`: all PASS. `printday.py check social-studies-grade-1`: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-1:7": {"docs/courses/social-studies-grade-1/s07.md": "25278ca4aa2adc43"}} -->
