STATUS: PASS
Line: section social-studies-grade-2 5.3

Read: the section plan u05-3.md in full, all 14 piece files in courses/social-studies-grade-2/u05-3/ (opener, six card pieces, two blanks, exit cards, key), against s05.md, the days.csv rows 63 to 67, items.csv, sources.csv, handbacks.csv, DEFAULTS.md and the engine rules. The plan agrees with the data on days, minutes (7/5/6/10/3/4, 6/6/6/10/3/4, 6/6/5/10/3/5, 6/7/5/10/3/4, 5/5/6/10/4/5, each 35), exits, errors and carry. Four content faults (an unsupported claim, a date that contradicts its source, an unsourced strip credit, a stray claim on a card) are fixed. The mechanical checks were clean before and after.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-2/u05-3.md:14 | FIRM | content | Says Angel Island held "some newcomers, most of them Chinese". Source 66B (By the Numbers) says Chinese newcomers were one third of those held and were held longer; its note says the plan's "most of them Chinese" is not supported. | Reworded to: held for weeks, months, a few about two years; Chinese newcomers held longer than others; "most of them Chinese" not supported (66B, 66C). The days.csv and s05 goal still say "most", so it is listed for the layer above. |
| blank-dated-strip-65.md:23 | FIRM | content | Cherokee removal printed "1838 and 1839"; source 61B, the Removal Caption (day 64) and X64 say 1837 to 1839. | Now "1837 to 1839". |
| blank-dated-strip-65.md:32 | FIRM | content | Ellis Island sentence "closed in 1954" credited to an "Ellis Island fact sheet, read December 2026". No such source row exists; the course row (65C, history and culture page, read November 2026) gives 1892 to 1924, and d065 credits that page. | Credit now matches 65C, read November 2026; the sentence is "It opened in 1892." |
| cards-nations-64.md:14 | FIRM | content | Eastern Band card says Cherokee people "stayed and rebuilt"; source 64B supports only that a small group had permission to remain. | Now "Some Cherokee people stayed in their North Carolina homeland." |
| blank-dated-strip-65.md:7, cards-exits-63-67.md (Day 65) | SOFT | safety | "Cut the cards apart" and "token to cut out" while materials list no scissors and the d065 Warm-up is 6 min. | Fixed: the teacher has cut the cards; the A token is already cut out. |
| u05-3.md section 11 | SOFT | other | "Still to make" lists pieces that now exist (nation cards, strip, exit cards, summaries). | Not changed; stale text only. |

Counts: 4 FIRM, 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none to a CSV cell except as below under the layer above.
For the layer above:
- days.csv row 66 goal and s05.md line 192: "some newcomers, most of them Chinese, were held for weeks, months, and for some people up to two years" -> "some newcomers were held for weeks, months, and for some people up to two years, and Chinese newcomers were held longer than others, because a law kept most Chinese people out". Evidence: sources.csv 66B note ("the plan's 'most of them Chinese' is not supported"; Chinese immigrants were one third of all detained). Also the item map in that row ("most of them Chinese = s05-X66") needs the new phrase mapped.
- items.csv s05-X65c / s05-X65: X65c puts the A token at 1920, the same case and numbers the Teach and Together model (Anna 1920, told 1991) and P65-4 asks. Suggest an invented teller with fresh years on the exit, e.g. "Ria came in 1950 and told it in 2010" on a strip that holds those years. SOFT; the exit still needs the child to place a token alone.
For the layers below: see the days report (d066 false "most newcomers held there were Chinese", fixed; d067 Chart 2 hand-off, fixed; d063 warm-up repair arithmetic).
Checked / not checked:
- Checked: plan vs data copies (X63 to X67c word for word), pieces vs sources.csv, handbacks, hand-off lines, safety and dignity wording, no em dashes.
- Not checked: art (none drawn), live source pages (relied on sources.csv checked notes), any CSV beyond the rows named.
The read found 4 FIRM. Fixed and re-checked: 1. u05-3.md line 14 Angel Island sentence. 2. blank-dated-strip-65.md removal dates. 3. blank-dated-strip-65.md Ellis Island sentence and credit. 4. cards-nations-64.md "rebuilt" removed. Also the two SOFT cutting fixes.
Checks after fixes: clean

<!-- read-hashes {"section:social-studies-grade-2:5.3": {"courses/social-studies-grade-2/u05-3/blank-dated-strip-65.md": "9b8ac9ecedf9ef80", "courses/social-studies-grade-2/u05-3/blank-two-charts-67.md": "f8a53c2103b0ce13", "courses/social-studies-grade-2/u05-3/cards-day-66.md": "710b3416bfc7368b", "courses/social-studies-grade-2/u05-3/cards-exits-63-67.md": "2b18f5644e4fd9da", "courses/social-studies-grade-2/u05-3/cards-immigrant-sort-63.md": "24795157f8d3795f", "courses/social-studies-grade-2/u05-3/cards-nations-64.md": "a469905f1ba4a31e", "courses/social-studies-grade-2/u05-3/cards-repairs-64-68.md": "fff0e9c43ebe1b9b", "courses/social-studies-grade-2/u05-3/cards-summaries-newcomers.md": "a2ad2523f19ed36c", "courses/social-studies-grade-2/u05-3/key-exits-63-67.md": "0a282972db4a1562", "courses/social-studies-grade-2/u05-3/opener.md": "2c9d3eee83715033", "docs/courses/social-studies-grade-2/u05-3.md": "c21c552f4f058854"}} -->
