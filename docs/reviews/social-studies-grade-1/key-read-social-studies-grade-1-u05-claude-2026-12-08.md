# Key read: social-studies-grade-1 unit 5 (Claude, 2026-12-08)

- Run: social-studies-grade-1-u05-20261208-1 (full read, ids = all, no directions file, no open points given)
- Items: 38. Solved cold: 35. Unsolved: 3 (s05-E17, s05-E18, s05-E19). Exposed: 0.
- Reader: a new Claude agent that had not written, read, reviewed or fixed any part of this unit.

## Exposure

None. Files opened before reveal: the job file (/tmp/ss-sec/g1-key-u5.md), packet.md, answers.csv, and
these pages through `keyread.py view` with `--for`:

- u05-1/cards-exits-44-47.md (X44, X44b, X45, X46, X47)
- u05-2/cards-exits-48-51.md (X48, X48b, X49, X49b, X50, X51, X51b)
- u05-3/cards-exits-52-55.md (X52, X53, X55)
- u05-3/d052.md (X52, E17, E18, E19), student page only
- u05-3/d054.md (E1 to E21), student page only
- u05-3/pictures-park-set-and-map-page.md (E17, E18, E19)
- u05-3/d053.md (X53, E17, E18, E19), student page only
- u05-3/sheet-claim-frame-unit5.md (E20)
- u05-3/d055.md (X55), student page only

No picture files were named by the packet or by `view`; all pictures are text descriptions.

## Comparison

All 35 solved answers agree with the keys, including every direction item on a turned north arrow
(X47 east = up and gate south; X55 east = left; E9 west; E10 farmland; E11 south). No mismatch came from my error.

## Faults

### Blocking

1. **s05-E12 and s05-E13: the same marks are scored twice.** E12 has the child circle Washington, D.C. and our state
   capital (plus New York City); E13 has the child circle "the stars that are capitals", which on map B are the same
   two places. A child who misses or mis-picks the state-capital star loses both items for one error.
   Suggested change: drop the mark from E13 and keep only its spoken ask ("Why are the starred places capitals?"),
   or take Washington, D.C. and the state capital out of E12's circle list. Stage: section plan, then data.

2. **s05-E1 and s05-E1b: the same key reading is scored twice, and E1's stem gives E1b's answer.** E1 says "use the
   key to circle ... the bridge", so the child finds the double line as the bridge; E1b then asks what the double
   line stands for. One misreading of that symbol fails both, and the wrong-answer rows (double line read as a road)
   are the same for both. Suggested change: make E1b ask about a different symbol on map C that no other item
   scores, for example "What do the stripes stand for?" (fields), and keep E1 as written. Stage: data.

### Small

3. **s05-E4:** a mark-only item ("circle one ocean") carries spoken wrong-answer rows ("An ocean is a big lake",
   "An ocean is a river"). Those belong to s05-E4b. Suggested change: move them to E4b, and give E4 a mark error
   such as "circles a lake or a continent". Stage: data.
4. **s05-E1b key text:** "the bridge in the story". Map C has a record, not a story. Suggested change: "the bridge on
   this map". Stage: data.
5. **s05-E12:** map B is described as an outline of the United States with no mention of state lines, so with two
   stars the child can tell "our" capital only from the spoken label. The key accepts "the label or the key star";
   the star alone cannot single it out. Suggested change: say in the packet that map B shows state lines with our
   state outlined, or accept only the label plus star. Stage: page.
6. **s05-E20:** the claim frame prints the closing ("That is one reason a town can grow."), and the day 54 packet
   lets blank frames stay up, so the closing step can be copied. It reads as a planned scaffold; note it so the
   closing look-for is not taken as independent evidence. Stage: section plan.
7. **s05-E16:** a class in Oregon used the Texas card on day 48 but is still prompted "such as Oregon". The key
   accepts the "government meets there" reason, so no score is lost. Suggested change: "such as Oregon (or Texas)".
   Stage: data.
8. **s05-X52:** "circle where it goes on the card" is two tasks in one mark and "where it goes" is loose for grade 1.
   Suggested change: "Circle the pond on the card." Stage: page.
9. **Ledger:** Oregon/Salem/Portland and Texas/Austin/Houston (real state cards, X48 and E16) have no ledger row under
   social-studies. Stage: data.

## Full-read checks (step 6)

- Rule 4 reuse: ledger searched with filters for Reed, Tern Bay, Pine Dock, Alder, Larch, Quince, Sunny Plot,
  Marsh Island, Fern River, Elm Lake, Oregon, Salem, Portland, relief, reading room and bridge. No reused case,
  picture, story or numbers found. Tern Bay relief is new and distinct from Meadow Valley (day 46) and Heron
  Valley (day 51); the ledger shows only planned/new rows inside this unit.
- Sources: I opened no source rows. Facts judged only from knowledge: Salem is Oregon's capital and Portland its
  largest city; Austin is Texas's capital and Houston larger; seven continents and five oceans as named; Washington,
  D.C. is where the national government meets. All are correct. I checked d050 only to confirm that "salt" and
  "connected" (E4b look-for) are taught; they are.
- Held material: a filtered grep of unit 5 for "Reed" and "Tern Bay" found them only in the day 54 packet, its key,
  d054, the teacher opener (names only) and the repairs card (a "never Reed" rule). No day page prints map C, its
  record or the Tern Bay relief before day 54.

## Unsolved and not checked

- s05-E17, s05-E18, s05-E19 score the child's own revised day 52 map. No sample class data was given, so I left them
  unsolved (my full-credit notes match the keys' steps).
- Not checked: the actual drawn pictures (none exist yet; all are descriptions), the teacher sections of day pages,
  the source rows, and any browser check of state government pages.
- Rules broken: none. After reveal I opened reveal.md, AGENTS.md (first part), d050 (grep for one word) and ran
  the filtered greps and ledger searches named above.
