STATUS: PASS
Line: days english-language-arts-grade-3 30,32,47,54-56,60,69,70

## Read and checked

Read cold, without the earlier reports: BRIEF, DEFAULTS, section plans 1.7, 2.2, 2.5, 2.6 and 2.8, the nine day files whole, the pieces of those sections these days use, the matching rows in items, wrongs, handbacks, materials, days and skills-sequence, the matching rows of s01.md and s02.md (by search, not end to end), and the texts these days read. The day 71 item sheet was not read as a piece; its day is not in this line. Compared each day with its changes since 2026-12-15.

Checked: every quote and page number against the text on file; keys and wrongs; hand-backs; part minutes (90 on each day); exits against the goal; plan and day agreement; materials against what each part asks for. The outside source pages of the texts were not reopened.

## Verdict

The changes since the last read hold: harmless on day 30, the page 2 quote on day 32, error A alone on day 47, the covered pages on 54 and 55, the page 18 glossary on 56, one dictionary a pair on 60, no note card on 69 and 70.

All FIRM faults in the day files are fixed. The status stays FAIL for data only the lead can change: one wrong key (s01-A33) and three materials rows. The checker shows 0 failures inside the day files and pieces, and 5 materials.csv failures for these days. All 5 come from my materials fixes, which show day lists that were already short. Lead fixes 2 to 4 are meant to clear them; rerun the checker after.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| data/plans/english-language-arts-grade-3/items.csv:65 (s01-A33) | FIRM | The day 30 key says un- in untwist means not. Untwist means reverse the twist, as day 30 and s01.md say. | For the lead, 1 |
| u01-7/d030.md:72 | FIRM | On your own left out the strategy menu and the bus page hunt that the plan gives and s01-P30-6 needs. | Added both, in the plan's words |
| u02-2/d047.md:7, 8, 10 | FIRM | The feedback groups need Why the Poison Dart Frog Is So Colorful and the rereading needs the poem. Neither was in materials. | Added to materials, print (each tale) and leans_on |
| u02-5/d054.md:83 | FIRM | At home told the answer (the index) just before the exit asks it, s02-X54bv2. | Now asks what gills do, from the page the child reads |
| u02-5/d056.md:6, 7 | FIRM | The exit says to reveal today's card, but no card was in materials or print. | Added exit cards, days 54 to 56 |
| u02-5/d055.md:7 | SOFT | Print line left out the day 55 card. | Added |
| u02-6/d060.md:6, 7 | FIRM | One results card per group of three, but Before class and the card itself say one per child, kept private. | Per child in both lines |
| u02-8/d069.md:7 | FIRM | Five children record with the display, but no poem copies, displays or recording device were listed. | Added |
| u02-8/d070.md:7 | SOFT | The warm-up uses a paper keyboard that was not listed. | Added |
| materials.csv:77, 98, 101 | FIRM | Day lists miss days these parts are used. | For the lead, 2 to 4 |
| exit strips and s02-P69-4 | SOFT | British words in a US course: red torch, football boots, full stop. | None |
| u02-8/d070.md, student page | SOFT | Prints s02-X70b and X70c but not X70, and shows them before the card is revealed. Days 67 and 68 have the same pattern. | None |
| u02-5/d055.md, At home | SOFT | The child reads page 4 aloud, including the feeding lines the plan keeps out of read-aloud. | None |
| u02-5/d056.md, student page | SOFT | Item 1 sits above the sheet 56A heading. | None |
| u02-6/d060.md, student page | SOFT | Numbers run 1 to 10; the item sheet runs 1 to 11 because it includes s02-A40. | None |
| items.csv, s02-P55-4v2 | SOFT | The text note says read on day 54. Day 54 now covers that paragraph. | None |

RIPPLE: materials.csv rows in "For the lead". No other day file changes.

## For the lower layers

None.

## Fixed and re-checked

Re-read every changed line in the diff. Word counts stay under the caps and minutes are unchanged. Each fix agrees with its section plan; no plan text needed a change.

## For the lead

All in data/plans/english-language-arts-grade-3/.

1. FIRM. items.csv, row s01-A33, three replacements:
   - `Reads both words and explains not and full of.` to `Reads both words and explains undo (reverse the twist) and full of.`
   - `says un- means not` to `says un- in untwist means undo or reverse`
   - `Reads both and explains not and full of.` to `Reads both and explains undo and full of.`
2. FIRM. materials.csv, row "exit cards, days 54 to 56", used days: `54` to `54 55 56`.
3. FIRM. materials.csv, row frog poem copies, used days: `40 42 49 50 54 68 70` to `40 42 47 49 50 54 68 69 70` (rest unchanged).
4. FIRM. materials.csv, row recording list and device, used days: `49 50 68 70` to `49 50 68 69 70` (rest unchanged).
5. SOFT. materials.csv, row "printed results card, day 60", unit: `group` to `child`.
6. SOFT. materials.csv, row frog book copy, note: it gives pages 1 to 12 for days 53 to 59. Day 56 also needs the glossary, page 18.
7. Outside this line, quotes not in the book. Days 57 and 59 credit these to g3-u2-06, page 5, in d057.md:23, d059.md:23, skills-sequence.csv days 57 and 59, and items s02-P57-81 and s02-P59-81:
   - Day 57: "A frog begins as an egg. The egg does not look like a frog yet." Page 5 has "It begins as an egg." and no second sentence like it.
   - Day 59: "It happens in stages." Page 5 has "The change is gradual."
   Choose two sentences from the current page 5 and change the day, sequence, item and plan together.

## Lead note, 2026-12-22

The open FIRMs were the four data rows above (items.csv s01-A33 and three materials.csv rows). The lead applied the exact fixes given, plus SOFT 5; the materials check is clean. Days 57 and 59 are being repaired and read apart from this report.

<!-- read-hashes {"day:english-language-arts-grade-3:30": {"courses/english-language-arts-grade-3/u01-7/d030.md": "6abd8b86e8723bc5"}, "day:english-language-arts-grade-3:32": {"courses/english-language-arts-grade-3/u01-7/d032.md": "ec0af3a5c68c0d7f"}, "day:english-language-arts-grade-3:47": {"courses/english-language-arts-grade-3/u02-2/d047.md": "a41d5759496085fc"}, "day:english-language-arts-grade-3:54": {"courses/english-language-arts-grade-3/u02-5/d054.md": "f8c40286f78e7584"}, "day:english-language-arts-grade-3:55": {"courses/english-language-arts-grade-3/u02-5/d055.md": "27784517f7b86975"}, "day:english-language-arts-grade-3:56": {"courses/english-language-arts-grade-3/u02-5/d056.md": "25f689a927e949bb"}, "day:english-language-arts-grade-3:60": {"courses/english-language-arts-grade-3/u02-6/d060.md": "c8f2936548a3e681"}, "day:english-language-arts-grade-3:69": {"courses/english-language-arts-grade-3/u02-8/d069.md": "22e30e74509afd74"}, "day:english-language-arts-grade-3:70": {"courses/english-language-arts-grade-3/u02-8/d070.md": "e9db8eb2b3f45ab6"}} -->
