# Key fixes: Computer Science grade 1, 2026-12-22

Fixer: cs-fix. This is not a read. Every id under "Ids to read" still needs a blind reader. Changed timings are untested.

## Fixed

### Unit 2

**s02-E3a, s02-E3b (blocking).** The two part names were read aloud with the packet, and no page said when. The item text is unchanged.

- `u02-1/d013.md`, set-up. Old: “Fold your choice under before opening Two rows.” Mime sticking cards across. New: the 3a prompt, then “Fold your choice under. Leave the sealed packet closed until I say.” Mime sticking blank cards across blank rows.
- Same page, 18-minute block. Old: six minutes for shelf and packet, two minutes extra. New: shelf two, reading the packet one, ordering three. After the second table everyone pauses for one minute. The teacher checks that every shelf answer is folded under, then reads the headings, cards and the 3b prompt. One minute extra remains. The block still totals 18.
- Same page, At home. Old: "Open Two rows only after folding the first choice away." New: "Fold the shelf choice away. Only then open Two rows and read its words and direction."
- `u02-1/packet.md` teacher note: added when to read the headings and cards.
- `u02-1/key-midyear.md`, 25-minute class. Old: four tables, three minutes each, in twelve minutes. New: four tables, 2¾ minutes each, plus one minute for the packet.
- `u02-1.md` assessment boundaries. Old: "except the protected 9b prompt." New: "except the protected 3b and 9b prompts," with the order stated. `s02.md` Day 13 minutes and the 25-minute line now match.

**s02-X14a6 (found while writing directions).** An unsound ribbon reason had error G on both X14a6 and X14, so one mistake could count twice. Added to the X14a6 key: "Mark only the places here. Count an unsound ribbon reason once, in the spoken ribbon reason." Copied to `key-folds.md`. Version 2 to 3. The wrongs.csv row is unchanged.

### Unit 3

**s03-E4b (blocking).** Version blank to 2.

- Old ask: "Circle the word for something that can change." New: "Look in your can change pocket. Circle one word there for something that can change."
- Old key: "Any one correctly placed temperature, score, height or time label. If none was placed correctly, recheck label access separately without a second sort penalty."
- New key: "Any temperature, score, height or time word circled in the can change pocket. The sort is already scored. If the circled word is on a misplaced card, or no changing card is in that pocket, take no credit off here for the sort. Recheck this part alone with the six cards correctly sorted and score that."
- Copies: `u03-1.md` item 4. `s03.md` day 21 row has the single-count rule added, and keeps its own ask.

**s03-X22a5 (blocking).** Version blank to 2.

- Old ask: "Circle one label for something that can change." New: "Look at the rows you marked change. Circle one label there for something that can change."
- Old key: "Any correctly marked stack height, loose counter count or age label. If none qualifies, recheck separately without repeating a sort penalty."
- New key: "Any stack height, loose counter count or age label circled in a row marked change. The row marks are already scored. If the circled label is in a wrongly marked row, or no changing row is marked change, take no credit off here for the marks. Recheck this part alone on a correctly marked copy and score that."
- Copy: `u03-1.md` R4. `d022.md` and R4 now say a child retrying only the word marks the rows first, and only the word is scored.

**s03-X22a4 (blocking).** The birthday repair used the rows scored later. The item text is unchanged.

- `d022.md` print line. Old: "Give the last two Game rows for birth date repairs." New: "Use the birthday pictures from Two moments for the birth date repair. Keep all of Game covered until the fresh tries. Give its last two rows only to children retrying birth date."
- `d022.md` group line. Old: "Change age only." New: "Compare the two birthday pictures from Two moments." and "Keep Game covered."
- `game.md` teacher note. Old: "Use the last two rows for the birthday contrast." New: "Keep the whole page covered until the fresh tries. Give the last two rows only to a child retrying birth date."

### Unit 4

**s04-E1 (blocking).** Version blank to 2. The key was not loosened.

- Old ask: "Show one comparison using both tower records." New: "Use your counts and descriptions. Show how the towers match. Show how they are different."
- Copies: `s04.md`, `u04-1.md`, `read-check.md`. `key-tower.md` adds: "The comparison must use both kinds of data, a count and a description."

**s04-X28a1 (same fault, found while writing directions).** Version blank to 2.

- Old ask: "Show how the two flag strings compare." New: "Use your counts and descriptions. Show how the two flag strings match. Show how they are different."
- Copy: `read-retry.md`.

## Already fixed

- Unit 4, small fault about skill labels: s04-E2a to s04-E2d, s04-X25 and s04-X25b already show g1-data-questions.

## Left, and why

- Unit 1: no blocking fault found while writing the directions. Nothing was edited.
- s01-X4 and s01-E4d ask openly how to handle a request, and the key wants two moves. Day 4 teaches both as separate cues, so this was left. The blind reader should judge it.
- `d013.md` student page still says "Fold the shelf page before opening the packet." It is true, so it was left.

## For the lead

No text change is needed. No plan goal was changed.

## Ids to read

- Unit 1: s01-X1, s01-X2, s01-X3, s01-X4, s01-E1a1, s01-E1a2, s01-E1b1, s01-E1b2, s01-E2a, s01-E2b, s01-E3, s01-E4a, s01-E4b, s01-E4c, s01-E4d, s01-P3
- Unit 2: s02-E3a, s02-E3b, s02-E5, s02-E6, s02-E7, s02-E8b, s02-X14, s02-X14a1, s02-X14a2, s02-X14a3, s02-X14a4, s02-X14a5, s02-X14a6, s02-X14a7, s02-X14a8, s02-X14a9, s02-X14a10. s02-E6 is already read. It is listed because s02-E7 uses its placement.
- Unit 3: s03-E4a, s03-E4b, s03-X22a4, s03-X22a5. s03-E4a is already read. It is listed because s03-E4b uses its sort.
- Unit 4: s04-E1, s04-E2a, s04-E2b, s04-E2c, s04-E2d, s04-E4, s04-E5a, s04-E5b, s04-E6, s04-X28, s04-X28a1, s04-X28a2, s04-X28a3, s04-X28a4, s04-X28a5, s04-X28a6, s04-X28a7, s04-X28a8, s04-X28a9

## Checks

rows.py check: 0 problems. keyprep.py check, plan.py check and lint.py --changed show nothing new. Three plan.py word-count notes rose by 8 to 35 words. The gate was not run. This course has no key-pages.csv, so keypages.py was not needed.
