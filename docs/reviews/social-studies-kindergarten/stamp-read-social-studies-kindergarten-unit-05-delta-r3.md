STATUS: PASS
RIPPLE: yes (section 5.2: u05-2.md:33, the E46 mark picture)

Delta read of unit 5 (own diff: s05.md lines 16 and 42, items 1 and 2, and exit rows 42 to 49; the parent diff is empty). The one hard fault from the last delta read is fixed. Row 44 (s05.md:68) now ends "Independence Day and Juneteenth have no exit", which agrees with item 1 (s05.md:50), now the Presidents' Day scene only, and with items.csv s05-E1/E2. The other changes still hold against the data the plans copy and against each other:
- Item 2's "Point to the part that answers it" matches s05-E4 and pages-assessment-symbols.md:17.
- Rows 42 to 49 match s05-X42a to X49c.
- Row 46's note on the remaining Pledge phrases fits item 6 (s05.md:55).
- Line 16's held Winslow and Peters comparison fits u05-1.md:13 and :76.
- Line 42's "people singing at Hanukkah" matches u05-3.md:77.

Sections 5.1 (E42 to E44) and 5.3 (E48, E49) carry the new rows. Section 5.2 has one gap. Its E47 and its cards follow row 46, but its E46 line still describes the old picture.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-kindergarten/u05-2.md:33 | For the lower layers (FIRM for the 5.2 read) | E46's mark is still "a pretend museum's paper with a seal". Row 46 (s05.md:70), items.csv s05-X46a and the section's own cards-exit-45-47.md:18 all give a pretend museum's old brass plate on a door, with the Great Seal (bird, shield, banner). The section contradicts its own card and the unit. | Change E46's mark to the brass plate on a door with the Great Seal, as on the card. |
| data/plans/social-studies-kindergarten/ledger.csv:322 | SOFT | Carried over: the planned row still reads "two voices (Winslow and Peters)" for u05-1. | Align it with line 16 when the ledger is next touched. |
| data/plans/social-studies-kindergarten/ledger.csv:350 | SOFT | Carried over: the planned row still reads "a song circle from the Jewish customs account", which line 42 replaced. The written row 597 already cuts it. | Change it to "people singing at Hanukkah". |
<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-kindergarten:5": {"docs/courses/social-studies-kindergarten/s05.md": "fbc30fad9dba028e"}} -->
