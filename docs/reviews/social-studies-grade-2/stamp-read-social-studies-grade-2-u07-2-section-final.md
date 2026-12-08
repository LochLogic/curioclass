STATUS: PASS
Line: section social-studies-grade-2 7.2 (trusted final read)

Read in full: the plan docs/courses/social-studies-grade-2/u07-2.md and its 8 pieces in courses/social-studies-grade-2/u07-2/ (blank-feedback-note, blank-note-page, blank-source-stickers, cards-exits-85-87, cards-oakfield-day-87, cards-reedmark-day-85, cards-repairs-86-88, opener). They were judged against s07.md, days.csv for days 85 to 87, the s07 rows of items.csv, and the 7.1 packets the days use. As found, the section failed on four FIRMs. The plan's copy of exit E87a gave away "some neighbors" and did not match its item row. The spoken ask E86b, heard before the exit, gave away E86a's resource. The day 87 repair card disagreed with s07-R87-1. There was no key page. All four are fixed. The minutes fit: each day is 35, and the read-aloud and hearing of six (12 to 15 minutes) fit inside the 16 to 19 minutes of supported work. The item rows for Reedmark, Oakfield and the day 86 repairs agree with their pieces.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-2.md:35 | FIRM | answer given away; copy differs from data | The plan's E87a stem reads "There, some neighbors ___; here, our class ___." That hands the child the "some" the key scores. s07-X87 and the exit card read "There, ___; here, our class ___." | Done: the plan stem is now the item's wording, word for word. |
| u07-2.md:29; cards-exits-85-87.md:10 | FIRM | answer given away | E86b ("Say what work the wood helps with") is heard from the six during supported work, before E86a ("Put a token on the resource": log or chair). It names the wood, which changes those six children's E86a scores. | Done: "Each of the six makes their own exit mark at the start of their turn, before the spoken ask, so the spoken ask never gives away the mark." This is in the plan and on the exit piece. |
| cards-repairs-86-88.md:20 | FIRM | contradicts layer above | The day 87 I repair card lists a pile of stone and a wall. s07-R87-1 (printed on its day) has a pile of sand and a glass jar. The stone and wall also repeat day 86's Tarn Row case. | Done: the card now matches R87-1: wheat, loaf, sheep, scarf, sand, jar. |
| (new) u07-2/key-exits-85-87.md | FIRM | no key page | No key page mapped s07-X85 to s07-X87b. | Done: the page was made, a key-pages.csv row was added, and keypages.py built it. |
| u07-2.md:46,78,86 | SOFT | self-inconsistent | Day 86's review uses Tarn Row (Pip says a wall is a resource). The error table's I row and the shared-shape note speak of reeds and baskets. | Change the shared-shape note to "The Tarn Row stone and wall review" and the I row to Pip's wall line. |
| u07-2.md:11,130 | SOFT | stale | The plan says there are no sources.csv rows for the course. sources.csv exists and the packets cite rows. | Drop "until their sources.csv rows exist (none yet for this course)". |
| u07-2.md:78 | SOFT | piece missing | Day 86 uses "the three Tarn Row pictures" (s07-K86-1, K86-2), but no piece carries them. | Add a cards-tarnrow-day-86.md piece, or name the item rows as the source of the cards. |

Counts: 4 FIRM, 3 SOFT.

Items whose printed task or key changed: none of the item rows. One piece was changed to match a row that was not changed: s07-R87-1.
For the layer above: s07.md's field 5 daily-evidence rows for 85, 86 and 87 differ from items s07-X85 (dashes for a river, a wavy line for a road, a triangle for a town; the unit plan has a wavy river and a mountain triangle), s07-X86 (wood and chairs; the unit plan has clay and pots, which unit 3 already used) and s07-X87 (finish the line; the unit plan has circle "some"). Copy the item cases into s07.md.
For the layers below: d086, and any day that hears a spoken six before the exit, should have each of the six mark their exit card first.

Checked:
- Plan fields 1 to 11 against s07.md and days.csv 85 to 87.
- Items s07-X85 to X87b, R85, K85, P85, R86, K86, P86, R87, K87, P87 and R88.
- Every piece, and the packet pages the days read: the land, work and people facts, and "some/many" wording.
- Exits: one ask, kind, key, and whether the answer is given away.
- Minutes, the read-aloud load, and that the local example is a school practice with no home disclosure.
- unitplan.py, plan.py and gate.py.

Not checked: day files.

The read found 4 FIRM. Fixed and re-checked:
1. u07-2.md:35: the E87a stem now matches s07-X87.
2. u07-2.md:29 and cards-exits-85-87.md:10: the six mark their exit card before the spoken ask.
3. cards-repairs-86-88.md:20: the card now matches R87-1.
4. The key page u07-2/key-exits-85-87.md is made and mapped.

Checks: unitplan.py PASS for u07-2. plan.py shows only the unit-wide notes, none new. keypages.py check: 0 lines. printday.py: no FAIL. gate.py: 0 new failing lines and no "changed upstream" line. The new key page is a non-blocking orphan. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:7.2": {"courses/social-studies-grade-2/u07-2/blank-feedback-note.md": "05be34407ae62ce5", "courses/social-studies-grade-2/u07-2/blank-note-page.md": "745c4b220d9bcd17", "courses/social-studies-grade-2/u07-2/blank-source-stickers.md": "7b080798869e02d9", "courses/social-studies-grade-2/u07-2/cards-exits-85-87.md": "1c4d30da16a8da6d", "courses/social-studies-grade-2/u07-2/cards-oakfield-day-87.md": "361dcf90b4b27ae3", "courses/social-studies-grade-2/u07-2/cards-reedmark-day-85.md": "382f4d30ddd99557", "courses/social-studies-grade-2/u07-2/cards-repairs-86-88.md": "159dd66fb7202ba7", "courses/social-studies-grade-2/u07-2/key-exits-85-87.md": "3f81f8f96ba5ca6a", "courses/social-studies-grade-2/u07-2/opener.md": "d4c68e5cb0874a7d", "docs/courses/social-studies-grade-2/u07-2.md": "a3491c3b0d58bc8d"}} -->
