STATUS: PASS
Line: section english-language-arts-kindergarten 4.7

Read cold: docs/courses/english-language-arts-kindergarten/u04-7.md in full and its pieces (opener, the cards and exits for 146 to 151, the practice pieces), against s04.md (fields 2, 4, 5 for F6, R1, C3 and C4, 6, 7 and U3 to U6), days.csv rows 146 to 151 (with check_min of 148, 150 and 151), the items and wrongs rows for X146 to X151, X149F, the C3, C4 and F6 items, and texts 01a, 01b, 02a, 02b and the cycle readers. Field 3 matches items.csv and keys match their pages. Day 146 runs studio: 24 of 60 minutes painting alone (40 percent, the K1 floor) and clean-up adds up (15 tables x 35 s + 75 s = 10 min). C3 and C4 add up for one adult (6 x 300 s = 30 min), and F6 (30 x 90 s = 45 min). Two FIRM were found and fixed: the section added a register letter AT for painted-over words, but AT is the course's unit 2 letter for an unclarified meaning (two meanings for one letter, and X146 printed an empty "()"), and the AQ row's example said "/n/ to /g/ in hen to hem", which is /n/ to /m/.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-kindergarten/u04-7.md:85 | FIRM | contradiction | "Register add AT" gave AT a second meaning (unit 2 already uses AT); X146 (line 33) printed "()" and the field 4 row (line 69) used AT. | Record painted-over words in words with no letter, as wrongs.csv does: X146 "(no register letter)", field 4 row "none", line 85 "Painted-over words, no register letter." with the reason. (done) |
| docs/courses/english-language-arts-kindergarten/u04-7.md:81 | FIRM | content | AQ's example "/n/ to /g/ in hen to hem" names the wrong sound. | "/n/ to /m/ in hen to hem". (done) |
| docs/courses/english-language-arts-kindergarten/u04-7.md:36 | SOFT | other | X147v2 reads Planting Together page 7, already the day 139 exit page (X139v2). | Layer above: U3 rows 139 and 147 (docs/courses/english-language-arts-kindergarten/s04.md:362, docs/courses/english-language-arts-kindergarten/s04.md:368) both point here; give one of them another page. |
| docs/courses/english-language-arts-kindergarten/u04-7.md:43 | SOFT | other | X149F's option "Tess was absent from the shed": "absent" is far above a K decodable reader's words when read aloud as an option. | "Tess was not in the shed" (data fix below). |
| docs/courses/english-language-arts-kindergarten/u04-7.md:207 | SOFT | timing | F6 tasks (10 x 3 + 60 s) fill the 90 s turn with 0 s for moves. | Cut the list read to 50 s. |
| docs/courses/english-language-arts-kindergarten/u04-7.md:158 | SOFT | data | Day 148 parts do not match check_min (R1 windows 25 vs 20, explanation rehearsal 5 vs 10), and day 150 runs F6 for 45 minutes where check_min has 20, 25, 10 and 5; field 5 asks for 45. | Lead aligns days.csv check_min for 148 and 150 to the plan (field 5 wins on 150). |

Counts: 2 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- items.csv s04-X149F option one "Tess was absent from the shed" to "Tess was not in the shed" (SOFT; key unchanged).
- days.csv check_min rows 148 and 150 to match the day parts (see above).
For the layer above:
- docs/courses/english-language-arts-kindergarten/s04.md:362 and docs/courses/english-language-arts-kindergarten/s04.md:368: U3 rows 139 and 147 both use Planting Together page 7.
- s04.md register: no letter for painted-over words; if one is wanted, it needs a letter unit 2 does not use.
- texts/gk-u4-tcw.md verse numbering (as in the 4.6 report).
For the layers below: none
Checked / not checked:
- Checked: field 3 against items.csv; keys; the register letters in field 4 against s04.md and earlier units; studio share and clean-up arithmetic; C3, C4 and F6 arithmetic; pieces against the plan.
- Not checked: art; paint safety sheet (not in scope).
The read found 2 FIRM. Fixed and re-checked:
- docs/courses/english-language-arts-kindergarten/u04-7.md:33, 69 and 85: AT now appears only in line 85's note that it is unit 2's letter (grep); wrongs.csv already carries the error in words.
- docs/courses/english-language-arts-kindergarten/u04-7.md:81: hen to hem is /n/ to /m/.
Checks after fixes: clean

<!-- read-hashes {"section:english-language-arts-kindergarten:4.7": {"courses/english-language-arts-kindergarten/u04-7/cards-exits-146-149.md": "0e546598bdca2043", "courses/english-language-arts-kindergarten/u04-7/check-cards-151.md": "6f69f9b871fd7d57", "courses/english-language-arts-kindergarten/u04-7/f6-card-150.md": "b010232cb43f97b4", "courses/english-language-arts-kindergarten/u04-7/observation-sheet-148-151.md": "5331f5c734e351fb", "courses/english-language-arts-kindergarten/u04-7/opener.md": "891aa6612598a70e", "courses/english-language-arts-kindergarten/u04-7/picture-cards-150.md": "b2bd09f2c693dc47", "courses/english-language-arts-kindergarten/u04-7/wash-sample-146.md": "eb7e1e19069be4d6", "docs/courses/english-language-arts-kindergarten/u04-7.md": "97e23e8196c9fec8"}} -->
