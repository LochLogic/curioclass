# Key read: social studies kindergarten, unit 3 (2026-12-01)

Run: social-studies-kindergarten-u03-20261201-1. A first full key read of 36 named items (s03-X20 to s03-X30e and s03-E1 to s03-E7), done by a fresh reader who had never seen this unit, under docs/pipeline/briefs/key-read.md Parts 1 and 2. Directions file: _scratch/keyread/directions-social-studies-kindergarten-u03.md (sample class records for Child A).

Result: **fail**. 36 items, 35 solved cold, 1 exposed (s03-X25), 0 unsolved. Twelve items carry a blocking fault.

## Exposure

- **s03-X25.** The card spec courses/social-studies-kindergarten/u03-3/cards-exit-24-26.md line 24 reads "circle the block that stands for the tree (the left block)". I saw it through `view` before I solved the item. The answer is easy to find anyway, but the item counts as exposed.

Files I opened before reveal: docs/pipeline/briefs/key-read.md, the packet.md and answers.csv in the run folder, the directions file, and through `keyread.py view` these pages: u03-1/cards-exit-20-21.md, u03-2/cards-exit-22-23.md, u03-2/two-world-maps.md, u03-2/sheet-land-and-water.md, u03-3/cards-exit-24-26.md, u03-3/sheet-drawn-map.md, u03-3/d025.md, u03-3/d026.md, u03-4/cards-exit-27-28-30.md, u03-4/school-garden.md, u03-4/cards-address-strips.md, u03-4/maps-state-and-street.md, u03-4/response-rows.md, u03-4/d028.md, u03-4/d029.md, u03-4/d030.md. My helper folder was _scratch/l87/tmp/social-studies-kindergarten-read-u3-r1/. It holds a draft I saved before I viewed response-rows.md, plus the script that filled answers.csv.

After reveal I opened AGENTS.md. I ran grep on the four card pages above and on data/plans/social-studies-kindergarten/items.csv to get line numbers, and I ran ledger.py show with filters.

## Blocking faults

1. **s03-X20: the question gives the answer away** (stage: section plan and page). The spoken prompt asks "Which child is between the drum and the easel? Say where that child is." The child only has to repeat "between the drum and the easel", so key step 3 ("says the relation with a position word") checks nothing. Change u03-1/cards-exit-20-21.md line 18 and items.csv line 62 to: Spoken, from here: "Where is the drum? Name the two things beside it." Change the key to: "The drum is between the dotted child and the striped child."
2. **s03-X28: the task does not say which town** (stage: page). The state map has two labeled dots, and the card never says which town to circle. A child who circles Reed Town is following the words as printed. Change u03-4/cards-exit-27-28-30.md line 22 to: "**Mark:** circle Lake Town on the state map and the school on the street map. **Spoken:** "Find Lake Town on the state map, then the school on the street map. What street helps you?"" In items.csv line 75, use "Mark: circle Lake Town on the state map."
3. **s03-X30e: the same fault** (stage: page). Change u03-4/cards-exit-27-28-30.md line 36 to: "Show Mill Town, then the school. Which street helps you?" In items.csv line 83, use "Show Mill Town on the state map, then the school on the street map."
4. **s03-X30: the key scores a step the task never asks for** (stage: section plan and page). The steps include "where each is, with a position word", but the prompt only says "locate". The key's "the school beside the orchard" also needs the orchard, which has no symbol in the key, and the picture stays face down while the child marks. A child who circles both symbols and says "on the bridge" would lose a step. Change u03-4/cards-exit-27-28-30.md line 28 and items.csv line 78 to: Spoken: "Use the key to find the school and the bridge. What is the bridge over? How do people cross the stream?" Change the key step to "the bridge is over the stream".
5. **s03-E2e: two printed forms** (stage: page). u03-4/response-rows.md line 18 asks "What does each help us see together?" but the item and its key ask "Why does each map have a different middle?" and expect "the maker chose". A right answer to the printed question would be marked wrong. Change line 18 to end: "What is in the middle of each? Why does each map have a different middle?"
6. **s03-E3: two printed forms** (stage: page). Row 3 (u03-4/response-rows.md line 22) uses a card with a crossing, a bench and a shop, and asks "Show two places on this card. What is near the school where you learn?" The item asks about Our Place Record and the revised map. Change line 22 to: "No new card. With the child's revised map and Our Place Record. **Spoken:** "Show a place near our school in your revised map and in Our Place Record. What is next to it? How do people use the space around it?"" Change the row 3 key at line 46 to match.
7. **s03-E3b: two printed forms, two keys, and the graph is scored twice** (stage: section plan and page). Row 3b (line 26) has the child make a new graph of three buttons and no beads. Its key at line 46 scores button pictures. The item instead asks the child to read the class picture graph, and s03-E4b scores reading that same graph a second time. Change line 26 to: "**Spoken:** "Then on School Garden: Use the key to show two places. How does the pond affect the path?"" Drop the graph question from items.csv line 91 and from the row 3b key, and leave the class graph to s03-E4b.
8. **s03-E4, s03-E4c: the printed prompt is different** (stage: page). Row 4 (line 30) asks "What did you change? Show me." about the "day 28 map or model". The items ask "Show the real feature you represented" and "How does your drawing match your model and our place?" about the revised model and the redrawn map. Row 4's key (line 46) scores "changes keyed to the feedback". Change line 30 to: "The child's revised model and redrawn map. **Spoken:** "Show the real feature you represented. How does your drawing match your model and our place?"" Change the row 4 key at line 46 to match. I could not see a day 28 step that asks children to revise the model, only "My map, again" on d028. If none exists, E4 scores something no one is asked to do.
9. **s03-E4b: it is checked against the wrong patch** (stage: page). Row 4 (line 30) says "The revised graph counts are checked against the table patch as in row 3b", which is the buttons. The item scores the class's tree and rock counts. Change that sentence to: "Ask: "Show how many trees and how many rocks we counted. Where is the mark for each one?" Check the marks against the class's revised graph record."
10. **s03-E6: unclear task** (stage: section plan). The stem (items.csv line 96) says "fresh unmarked maps" but then asks "Find our town ... Read the labels", while row 6 (line 38) and the key use a town dot. A teacher who prints an unmarked map leaves the child nothing to find. Change "On fresh unmarked maps of our state and of our town" to "On fresh maps of our state, with our town's dot and label, and of our town".

Close flags: --bad s03-X20, s03-X28, s03-X30, s03-X30e, s03-E2e, s03-E3, s03-E3b, s03-E4, s03-E4c, s03-E4b, s03-E6.

## Small faults

- s03-X20, wrong answer J: "Circles the child beside the drum only". Both children are beside the drum. Change it to "Circles the child in the dotted shirt, at the left end". (data)
- s03-X24b: card line 18 says "Show me in the key what it is." and the item says "what the one you pointed to is". It means the same thing; use the item's words on the card. (page)
- s03-X25: remove "(the left block)" from cards-exit-24-26.md line 24. The key already lives in key-exits-24-26.md. (page)
- s03-X27: card line 16 says "circle the street, then the state", while the item and key say "token". Use "put a token on the street strip, then on the state strip" on the card. Also, the ledger's day 27 row says "number named by the teacher", yet the X27 key scores the child naming the number. I am not sure this matters, since the number is the only numeral. (page, data)
- s03-E4 and s03-E4c both rest on the same placement evidence (placed where seen, and matches the place). They are distinct enough, but a teacher may mark one error twice. (section plan)
- s03-X30d: Fairview, Texas is a real town name, so "not a place to visit" may not hold for 12 Aster Court. Use a town name that is clearly made up. (page)
- Rule 4: "swing" comes back in the u06-1 exit cases (ledger). That is a later unit's concern, and here it is only a word.

## Mismatches that were my error

- s03-E7: my answer gave a claim and a detail but did not join them with "because", which the key requires. The key is right and the prompt ("explain") fits it.
- s03-X21b: I answered "next to the slide, on its left". The key wants "left of"; mine meets it.
- s03-E2c: my answer covered the flat-map half; the key accepts either half. It matches.

All other items matched the key.

## Step 6 checks

- Rule 4: I searched the ledger with filters for easel, sandbox, courtyard, rain barrel, bird feeder, cups, Cedar Road, Pine Town, Willow, Heron, Aster Court, Fairview, Meadow Lane, Clearwater, orchard, crescent, pond, garden, bench, bridge, swing, island, globe, Africa, Indian Ocean and address. No earlier course in the subject holds any of them. Within the course, School Garden is logged only for day 29, and the day 30 table address (21 Maple Court) differs from X30d. There is no number-only reuse.
- Sources: I opened no source rows. I only judged these facts: the ocean names (two-world-maps.md cites NOAA), that an island can sit near the middle of an Indian Ocean map and near the right edge of an Americas map, and the land shapes (Natural Earth). There were no browser checks.
- Held pages: the student pages I viewed (d025, d026, d028, d029, d030) print nothing from School Garden or the day 29 rows. I did not check the day 20 to 24 or day 27 pages for early printing.
- One more point: u03-4/response-rows.md line 46 prints a full row key on the same page as the rows. `view` held it back from me before reveal. If teachers print that page and lay it out for children, the key should move to a teacher-only page. reveal listed no page as held back, so I am not sure how this page is used.

## Not checked, and rules

I did not check the day 20 to 28 teacher pages, wrongs.csv beyond what reveal showed, source rows, or the day goal wording against the standards. I broke no rule I know of. After reveal I ran grep on items.csv only to get line numbers.
