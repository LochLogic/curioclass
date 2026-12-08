STATUS: PASS
RIPPLE: yes (section 4.2 owns Q3: day 88 packet A is now the Narragansett point map, homeland dot 2 and Charlestown offices square, so 4.2's map teaching and the day 75 two-panel exit should prepare reading a homeland dot against a one-place offices mark; section 4.5: packet A, Q3 and Q3b, the day 88 page and the day 89 Q3 group; section 4.1: day 74 exit now Snow Records; section 4.3: day 78 exit now the Choctaw card, and Q4 and Q6 come from the made-up Sugar Camp Record)

Small-change read of s04.md against its own diff and the scope-and-sequence diff. The lead's fix holds. Record A is a Narragansett point map: a homeland dot on the bay shore, a Charlestown square for the offices, and no boundary or shading. Its caption rests on U4F as re-read 8 December (descendants of the aboriginal people of Rhode Island; a 1524 visitor to Narragansett Bay described a large Native population). It also rests on the tribe's name, and the U4F note records the homeland wording as ours. The offices come from U4G, which gives only the office address, so calling the square "offices, not lands" is correct. Q3 and Q3b ask one thing each. The child must read the map and the caption, which is a name match but not a giveaway. The keys (dot 2; the Charlestown square) and the wrong answers (B; T) match items.csv s04-Q3 and Q3b and wrongs.csv. The rest of the packet and rubric match s04-Q1 to Q9b. The Choctaw, Noepe and Sugar Camp changes rest on U4AA, U4AB, U4I and U4Y. On the parent side, day 74 still folds into day 73 and day 87 stays as its own day. Nothing in s04 conflicts with that. I fixed two small hard faults in s04 itself (listed below).

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/s04.md:71 | FIRM | The A caption said U4F and U4G were both "checked 8 December 2026". sources.csv shows U4G checked 2026-11-21 only, with no December re-read. | Fixed: "U4F, Early History, re-read 8 December 2026, and U4G, Tribal Government, checked 21 November 2026". |
| docs/courses/social-studies-grade-3/s04.md:205 | FIRM | The response-allocation component still read "Q3 homeland; present lands". Line 71 says the square marks the offices, not lands, and Q3b now asks for the offices. | Fixed: "Q3 homeland; offices today". |
| docs/courses/social-studies-grade-3/s04.md:71 | SOFT | The caption says "long ago visitors to Narragansett Bay found many Native people". U4F records one 1524 visitor. The plural is defensible (a ship's crew) but goes beyond the row. | Prefer "a visitor long ago", or add the crew to the U4F note. |
| docs/courses/social-studies-grade-3/s04.md:82 | SOFT | The Q3 key says "the square at Charlestown, one place, the offices, not the homeland". This could be read as saying Charlestown lies outside the Narragansett homeland, which no row supports. | Say "not the homeland dot" at the next edit. |
| docs/courses/social-studies-grade-3/s04.md:82, 97 | SOFT | Error T (present lands cover the whole homeland) fits Q3b's wrong answer only loosely. That wrong answer is the homeland dot marked as the offices. | Keep T, or note in the register that T covers reading the homeland place and today's one place as the same. |
| docs/courses/social-studies-grade-3/s04.md:71 | SOFT | The A map has three dots and calls only dot 2 the homeland. If the island dot reads as a Narragansett Bay or Rhode Island island, a child could defend it. | Section writer: keep dot 3 clearly far offshore and outside Rhode Island (it echoes day 75's Aquinnah island). |

## For the layer above

- days.csv day 88 goal (s04.md:64, 271) says "locate one nation's homeland and its lands today on a map". No row supports Narragansett lands in Charlestown: U4G gives only the office address. Q3b therefore locates the tribe's offices today. Owner call: reword the goal to "where its government is today", or supply a sourced present-lands fact.

## For the lower layers

- courses/social-studies-grade-3/u04-5/d088.md:16, 21, 63 still say "Records A and C print 'made up, for practice'" and "A and C are made up". A is now the real Narragansett map, and only C is made up.
- wrongs.csv s04-Q3b note calls the homeland "the past homeland". The caption keeps the homeland in the present tense, so prefer "the homeland place taken for today's offices".

## Fixed and re-checked

- s04.md:71: the U4F and U4G check dates now match sources.csv. Re-read against U4F and U4G: they match.
- s04.md:205: the Q3 component now reads "homeland; offices today". Re-read against lines 71, 82 and 97: they agree.
- `python -X utf8 scripts/unitplan.py check social-studies-grade-3`: every file PASS after the edits.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-3:4": {"docs/courses/social-studies-grade-3/s04.md": "407e793d189437bd"}} -->
