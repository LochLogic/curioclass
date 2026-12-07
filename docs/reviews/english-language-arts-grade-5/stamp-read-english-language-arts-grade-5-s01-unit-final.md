STATUS: PASS
Line: unit english-language-arts-grade-5 01 (trusted final read)

Read cold: docs/courses/english-language-arts-grade-5/s01.md in full, against the frame's unit 1 row, seams, models and sensitivity column, the scope and sequence's prerequisites, text record, writing ledger and unit 1 section, days.csv days 1 to 41, the filed texts it names (g5-u1-01 to 05, the voice poem, Sharing the Room, Keeping the Books Ready), the declaration wording and the grade 5 standards it cites. Day span, sections, kinds (14, 1, 17, 9), assessed days (9, 12, 22, 28, 33 mid; 38 to 41 end), retrievals and the check-day minute budgets all agree with the data; every check sums to its check_min (9: 35; 12: 35; 22: 35; 38: 40 plus 15; 40: 15, 10, 30; 41: 20 and 15). Quotations checked against the filed texts (Radishes "A month sounded...", Mom's drink line in Green Beans, Kira's clock line in the play, The Open Door, A Place for a Voice, Articles 13 and 25) are exact. As found, the read was FAIL on three FIRMs: the plan still said the novel and play were not written and blocked their items, its stored day list had gone stale against days.csv, and its audience rule dropped the frame's episode choice and private-recording option. All three are fixed in s01.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:69 (also 153, 168, 171, 174, 175, 213, 296, 305, 306, 313, 320, 465, 466, 468) | FIRM | wrong fact, contradicts layer above | "The novel and play are not written ... Do not administer those portions" and the "awaits the novel" notes. The scope text record and ela-texts.csv list g5-u1-01 (30,572 words, 17 chapters plus the sealed day 22 annex The Blue Card) and g5-u1-04 as written. The plan itself quotes the novel on days 2 and 10 and the play on day 36. Sections 1.2, 1.4 and 1.7 hold the passage keys for 12A, 12C, 22A to 22G and 38D. As written, the plan blocked three assessment days. | Line 69 now states that both texts are written and where each passage key is solved. Each "awaits the novel" or "awaits those texts" now points to its section key or to the filed text. In field 10, the texts, models, glossary and teaching poem are marked written, and the unfinished items are listed as measures, reads and the cold key check. |
| s01.md:474-514 | FIRM | mechanical field wrong against data | The stored "Day list (from days.csv, do not edit)" was stale. Day 1 codes lacked RI.5.1, and all 41 notes were missing the current days.csv text, including the data handoffs. | Rewrote the 41 rows from days.csv (day, school day, kind, goal, codes, note), touching s01.md only. |
| s01.md:75 | FIRM | sensitivity control contradicts frame | The frame's unit 1 row says to offer every student a choice of episodes, including an ordinary farm task or a moment of help, and lets students record privately for the teacher. It scores the same craft whichever episode or audience is chosen. The plan fixed panels plus "another class or staff" as audiences and offered neither choice. | Added at the start of Audience choices: every student chooses the episode (ordinary farm task or helping moment included) and may record privately for the teacher alone. The same craft, revision and fluency are scored whichever episode or audience is chosen. |
| s01.md:45-61 | SOFT | retrieval table incomplete | The table omits days.csv retrievals on days 24 (e4-informative, e4-fluency), 25 (e4-grammar), 36 (e4-discussion, e4-fluency) and 39 (e4-writing-process). | Add four rows, or note that they repeat earlier retrievals. |
| s01.md:71 | SOFT | ledger timing | The P3 program note gets feedback after day 38 and is revised in 39B. The scope ledger says "feedback in closing response 41". This is tighter than the ledger, not against it. | Align the ledger wording at its next pass, or note the earlier cycle. |
| s01.md:121-127, 279 | SOFT | key strictness | Sentence 3, "After a pause Mira stopped": the comma after a short introductory phrase is optional in common style guides, but the key scores its absence as error AY. | Lengthen the introductory element ("After a long, quiet pause") so the comma is clearly required. |
| s01.md:47-61 | SOFT | wording | The day 3 row says "claim-evidence-reasoning" where days.csv retrieves e4-reasons-evidence (the model's source row). | Name the row id. |
| s01.md:5, 38-44 | SOFT | taste | The readiness field keeps a dangling lead-in sentence ("Earlier rows this unit assumes ...") with no table under it in the stored file. The merged facts view fills it. | None needed. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none required. Optional: days.csv day 28 could carry W.5.6 if the owner wants unit 1's typing start coded. The frame lists W.5.6 among unit 1's owned standards, but no unit 1 day codes it.
For the layers below: section plans 1.2, 1.4 and 1.7 hold the passage keys that s01 now points to. The answer-key agent should still solve 12A, 12C, 22A to 22G and 38D cold. Exemplar rows 305 to 320 still use practice examples where filed-novel examples are wanted. The section 1.6 to 1.8 plans should carry the episode choice and the private-recording option now in field 5.

Checked:
- Header span, sections, kind counts and the day list against days.csv (day list regenerated)
- Every assessed day's items and minute sums against check_min; the scored items run only after their teaching days
- Retrieval rows against days.csv retrieves and the scope prerequisites table
- Writing ledger P1 to P3, S1 and S2 against the scope; formal discussion days; weekly word-list days
- Quotations and keys against the filed novel, play, The Open Door, A Place for a Voice, Sharing the Room and Keeping the Books Ready
- Declaration Articles 1, 2, 13, 17, 23 and 25 wording; the 1948 date and resolution 217 A (III)
- The 1882 The Open Door (Oliphant) and the WWC Practice Guide 29 references
- Frame sensitivity controls; family note; no disclosure; declaration not argued as a current dispute
- unitplan.py check

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s01.md:69, with the matching "awaits" notes at 153, 168, 171, 174, 175, 213, 296, 305, 306, 313 and 320 and field 10 at 465, 466 and 468: the texts are now stated as written, with pointers to the section keys and the filed texts.
2. s01.md:474-514: day list rows regenerated from days.csv.
3. s01.md:75: episode choice, the private-recording option and equal scoring added, as the frame's unit 1 row requires.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-5:1": {"docs/courses/english-language-arts-grade-5/s01.md": "4e453ece55ef4dc5"}} -->
