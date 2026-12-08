STATUS: PASS (1 new fault found and fixed)

# Page delta read, social-studies-grade-3 units 1 to 4, 2026-12-08

## Hunks checked

- u01-3/cards-exits-7-10.md Day 8 (s01-E8c): the card now has a legend and the stem names the pond's symbol. The key, items.csv and d008 (E8c in the exit box) agree. OK.
- u01-3/key-exits-7-10.md E8c: the stem matches items.csv, and the wrongs still fit. OK.
- u01-4/cards-exits-11-15.md Day 14 (s01-E14 to E14d): the placements and the four-entry key match the drawing notes and the E14 to E14d answers. The card page and the key no longer disagree. OK.
- u01-4/d015.md Tomorrow (s01-E15): the note now matches the new steps, so a hedge is no longer required. OK.
- u01-4/key-exits-11-15.md E14 wrong ("brown one") and drawing notes: these match the card and wrongs.csv. OK.
- u01-6/key-day23.md and packet-day23.md (s01-Q2e): Aspen Park is named in the printed words, and the answer and samples agree. "Aspen" is not used anywhere else in the course. s01.md:67 still fits. OK.
- items.csv s01-E8c, E15, E21, Q2e, Q7: the steps no longer require a hedge or the present tense. d015, d021, u01-4.md and u01-6.md do not require them either. OK.
- u02-2/cards-exits-28-32.md, d030.md, key-exits-28-32.md (s02-E30b): the default Alder district excerpt is labeled as invented, and its credit and Before class line agree with the key note and the E30b answer. Alder also matches the Notice A default. OK.
- u02-6/key-day47.md and items.csv (s02-Q6b): the stem asks about the card only, and the default State card prints one right (Article XIV). It is one ask. OK.
- u03-4/cards-exits-61-64.md and key-exits-61-64.md (s03-E63, E63b): the card text no longer names Ghana. The drawing notes and the card note agree with the E63 and E63b answers. OK.
- u03-4/key-exits-61-64.md E64 and items.csv s03-E64: the answer now matches the Dunmore card ("sellers share spaces where they lay out cloth"). **New fault:** the right sample in items.csv still read "one has stalls, one has bays". Fixed below.
- docs/courses/social-studies-grade-3/u03-4.md:32 and :43 (E64 and the error K row): both now say shared spaces. OK.
- u04-5/key-day88.md and packet-day88.md (s04-Q5b): the printed ask matches items.csv. It no longer repeats the answer to Q5, and it is one ask. d088 prints Q5 and Q5b together. OK.
- wrongs.csv s01-E14 ("It is the brown one."): this matches the key page. OK.
- Rows for units 5 to 7 in items.csv were not checked here (the other reader has them).

## New faults found and changed

1. s03-E64 (data/plans/social-studies-grade-3/items.csv:437, samples field): the right sample still read "one has bays" after the answer was fixed away from bays. Set with itemcopy to "Both set aside space; one has stalls, one has shared spaces. | Both are markets." and ran keypages build. The sample does not print on any key page (0 lines).

## Other small changes

- u01-4/d015.md:27 "travellers" changed to "travelers" (US spelling). This was already on the page before the fixes.

## For the lead (already there before the fixes, not changed)

- docs/courses/social-studies-grade-3/u01-4.md:37 (E14) says "The bank holds river, lake, mountains, bay, cape, shoreline." The Fenmark card has no word bank, only a four-entry key.
- docs/courses/social-studies-grade-3/s03.md:127 (day 64) says "shared delivery bays". The Dunmore card says sellers share spaces where they lay out cloth.

## Checks

- printday check: clean.
- keypages check: 0 lines.
- unitplan check: all PASS.
- gate --course social-studies-grade-3: 0 failing findings, no FAIL-NEW, exit 0. The 11 failures on d047 were already in the baseline.
