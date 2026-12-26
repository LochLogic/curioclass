STATUS: PASS
Line: section math-grade-2 7.3

Read cold: the section plan docs/courses/math-grade-2/u07-3.md in full, all pieces in courses/math-grade-2/u07-3/ (opener, five exit slips, key-exits, key-practice, method-sort-cards, subtraction-sort-cards, return-cards, written-work-mat, mixed-subtraction), and the five days. Judged against s07.md, the days.csv rows 121-125, items.csv, wrongs.csv, errors.csv and handbacks.csv rows for the section, DEFAULTS.md, ENGINES.md and LESSON-DAY/UNIT-PLAN rules. Every exit, wrong response, shape, code, minute split, hearing group (A to E over 121 to 125, 6 a day, 30 children once) and hand-off agrees with the data word for word. I checked every key and practice answer arithmetically (all correct, including the sort rows 793, 645, 628 and cards 915/915/577/637). No FIRM found. The plan passes unitplan check and daycheck is clean.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-grade-2/u07-3/opener.md (Mathematics) | SOFT | content | Defined "decompose" as "break a unit into equal smaller parts", while the plan (sec 8), student page 122 and days say "break a whole into parts". | Changed to "Decompose means break a whole into parts. Here a ten becomes ...". Done. |
| courses/math-grade-2/u07-3/exit-124.md | SOFT | key | Printed cue "each needed trade" is plural and hints that more than one trade exists, softening the "hidden second exchange" shape. Not a giveaway of the key (a child can still mark only the ones). | None; stem is item data (items.csv s07-X124). If the coordinator wants it tighter: "Mark the digits that show the trades this subtraction needs." |
| docs/courses/math-grade-2/u07-3.md section 3 (X125 plus X125-check) | SOFT | timing | Two items answered inside the same 2-minute paper mark (the second needs the first answer). Tight for grade 2 but the 7-minute exit still sums (2 + 6 x 45 s + 30 s = 7 min). | None needed; watch in a first teaching. |
| courses/math-grade-2/u07-3/return-cards.md | SOFT | other | One sheet prints all five days' cards; a child holding it sees later days' numbers (no keys). Days say to cut apart only today's cards. | None; the days already cut it apart. |

Counts: 0 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: days.csv row 125, column `shows`: "= s07-X125 s07-X125-check s07-S5-check" lists s07-S5-check, an item in unit 7.4 on day 131 (items.csv), not a day 125 item. Remove "s07-S5-check" from that cell. Also (7.4's reader may own this): items.csv s07-S5 / s07-S5-check use 518 − 214 = 304, but s07.md day 131 row says S5 is 263 + box = 518, answer 255, check 518 − 263 = 255.
For the layer above: none
For the layers below: none (the five days were read in the days report; fixes there are listed in it).
Checked / not checked:
- Checked: plan vs data copies, every key and practice answer, piece contents, hand-offs 120 to 126, hearing rotation, minute sums per day (60), I1 to I4 per day, 150-word student pages, no em dashes, US spelling.
- Not checked: 7.4 pieces and days; images (none to judge); u05-1 slip and exchange-piece files beyond reading their content.
The read found 0 FIRM. Fixed and re-checked: none needed in the plan; one SOFT wording fix in opener.md.
Checks after fixes: clean (daycheck 0 FAIL, unitplan check PASS for u07-3.md, dayshape only the I4 note that every child answers the exit).

<!-- read-hashes {"section:math-grade-2:7.3": {"courses/math-grade-2/u07-3/exit-121.md": "da65379a35a54e37", "courses/math-grade-2/u07-3/exit-122.md": "661c50115a66b91e", "courses/math-grade-2/u07-3/exit-123.md": "02ed6a9e028183fd", "courses/math-grade-2/u07-3/exit-124.md": "8a7b9543584799a7", "courses/math-grade-2/u07-3/exit-125.md": "818e5202a9b22aa7", "courses/math-grade-2/u07-3/key-exits.md": "300fb14453ef1019", "courses/math-grade-2/u07-3/key-practice.md": "44a5ef4e7ae571e3", "courses/math-grade-2/u07-3/method-sort-cards.md": "322405068fdd0a2d", "courses/math-grade-2/u07-3/mixed-subtraction.md": "0453d19b428c7aac", "courses/math-grade-2/u07-3/opener.md": "163fb20e66c070d3", "courses/math-grade-2/u07-3/return-cards.md": "d0d243ba93d7ce9c", "courses/math-grade-2/u07-3/subtraction-sort-cards.md": "5dbd79396660e583", "courses/math-grade-2/u07-3/written-work-mat.md": "c2f92e55f167901f", "docs/courses/math-grade-2/u07-3.md": "78dc23f1f1fd2c27"}} -->
