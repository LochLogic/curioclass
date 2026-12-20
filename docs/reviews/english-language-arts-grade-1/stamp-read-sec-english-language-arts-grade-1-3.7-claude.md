STATUS: PASS
Line: section english-language-arts-grade-1 3.7

Read cold: the section plan docs/courses/english-language-arts-grade-1/u03-7.md in full, the three pieces (opener, share-card-day106, cards-exits-106-107), the unit plan s03, days.csv rows 106-107, items, wrongs, handbacks, sources and ledger rows, DEFAULTS, ENGINES and the texts the pieces cite. Agreement with days.csv, items.csv (keys, wrongs, minutes) and handbacks is good. Six FIRM faults in the plan (tail vs beak, "wide", a false pelican reason, an overfull 107 first part, a heading "Sharp Claws" that does not exist, a reread line that gave away the A retry) were fixed in the plan. No child page prints a key.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-7.md section 4, error A row | FIRM | content | Says "the swallow's beak is the topic", but the swallow card (cards-exits-106-107 note; sources f33) is about its forked tail. | Changed to "the swallow's tail is the topic". |
| u03-7.md section 9 (English learners) | FIRM | content | Word list "wide" belongs to the dropped beak card; the card has "forked". | Replaced "wide" with "forked". |
| u03-7.md section 1, third must-explain point | FIRM | content | Says the pelican "has been taught"; no text of the course teaches it (g1-u3-01 lists the pelican only as reserved and left out). The real reason is that the swallow fact is sourced (g1-u3-f33) and no pelican fact is. | Reworded to the sourced reason. |
| u03-7.md day 107 block 1 | FIRM | timing | "Four five-minute turns" fill the whole 20 minutes, leaving 0 for returning 30 papers, the private mark and the redirect (about 1 + 1 + 2 min). | "Four four-minute turns after about four minutes to return, mark and redirect": 4 + 16 = 20. |
| u03-7.md day 107 block 1 | FIRM | content | "Sharp Claws" is not a heading in any text taught before 107 (it appears first on day 110). | Now "Feet for Grasping in Feet That Help" (contents, heading, sentence all exist). |
| u03-7.md day 107 block 2 | FIRM | engine | "Reread for the fact about its tail" names the card's topic and so hands the A-gap retry its answer. | "Reread for one fact the card states." |
| u03-7.md day 106 teach | SOFT | content | "Reread Mina's first page" but observer and notice are on page 2. | "first two pages". |
| u03-7.md day 106 block 4 | SOFT | handoff | "the last exit" is unclear (104 and 105 are Check days with no exit). | "day 103's exit". |
| u03-7.md day 107 block 1 | SOFT | handoff | B (from X106a) was routed to 107 by the error table but no 107 group named it. | Added "pointing to each fact's source line first for B" to the A to C group. |
| u03-7.md day 106 Share | SOFT | one-adult | 24 minutes of "other tables rehearse quietly" is long for grade 1. | Not changed; consider a listening job for the audience tables. |
| u03-7 section 3 and days (X106-F, X107-F) | SOFT | engine | The dictated exit sentences ("Duke ate a pancake.", "Pete hums tunes.") are the same sentences dictated in Together. The item stems are data, so only the lesson sentence could change. | Not changed. |

Counts: 6 FIRM (all fixed), 5 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- ledger.csv line 265 (u03-7 planned case): "the swallow with a wide beak" should read "the swallow with a long, forked tail" (the written card and sources f33 say tail).
- handbacks.csv: 106,107 has only X106b (D). X106a's wrong answer is B and the section plan routes B to 107. Add "106,107,s03-X106a,repair,5,B,point to the source line before sharing a fact, on a fresh card". Also the 107 turns are now four minutes against the 5 in handbacks 106,107: set minutes to 4 or leave 5 if plan.py insists.
For the layer above:
- s03.md line 141 reserves a pelican card for 107. No pelican fact is sourced in sources.csv and the ledger already replaced a pelican card on 98 (f23). Change the 107 sentence to: On 107, use "A swallow has a long, forked tail. It catches insects in the air." (glossary: forked), and update the matching line in the day 107 plan references.
- s03.md line 325 (exit table) lists day 106 as "A woodpecker drills wood with its beak." but items.csv s03-X106a/b use the merganser card. Change line 325 to the merganser card text.
- The 107 exit reads Heron by the Water, page 2, Waiting, which day 97 read whole (g1-u3-01 read-on days). DEFAULTS asks for a reserved or unread part. Layer above's choice; flagged only.
For the layers below: none beyond the day fixes below.
Checked / not checked:
- Checked: plan against s03, days.csv, items, wrongs, handbacks, sources f32/f33; pieces; texts cited; part minutes (60+60 both days); invariants.
- Not checked: images (out of scope); the swallow card's pictures, which do not exist yet; docs/reviews and git (per brief).
The read found 6 FIRM. Fixed and re-checked: (1) error A tail, (2) forked word, (3) pelican reason, (4) four four-minute turns, (5) Feet for Grasping, (6) reread line, plus the SOFT edits listed.
Checks after fixes: clean

<!-- read-hashes {"section:english-language-arts-grade-1:3.7": {"courses/english-language-arts-grade-1/u03-7/cards-exits-106-107.md": "f61f9bf8dca73ed4", "courses/english-language-arts-grade-1/u03-7/opener.md": "70f34ed655290baa", "courses/english-language-arts-grade-1/u03-7/share-card-day106.md": "72fdd834a933209c", "docs/courses/english-language-arts-grade-1/u03-7.md": "f030273d5c7ee79f"}} -->
