STATUS: PASS
Line: section social-studies-kindergarten 5.2 (trusted final read)

Read the section plan docs/courses/social-studies-kindergarten/u05-2.md in full and its five pieces: the opener, Symbols We Ask About (teaching pages), sheet-sort-bins, exit cards 45 to 47 with their key, and the assessment pages. I checked them against s05.md, the days.csv rows for days 45 to 47, items.csv and wrongs.csv rows s05-X45a to s05-X47b and s05-E3 to s05-E10, DEFAULTS.md and UNIT-PLAN.md.

The content is accurate. The 1777 resolution and the 1818 act are stated correctly. Thomson's color meanings are kept apart from the flag law. The bald eagle is picked for the seal in 1782 and lives only in North America. Key wrote in 1814 at Fort McHenry and the 1931 law made the song the anthem. Barnette (1943) is cited and the current Pledge text is read. The care rules hold: no one recites, sings or stands on demand, and a puppet carries every error.

As found, the section failed on one FIRM. The plan and the assessment pages limited the fresh hearings to days 48 to 50, while the unit plan hears twelve children on day 51. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u05-2.md:8,24; courses/social-studies-kindergarten/u05-2/pages-assessment-symbols.md:8,10 | FIRM | contradicts layer above | The plan and the assessment pages put item 2 and the fresh symbol hearing on "days 48 to 50". The unit plan field 5 hears items 2 and 3 on day 50 or 51, with twelve children on day 51. A teacher following the plan would leave those twelve unheard. | Plan: "Item 2 is heard on a fresh page in the child's turn on day 50 or 51" and "the fresh try on day 50 or 51". Assessment pages: "days 48 to 51", naming the day 51 twelve. |
| docs/courses/social-studies-kindergarten/u05-2.md:33 | SOFT | self-contradiction | E46 is described as "a pretend museum's paper with a seal", but the card and s05-X46a show a brass plate on a door. | Say "a pretend museum's brass plate with the seal". |
| cards-exit-45-47.md:22; items.csv s05-X47b | SOFT | goal coverage | The day 47 spoken exit asks only how the anthem got its words. The 1931 law (error K) is not needed for credit, but the unit plan's exit 47 asks "Does liking a song make it the anthem?" E9 checks the law later. | Listed for the layer above. |
| readaloud-symbols-we-ask-about.md:14,34 | SOFT | sourcing | The book cites "a reference article" (as the 1777 quote's source and for the anthem). The facts are right. | Name the Postal Museum resolution page and the National Park Service page, which the unit plan names. |
| readaloud-symbols-we-ask-about.md:16 | SOFT | piece | Only red's meaning is taught, but E8 asks "What do the colors stand for?" The key credits one example, so the item is fair. | None needed; a note to the teacher could say one example meets. |

Counts: 1 FIRM, 4 SOFT.

Items whose printed task or key changed: none.
For the layer above: items.csv s05-X47b differs from s05.md field 5's exit 47, which asks "Does liking a song make it the anthem?" (error K). Either make the law part required in s05-X47b, or change the unit plan's exit 47 row to the printed case. s05-X46a (a brass plate) also differs from the unit plan's "eagle on a document". Change the unit plan's row 46 to match, or leave it as is.
For the layers below: day files for 45 to 47 were not opened. If d045 to d047 name the assessment pages, they should say "days 48 to 51".

Checked:
- Days, kinds, goals and codes against days.csv.
- Exits against items.csv and wrongs.csv.
- Owned items 2 to 6 against the unit plan.
- Minutes: each day is 25, and the rotating six at 60 seconds each is 6 minutes of the 10 supported minutes.
- Flag, seal, anthem and Pledge facts.
- Rule 4: teaching pictures are separate from exit and assessment pictures.
- Pledge choice language.
- Shape notes were added to days 45 to 47.

Not checked: day files.

The read found 1 FIRM. Fixed and re-checked: (1) u05-2.md lines 8 and 24, and pages-assessment-symbols.md heading and line 10, now cover day 51. I also added a "Shared shape (note, not timed)" line to days 45 to 47, which clears plan.py's shape-note lines.

Checks: unitplan.py PASS for u05-2.md. plan.py reports no lines naming u05-2.md. gate.py reports 0 failing findings against the baseline and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:5.2": {"courses/social-studies-kindergarten/u05-2/cards-exit-45-47.md": "e5df9016dc11d3fb", "courses/social-studies-kindergarten/u05-2/opener.md": "94680989c5a91d35", "courses/social-studies-kindergarten/u05-2/pages-assessment-symbols.md": "4237a140fe40522f", "courses/social-studies-kindergarten/u05-2/readaloud-symbols-we-ask-about.md": "f235bb80ec153437", "courses/social-studies-kindergarten/u05-2/sheet-sort-bins.md": "d25a508d7e900470", "docs/courses/social-studies-kindergarten/u05-2.md": "4f909f688a6d9328"}} -->
