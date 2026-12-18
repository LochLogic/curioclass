STATUS: PASS
Line: unit visual-arts-grades-3-to-5 02 (trusted final read)

Read cold: docs/courses/visual-arts-grades-3-to-5/s02.md in full and through plan_facts.py, against the frame (unit 2 row, Seams, Models carried, ELA lean, mid-year and year-end checks, sensitivity), the scope and sequence (unit 2 section), days.csv days 19 to 36 every column, the progression rows va-g3-ideas and va-g3-revise with their assumes and hands_on, and the arts context files. Days, kinds, ids and parts per day, the retrievals on days 20 and 21, the check on day 33 (no written sitting, 37 minutes), the class showing on day 32 and the carried models all match. As found it failed on one hard fault: Shaun Tan's line named two books, and one of them, *The Arrival* (2006), shows an old soldier's memory of a battlefield of dead bodies, with "no content note is needed" in the family note. A smaller fault: the Hamzanama folio's rights line pointed at a search page, not the item. Both fixed in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s02.md:19, 110, 112 | FIRM | sensitive ground / one work | Tan's work is "*The Lost Thing* (2000) and *The Arrival* (2006)": two works for one slot, and *The Arrival* includes a war story ending among corpses, with no content note | One work: *The Lost Thing* (2000), a picture book about a boy who finds a home for a strange creature; family note in both languages names it |
| s02.md:18, 116 | FIRM | rights / claim unsupported | Hamzanama rights line "checked" on `metmuseum.org/art/collection/search`, while field 10 said the item URL was not seen | Item page named: search/825583 (Met 2022.170, ca. 1570, public domain on the record) |
| s02.md:18 | SOFT | work line | Purpose missing on the folio line (the frame's "painted in the emperor's workshop for a long adventure story") | Added: painted for the emperor Akbar's illustrated Hamza adventure story (one-line edit already being made) |
| s02.md:117 | SOFT | wording | Sensitivity line called the folio a "garden scene"; it is an archery contest at a tower | Now "archery contest, no battle" |
| s02.md:17 | SOFT | work line | Rousseau's purpose (painted for exhibition in Paris, 1907) not on the work line; only the hook carries the setting | Add "shown at the Paris autumn exhibition, 1907" after a check |
| s02.md:56 | SOFT | key | Cr1.1.3a look-for asks two added layers "of detail or depth", but the wrong answer "skips texture or pattern details (B)" reads as a fail on its own | Key B only when fewer than two layers are added |
| s02.md:110, 112 | SOFT | family note | "students 18 or older decide themselves" in a grade 3 note | Drop the clause |

Counts: 2 FIRM, 5 SOFT.

For the layer above: frame unit 2 row, Works cell: change "the invented worlds of Shaun Tan (Australia, born 1974 ...)" to "Shaun Tan, *The Lost Thing* (Australia, 2000), described and linked to the artist's own page", and add to the row's sensitive-topics cell "not *The Arrival* (2006), whose war story shows the dead". The row as written invites a body of work.
For the layers below: day 25's work card and setting card show *The Lost Thing* only. Proposed section breaks (2.1 days 19 to 27, 2.2 days 28 to 34) follow days.csv; the lead decides.
For the brief: "an artist's invented worlds" is not a work: name one book or piece, and read a graphic novel or picture book to its end for war, killing or violence before writing "no content note".

Checked:
- Met open collection data, object 438822: The Repast of the Lion, ca. 1907, oil on canvas, 51.112.5, public domain.
- Met object 825583: "Mihrdukht Aims her Arrow at the Ring," Folio from the Hamzanama, ca. 1570, opaque color and gold on cotton cloth, 2022.170, public domain; the scene is a suitors' archery contest (Met text via search).
- Shaun Tan living and working as of December 2026: his own site lists a May 2026 Melbourne exhibition of his paintings (The Red Tree, 25 years); a new book, Hometown, 2026.
- The Arrival's content: reviews describe the old man's story as the sole survivor of his platoon amid a wasteland of corpses, and other war and flight stories.
- Day list matches days.csv; ids per day, kinds, day 20 and 21 retrievals, day 33 minutes (3 + 10 + 20 + 4) and day 32 minutes (3 + 25 + 8 + 4) match; carried models match the frame; ELA SL.3.1 lean matches the frame and scope.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Line 19 and family note lines 110 and 112: one Tan work, *The Lost Thing* (2000), with its as-of line.
2. Lines 18 and 116: the folio's item page named, with its purpose; line 118 says the Met pages refused automated reads and need a browser check.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

Filed by the lead as the fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader; an independent cold final re-check follows.

<!-- read-hashes {"unit:visual-arts-grades-3-to-5:2": {"docs/courses/visual-arts-grades-3-to-5/s02.md": "c69396c08f91a43d"}} -->
