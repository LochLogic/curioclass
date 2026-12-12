STATUS: FAIL
Line: unit dance-grades-k-to-2 05 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/dance-grades-k-to-2/stamp-read-dance-grades-k-to-2-s05-unit.md) found 7 FIRM. The fixes were made in the unit plan in the same change and are re-checked in dance-grades-k-to-2-s05-unit-final-recheck.md. The full read follows.


Read docs/courses/dance-grades-k-to-2/s05.md in full (and through plan_facts.py) against the frame's unit 5 row, Seams (body and safe space, dance elements), Models carried, Cross-subject (physical education), Scored evidence, safety and sensitivity lines, the scope and sequence's unit 5 section and the year 1 checks naming it, days.csv days 65 to 82 (and 85, 97, 113, 130 for "Comes back"), the da-g1-technique and da-g1-elements rows one hop back to da-k-technique and da-k-elements, and the six ids' words lines. Day span, kinds, codes, retrieval day 66, baseline day 69, critique day 77, revision day 78, checks 80 and 81, respond day 82 and the Day list agree with the layers above, and the items fit the 4 minutes a group. As found the plan failed on seven FIRMs: the folklórico work was a title ("La Entrada / Jalisco suite") that no checked page shows, with "browser check" for its pages; Carmencita's rights line named only loc.gov; the safe-use lines paraphrased the frame and dropped "partner contact only by agreement and never required" entirely; error H held two misconceptions; "Builds on" listed physical education as a contact, against the frame's "assumes no physical education cue"; the day 79 partner-class showing gave no minutes; and the movement version's look-fors were not named. All seven are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s05.md:15, 114, 116, 120, 122 | FIRM | fact, rights (settled list) | "La Entrada / Jalisco suite": no checked page shows that title (the company's program shows "Fiesta en Jalisco" and no "La Entrada"); no item page, "Mexican cultural body URL needs browser check"; no piece date; the "As of" line did not say what was found where | Named *Fiesta en Jalisco* from the company's Festival Internacional Cervantino program (festivalcervantino.gob.mx PDF, checked); first date "to be named" (the program prints none); formations confirmed from a viewing before day 67; the program's sacred deer dance and the duel piece excluded; "As of" line names the festival's 2026 activity page; family notes updated |
| s05.md:14, 120 | FIRM | rights (settled list) | Carmencita's rights line was "checked Library of Congress, loc.gov" with the item URL left to a browser check | Named the item page https://www.loc.gov/item/00694116/ (the Library's own index, title "Carmencita"; it refused an automated read) and the rights basis: a United States film of 1894, before 1931 |
| s05.md:110 | FIRM | safety (settled list) | Paraphrase of the frame's rules; "partner contact only by agreement and never required", the inverted-move details, the props rule and the floor rule's wooden-finish line missing | Frame rules copied word for word for every day 65 to 82; the unit's line-travel rule kept |
| s05.md:55, 98-99, 104 | FIRM | error filing (settled list) | H held two errors (a mismatched quality word; a speed word for a quality) | Split into H and new I; item and field 7 groups updated |
| s05.md:24 | FIRM | builds on (settled list) | "Builds on" named physical education unit 8 as a "weak contact"; Builds on comes only from `assumes` and Seams, and the frame says the unit assumes no physical education cue | Recast as "Cross-subject, not a handoff (the unit assumes no physical education cue)" with the frame's days 66 and 70 |
| s05.md:16 | FIRM | time (settled list) | Day 79's partner-class showing gave no minutes | Added 3 + 5 + 18 (six groups of 3) + 5 + 4 + 5 = 40 |
| s05.md:65 | FIRM | frame requirement | The frame asks each unit plan to name the movement version and which look-fors it shows; not done | Added the seated or one-limb version (shows look-fors 2 and 4, and the shape, level and facing parts of 1 and 3; travel seen at the teacher's spot with supports recorded) |
| s05.md:5 | SOFT | header | Generated header says school days 2 to 44; days.csv gives 162 to 204 (it reads calendar.csv per grade) | Lead regenerates (see layer above) |
| s05.md:20 | SOFT | carried | Names dance-warm-up and dance-elements but not the frame row's content for unit 5 (formations and changes on a call; paths, facing, steady beat, quality words) | Copy the frame's unit 5 cells |
| s05.md:53, 97 | SOFT | error letter | B joins two errors by "or" (crowding in a line, collapsing the circle) under one shown idea | Split if the section uses them apart |
| s05.md:54 | SOFT | weak exit | "Which version took longer" has one answer (slow) every time, so it can be passed by habit | Vary the move or ask why |
| s05.md:17 | SOFT | words | Frame lists six words; "curved" is dropped (five is within three to five) | None needed |
| s05.md:various | SOFT | style | Slash chains (slow/fast, teacher/partner, F/G/H) and PE, NDEO, OTL abbreviations | Write out |
| removed | SOFT | pipeline note | "Proposed section breaks (for the lead...)" sat in the plan; the breaks (65 to 71, 72 to 82) follow days.csv | Removed from the plan (also for the word cap); listed below |

Counts: 7 FIRM, 7 SOFT.

For the layer above: the unit skeleton's generated header for year 1 and year 2 units reads school days from the per-grade calendar (s05 "2 to 44"; s09 the same), while days.csv's band-wide `school_day` gives 162 to 204: regenerate calendar.csv or have unit_skeleton.py read days.csv's `school_day` (scope "Meeting days" says the lead regenerates calendar.csv at commit).
For the layers below: section 5.1 is 18 days; the writer proposed breaks at 65 to 71 and 72 to 82, which follow days.csv. Section plans use error letters A to I (I is new), *Fiesta en Jalisco* in place of "La Entrada", and the day 79 minutes.
For the brief: a folklórico or other company "suite" title must appear on a page the writer opened; company programs often hold sacred or violent pieces beside the one used, so name the one piece and exclude the rest.

Checked:
- Header kinds, Day list, codes and retrieval against days.csv 65 to 82; days 85, 97, 113 and 130 as named in "Comes back".
- Parts against the words lines of DA:Pr5.1.1a, 1b, 1c and DA:Pr4.1.1a, 1b, 1c; every part has an end-of-unit item; scored work is the dance made 76, critiqued 77, revised 78.
- Day 80 and 81 timings: 1.5 + 1 + 1.5 and 1.5 + 1.5 + 1 = 4 minutes a group, 6 x 4 = 24 in 40.
- Family note English and Spanish, asks the yes for the partner-class showing and recordings.
- Web: the Library of Congress index lists "Carmencita" at item 00694116 (the page refused an automated read); the company's Festival Internacional Cervantino program (pieces, including Fiesta en Jalisco, Danza del venado, Boda en la Huasteca); the festival's 2026 activity page 1267 (its text showed only the festival as a whole). Hernández's death in 2000 is from memory.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:
1. Folklórico work renamed to *Fiesta en Jalisco* with its checked program page, date to be named, other pieces excluded, "As of" line (15, 114, 116, 120, 122).
2. Carmencita item page and rights basis (14, 120).
3. Safe use copied from the frame (110).
4. Error H split into H and I (55, 98-99, 104).
5. Builds on: physical education moved to a cross-subject note (24).
6. Day 79 showing minutes (16).
7. Movement version and its look-fors (65).
To stay under the 1,600-word cap the supporting questions, closing claim, teaching moves, section-break note, "Range" sentence and 18-or-older clause were removed and the technique line shortened.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.
<!-- read-hashes {"unit:dance-grades-k-to-2:5": {"docs/courses/dance-grades-k-to-2/s05.md": "069948df8dd5b746"}} -->
