# Key read: social-studies-grade-4, unit 5 (Claude, 2026-12-08)

Cold key read, full unit (`ids = all`, no directions file, no open points given). Reader: Claude, cloud session. I did not
write, read, review or fix any part of this unit before this read.

- Run: social-studies-grade-4-u05-20261208-1
- Items: 65
- Solved cold: 49
- Left unsolved: 16 (X97-1, X97-2, E3-1, E3-2, E3-3, E4-1, E4-2, E5-1, E5-2, E7-2, E8-1, E8-2, E9-1, E9-2, E9-3, E9-4)
- Exposed: none
- Items with a blocking fault: E2-4, E6-3, X87-2

## Exposure

None. I saw no key, sample or scoring note before reveal.

Project files I opened before reveal:

- The job file and brief (/tmp/ss-sec/g4-key-u5.md), packet.md and answers.csv of the run.
- Pictures named by the packet or by `view`: the run's pictures for exit98-record.svg, exit82-line.svg, exit83-route.svg,
  exit84-rail.svg, exit94-admission.svg, exit99-bridge.svg, exit100-canal.svg and assessment-border.svg; and, by path,
  courses/social-studies-grade-4/u05-1/exit81-northeast.png, u05-1/exit81-louisiana.png, u05-3/exit87-overlay.png,
  u05-6/assessment-main.png, assessment-alaska.png, assessment-puerto-rico.png and assessment-mexico.png.
- Through `keyread.py view`: exit-081, 082, 083, 084, 087, 090, 094, 096, 099 and 100 stimulus cards; assessment-b.md,
  assessment-maps.md, assessment-grid.md, assessment-a-river.md (printed nothing, see below), checklist.md,
  group-records.md, sources-104.md, sources-105.md, d101.md, d102.md (student page), d103.md, living-peoples.md,
  growth-map.md and cards-101.md; exit-089.md re-viewed to link it to P89-5. `view` refused exit-097-stimulus.md
  ("not shown until reveal").
- cards-101.md and the d101 student page print the Texas dates (1836, 1845) and the 1846 to 1848 war as a day 101
  recall set. Children hold these before day 102, so this is not exposure, but it is where my E6-2 dates came from.

## Why 16 items are unsolved

- **E3, E4, E5, E7-2, E8 and E9 (14 items).** Sources C, D's two accounts, E, F and G, and Source A's dated labels and
  Q8 context, are read aloud by the teacher from assessment-context.md (teacher only). That file was not in the packet
  or the list of pages `view` offers, and the job had no directions file, so I had no way to see what a child hears.
  assessment-a-river.md, the river inset shown to children at Q8, printed nothing through `view` (exit 0, empty
  output), though after reveal the file has a heading, a route line and a claim-limit line. That looks like a
  `keyread.py view` fault with `piece: blank` files and could hide other student pages from readers. For a re-read of
  these 14 items, the lead should write a directions file that copies the teacher read-aloud text for each question
  (it holds the source content, not a key) and check why `view` prints the river inset as empty.
- **X97-1, X97-2.** The day 97 source card was held back before reveal because it prints the answer. After reveal: it
  is the child's own source card ("Use the separate source card"), and X97-2 is meant to be read off it, so the hold
  is right and it is not a fault. Both keys match the card.

After reveal I checked each of these 16 keys against assessment-context.md, assessment-a-river.md and the day 97 card.
Every one is supported by what the child hears or holds. I did not solve them cold, so they stay in `--unsolved`.

## Item comparison

Matches (my answer agrees with the key, and the key, samples and wrong answers score fairly): X80-1, X81-1, X81-2,
X82-1, X82-2, X83-1, X83-2, X84-1, X85-1, X85-2, X86-1, X87-1, X88-1, X89-1, X89-2, X90-1, X91-1, X92-1, X93-1,
X94-1, X94-2, X95-1, X95-2, X96-1, X98-1, X99-1, X99-2, X100-1, X101-1, E1-1, E1-2, E1-3, E2-1, E2-2, E2-3,
E2-5, E6-1, E6-2, E7-1, P103-access, P103-sources, P103-residence, P103-continuity, P103-force, P103-division, P89-5.

Mismatches or partial matches: E2-4, E6-3, X87-2 (below).

## Faults

### Blocking

1. **s05-E2-4 (Puerto Rico row).** The key's answer and steps list three components to record separately: "Caribbean
   inset; 1898 war with Spain ended in treaty cession; territory, not state." The row asks only place, year and
   method/country, and Source A's method card ("war with Spain ended by the Treaty of Paris") never says "territory,
   not state". A child who fills the row fully and correctly can be recorded short on a component nobody asked for.
   Change: drop "territory, not state" from the answer and steps, so the key reads "Caribbean inset; 1898; war with
   Spain ended in treaty cession." Stage: data (key row).
2. **s05-E6-3 (war transfer and southern strip dates).** The key requires "Gadsden signed 1853, finalized 1854". The
   stem asks for "their dates" (one for each event). A child who writes 1853 (or 1854) for the later strip gives a true
   date, as I did, but the key as written can record the strip's date as incomplete. Change the answer to "War 1846 to
   1848; 1848 treaty transferred much of Arizona/New Mexico; later strip 1853 or 1854 (signed 1853, finalized 1854);
   either date earns credit." My answer differs from the key only here; I count it as a key fault, not my error.
   Stage: data (key row).
3. **s05-X87-2 (why whole-state Mexican coloring misleads).** The steps say "Look for: partial Colorado and a dated
   national division crossing a modern outline." The day 87 overlay card prints no dates and the exit is read
   neutrally, so "dated" can be read as requiring a year the card does not give, which would mark a full right answer
   ("only part of Colorado was Mexican; old claim lines cross the modern outlines") as short. I am not sure how a
   teacher will read "dated", so I count it as blocking. Change "a dated national division" to "an older national
   boundary" in the steps, and keep the later-strip date as an optional extra. My own answer had the partial-Colorado
   and crossing-lines points, so it matches the key in substance. Stage: data (key row).

### Small

4. **s05-X100-1.** The key's third component, "independent route record and farm letter support different effects",
   is not asked by the stem ("using a detail from each record"). A child who follows the stem shows it by using one
   detail from each record, so the score should not change, but the wording invites a teacher to look for the word
   "independent". Change the component to "uses a detail from each record". Stage: data.
5. **s05-X98-1.** The blank reads "in the ____ Sea or Ocean". The Virgin Islands border both the Caribbean Sea and the
   Atlantic Ocean, so "Atlantic Ocean" is a defensible answer, but the key accepts only the Caribbean Sea. The stem
   says "using the supplied source" and the map labels only the Caribbean Sea, so a child following the task is scored
   fairly. Change: either accept "Atlantic Ocean" as a second answer, or change the blank to "in the ____ Sea".
   Stage: page or data.
6. **s05-X83-1 picture (exit83-route.svg).** The wagon road's vertical line runs through the "n" of "Oneida homelands",
   and the label sits between the canal line and the road, so it could be read as belonging to the road. The stem
   names only one homeland, so a child can still answer. Change: move the label up, just under the canal segment, and
   clear of the road line. Stage: page (picture).
7. **s05-X99 picture (exit99-bridge.svg).** The river line runs through the word "Bridge". Change: move the label off
   the river. Stage: page (picture).
8. **s05-E2-1 to E2-4, year column.** The teacher reads Source A's "dated place labels" (Louisiana 1803, Oregon 1846,
   Alaska 1867, Puerto Rico 1898), so the year column tests copying from the source, not recall. That is open-book by
   design, so it is not an answer given away, but the day goal's "date four gains" is met only by transcription.
   Note for the unit plan. Stage: unit plan.
9. **s05-E2-4 location.** assessment-puerto-rico.png is a very small crop (about 150 pixels wide). Marking Puerto Rico
   on it may be hard once printed. Print check: confirm the inset prints large enough to mark. Stage: page.
10. **s05-P89-5.** The day 89 student page's "Regional voices" section names Tejanos, Californios and the tribal
    history on the same side as the exit box. That helps a child name a missing voice, but the item still asks them
    to judge that the two ticket accounts lack those voices, so it does not give the answer away. Note only.
11. **E9-2 and E9-4 overlap.** Evidence (relevant details from named records) and multiple-source support (two
    independent records explained) both reward naming two records with details. This is overlap between related
    steps, a small fault under the owner's rule. Note only.

## Unit checks (step 6)

- **Rule 4, reuse.** Ledger searches (`ledger.py show social-studies --before social-studies-grade-4`) for harbor,
  pottery, bridge, orchard, Whitman and Equiano. Harbor Town (E80) is a new invented case and distinct from grade 1's
  Harbor Map and the other grade 2 to 4 harbors. The day 103 pottery footpath is new; grade 4 u02-5 day 34 used a
  different pottery case (clay delivery map and sales record). This is a reused object (pottery being moved), not a
  reused case. The E99 River Crossing bridge (1820) is a reserved exit; u05-1 day 83 has a made-up "bridge opening"
  teaching case. The objects match but the story and numbers do not. Worth a glance, not a fault. Whitman/Haun and
  Equiano appear only in their reserved checks. I did not find any number-only reuse.
- **Sources.** I opened no source page or source row. The facts the items rest on are Vermont 1791, Louisiana 1803,
  Oregon 1846, Alaska 1867, Puerto Rico 1898, the Virgin Islands from Denmark 1917, Texas 1836 and 1845, the war 1846
  to 1848, Gadsden 1853 and 1854, the Hawaiian republic 1894, the 1820 law and Kansas-Nebraska 1854, the Civil War 1861
  to 1865, the Sloat order, and the Whitman, Haun, Irish, German and Chinese details. I judged all of them correct from
  knowledge. I did not check them against source rows. The source links are listed in assessment-context.md and the
  cards.
- **Held material before its check.** I checked d089, d101, d102 and d103 student pages, cards-087 and d087: none
  prints a held exit or assessment source before its check. Day 87 and day 101 print dates that day 102 then asks for
  (Gadsden, Texas), which is intended teaching and review. I did not read every other day page (d080 to d086, d088,
  d090 to d100) for held content.
- **Observation, not checked.** sources-104.md and sources-105.md in u05-6 hold Page-Ladson, Columbus and Cabot
  sources, which do not fit this unit's topic. d104 to d106 may belong to another unit. Worth a lead check.

## My own errors and rule notes

- My first Edit to answers.csv dropped rows X97-1 to X101-1. I noticed before reveal and restored them in the next
  Edit. The saved file had all 65 rows before `reveal`.
- E6-3: I gave only 1853 for the later strip. See blocking fault 2.
- X87-2: my answer said Texas "became a republic and then was annexed" and did not say outright that Texas itself
  was once Mexican. The key does not score that, and my partial-Colorado point matches.
- I filled answers.csv with the Edit tool, as the job file says. The brief says to use Python's csv module, and the job
  file replaces that. I used commas only inside quoted fields.
- Not checked: printed layout and print sizes, every day page for held content, source rows and source pages, and the
  14 read-aloud items cold.
