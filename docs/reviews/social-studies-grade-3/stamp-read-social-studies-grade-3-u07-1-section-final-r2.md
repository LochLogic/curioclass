STATUS: PASS
Line: section social-studies-grade-3 7.1 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-3/u07-1.md in full and its nine pieces (cards-day142, cards-day143, cards-day144, cards-day145, cards-exits-141-145, key-exits-141-145, record, opener, family), against s07.md, days.csv rows 141 to 145 and 159, the s07 rows of items.csv and sources.csv, DEFAULTS.md, UNIT-PLAN.md and the social studies lens. As found the read failed on six FIRMs: the plan's E145 was an older card that no longer matches the printed card or items.csv; the day 143 card sent the teacher to the reserved map A (Buell 1784, sources.csv U7B) as the teaching map; the plan's field 11 still named a made-up "Kestrel River Nation" that appears nowhere; the family note left out the unit plan's family-chosen interview questions and "immigration status never required"; the opener said enslaved people were by definition people forced to move; and the plan listed Q2 as its only owned item though items.csv gives it R1 too. All six are fixed in the section's own files. Minutes add to 40 on every day; the facts on the Boston cards (Wheatley 1761, Rivoire at thirteen, the 1980 and 2024 counts, Maine until 1820, Carleton's 1798 sheet excluding Maine) match their sources.csv rows.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u07-1.md:35 | FIRM | plan contradicts its piece and data | E145 printed Lena "taken from her home by force", Ask 1 "Was Lena's move chosen or forced?", key "forced"; the card, items.csv s07-E145 and the built key ask "Which card shows a move that was chosen?" with key "Joel's card" | Fixed: E145 now copies the card's Lena text, both asks and the items.csv key and wrongs |
| courses/social-studies-grade-3/u07-1/cards-day143.md:10 | FIRM | wrong fact; reserved source used in teaching | Teaching map named "a Massachusetts map by Buell and Carleton, 1784 (U7B)": 1784 Buell is map A, reserved for day 159; the plan and unit plan teach Carleton's 1798 sheet | Fixed: names Carleton's 1798 sheet, title leaving out Maine, a separate Maine outline, Library of Congress exhibit, source to check |
| docs/courses/social-studies-grade-3/u07-1.md:153 | FIRM | plan contradicts itself | Field 11 says "the Kestrel River Nation is a made-up name, said aloud to be made up"; no card names it (E142 is a farm family), so the line invites a teacher to voice an invented nation | Fixed: the line now says the E142 farm book and family are made up and no nation is invented |
| courses/social-studies-grade-3/u07-1/family.md:14, 23 | FIRM | sensitivity control missing; contradicts unit field 9 | Note omits that families choose the interview questions or use the supplied interview and that personal histories and immigration status are never required; Spanish "religion" lacked its accent | Fixed: two sentences added in English and Spanish (about 120 English words), plus the safe class contribution; "religión" |
| courses/social-studies-grade-3/u07-1/opener.md:19 | FIRM | wrong fact | "Enslaved people were people who were forced to move": many enslaved people in Boston were born there; the defining fact is forced unpaid work | Fixed: "Enslaved people were forced to work and were not paid; many were forced to move" |
| docs/courses/social-studies-grade-3/u07-1.md:28 | FIRM | owned items disagree with data | Owned items list Q2 only; items.csv gives 7.1 s07-R1 (D1.1.3-5, the day 141 explanation revised and scored on 159) as well | Fixed: R1 added to the owned line |
| courses/social-studies-grade-3/u07-1/cards-exits-141-145.md:10 | SOFT | label wording | Cards print "made up, for practice"; the plan header and unit plan say print "invented for practice" | Either print "invented for practice" or change the plan header line to the cards' words |
| docs/courses/social-studies-grade-3/u07-1.md:32 | SOFT | differs from unit plan row | E142 (and items.csv) use a made-up farm family's book; s07 field 5 row 142 describes "a nation's own record". The section's choice avoids inventing a nation and tests the same error A | Layer above: align the s07 row to items.csv |
| docs/courses/social-studies-grade-3/u07-1.md:31 | SOFT | key overlap | "Shown with help: a reason with no one else in it" is also the wrong answer filed as I | Make "shown with help" a reason naming someone else with no reason given |
| key-exits-141-145.md:55, 59 (built) | SOFT | item row wording | E145 answer adds "Lena was made to leave and was not allowed to go" (reads self-contradictory); E145b wrong "Because Lena came to work" is filed under B but answers a different card | Layer above: items/wrongs rows |
| s07-Q2b (owned by 7.1) | SOFT | check reuses taught case | For a Massachusetts class Q2b asks why Boston grew: the worked case of days 141 to 145, the harbor trade compared on 144 and the unit 5 harbor chain | Layer above: name a different town on Buell's map with a fresh sourced note |
| u07-1.md days 141 to 145 | SOFT | plan.py shape-note FAIL | No "Shared shape" note per day (91 such lines across the whole course; baseline, a rule rollout) | Add a one-line Shared shape note per day when the course takes the rule |

Counts: 6 FIRM, 6 SOFT.

Items whose printed task or key changed: none (the plan's E145 text now copies the card and items.csv; no printed card or key changed).
For the layer above: (1) sources.csv U7B conflates Buell 1784 (map A) and Carleton 1798 (day 143) in one row, with days "143 159", and its url loc.gov/item/2002706095 is the Long Wharf engraving s07 field 10 names for day 141: split into a Buell row (day 159) and a Carleton row (day 143) with their own item urls. (2) s07 field 5 row 142: replace "a nation's own record of living there" with the farm-book case items.csv s07-E142 holds. (3) s07-Q2b and the s07 Massachusetts reserve note: name a town other than Boston. (4) s07-R1 is scored on day 159 (D1.1.3-5) but days.csv day 159 codes omit D1.1.3-5: add it or retire R1. (5) items s07-E145 answer: "Joel's card. His family took a train for a factory job; Lena was made to work and not allowed to leave."
For the layers below: d143 and d159 may still name "Buell and Carleton 1784" (d159 line 16 does): realign to Carleton 1798 for teaching and Buell 1784 for map A.

Checked:
- Every day's parts sum to 40; retrieval rows match s07 field 4; exits measure the day's goal on a new made-up case.
- E141 to E145b printed cards against items.csv and the built key: one ask each, every right answer credited.
- Boston facts against sources.csv U7P, U7Q, U7R, U5X, U7M; Native nation named from its own page, present tense, no child speaks for a nation.
- No child asked about family, status, money or religion; slavery named plainly; Denver framed as settler growth.
- printday.py check, keypages.py check: no FAIL.

Not checked: day files.

The read found 6 FIRM. Fixed and re-checked: (1) u07-1.md E145 realigned to the card and items.csv. (2) cards-day143.md teaching map is Carleton 1798, map A not named. (3) u07-1.md field 11 Kestrel line replaced. (4) family.md English and Spanish carry family-chosen questions, no status or personal history required, the safe contribution; accent fixed. (5) opener.md enslavement line corrected. (6) u07-1.md owned items add R1.
Checks: unitplan.py PASS for u07-1.md; plan.py lines for u07-1.md are the baseline shape-note lines only; gate.py: 0 new failing lines against the baseline. Result after fixes: PASS.

## Re-check after the layer-above changes (small-change read)

RIPPLE: none

Delta read of section 7.1 against the layer-above changes: the s07 diff (MA.3.T1.2 row now owned by 7.2 with Q1 to Q1c; Q2 Massachusetts reserve now Springfield from U7V on Buell's 1784 map U7B; P0a now scores the revised day 142, 146 and 147 records as R2 to R2c; exit table rows 142 to 145 now carry the E142, E144 and E145 cards), the changed rows (s07-E145 answer, s07-Q2b Springfield, sources U7B split into U7B, U7C, U7V and U7L) and the own-file change in key-exits-141-145.md. The section's exits (E142 farm book, E143, E144 Cask Lake, E145 Lena and Joel) match the new unit plan rows and items.csv word for word on keys and error letters. Day 143 teaches Carleton's 1798 sheet (now U7C), map A stays reserved, and day 144's own-state note excludes map A's town, so Springfield stays unseen. The key-exits change (E145 answer "Lena was made to work and not allowed to leave") now agrees with the printed Lena card and items.csv, and clears the earlier SOFT. One FIRM: the plan still called the day 142 note practice only, while the unit plan now scores its revised version as R2. Fixed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u07-1.md:28 | FIRM | "The day 142 and 145 research notes feed P0a, practice only here" contradicts s07's P0a and row 142: the revised day 142 note is scored on day 159 as R2 (items.csv s07-R2, owned by 7.2) | Fixed: day 142 note is practice here, revised on day 158 and scored as R2 (owned by 7.2); day 145 record practice only |
| courses/social-studies-grade-3/u07-1/key-exits-141-145.md:59 | SOFT | E145b wrong "Because Lena came to work" (B) answers about the other card (carried from the full read) | Layer above: wrongs.csv row for s07-E145b |

Fixed and re-checked:
- u07-1.md line 28 now matches s07 P0a, the s07 exit row for 142 and items.csv s07-R2; d142.md ("Practice, revised on day 158") agrees, so nothing below changes. unitplan.py check: PASS on every file. printday.py check: the only FAIL lines are s05-S1 to s05-S8 (unit 5, day 120), none in this section.

<!-- read-hashes {"section:social-studies-grade-3:7.1": {"courses/social-studies-grade-3/u07-1/cards-day142.md": "baba7d05e38ff986", "courses/social-studies-grade-3/u07-1/cards-day143.md": "d9d78bda8c962dcb", "courses/social-studies-grade-3/u07-1/cards-day144.md": "f99091312a2a96db", "courses/social-studies-grade-3/u07-1/cards-day145.md": "e520fdc1711c5983", "courses/social-studies-grade-3/u07-1/cards-exits-141-145.md": "1fff54a081e6349b", "courses/social-studies-grade-3/u07-1/family.md": "03f59a1fca229b94", "courses/social-studies-grade-3/u07-1/key-exits-141-145.md": "b33a94968e14a62b", "courses/social-studies-grade-3/u07-1/opener.md": "9482fe1f740bdf60", "courses/social-studies-grade-3/u07-1/record.md": "139d696e5d557ac8", "docs/courses/social-studies-grade-3/u07-1.md": "89feea7ffbd0fe0e"}} -->
