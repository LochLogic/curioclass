STATUS: PASS
Line: unit dance-grades-3-to-5 03 (trusted final read)

Read cold: docs/courses/dance-grades-3-to-5/s03.md in full through plan_facts.py, against the frame (unit 3 row, Seams, Models carried, course-level checks, leave-out and sensitivity bullets), the scope and sequence (unit 3 section, readiness table, once-a-week path), days.csv days 35 to 50 (every column), progression rows da-g3-form and da-g3-respond, APPROACH, the arts lens, plan-arts.md and the six ids' words lines. Days, items, timing and the critique-then-check order agree with the layers above. As found, the read failed on the works: no kathak piece was named ("exact piece URL to confirm"), the Irish step dance line had no page at all, and the Accumulation rights link is a dead page; the spin control also left out the days groups make and show their dances. All fixed in the plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s03.md:20 | FIRM | works, rights | No kathak piece named (frame: a solo by a named living dancer the unit plan picks), rights checked on the dancer's home page, "exact piece URL to confirm" | Named Aditi Mangaldas, *Widening Circles* (Chennai, 2014), a solo with fast footwork and spins on how all things are connected, no devotional theme on its page; rights on https://aditimangaldasdance.com/widening-circles.php, checked December 17, 2026; "As of" from her 2027 tour dates |
| s03.md:21 | FIRM | works, rights | Riverdance line had no maker and no page ("Irish cultural body URL to confirm") | Named the 1994 piece (Dublin, April 30, 1994, Eurovision interval act; Jean Butler and Michael Flatley, music Bill Whelan); rights on the RTÉ Archives page, checked December 17, 2026; "As of": the stage show still tours (2026 listings) |
| s03.md:19 | FIRM | rights | https://trishabrowncompany.org/repertory/accumulation.html returns 404, so the rights line was not checked on the work's page | Linked https://trishabrowncompany.org/repertory/accumulation-1.html, checked December 17, 2026; New York, October 22, 1971 from it |
| s03.md:120 | FIRM | safety | Spin control listed days 41, 42, 49, 50 only; groups make, critique, rehearse and show their dances with the class's moves on days 44 to 48 | "(days 41 to 50)" |
| s03.md:21 | SOFT | sensitive ground | The frame asks for step cards from a named practitioner's published teaching; no Irish source is named | Added "Irish step cards: a named teacher's published teaching, to be named"; name it at the section layer |
| s03.md (field 5, day 49) | SOFT | items | Re9.1.3a uses two Curio Class original cards "describing two movement traditions"; invented traditions should not stand for real cultures | Say the cards describe two real traditions from public sources, or label them invented styles |
| s03.md:22 | SOFT | showing | Seated version "map to same look-fors" names none; spins and stamping need a stated seated version | Name what a seated version shows per look-for |
| s03.md (field 3) | SOFT | builds on | Builds on adds unit 2 and the ELA lean, not in the rows' assumes or Seams row | Keep to da-g2-form and da-g2-respond; move the rest to a Leans line |
| s03.md:16 | SOFT | style | Slash chains and shorthand ("AB/ABA", "feeling/idea", "show/explain") | Plain full sentences |

Counts: 4 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: day 40 and 41 section plans use *Widening Circles* (no bells; spins slow, three at most) and the 1994 *Riverdance* piece (no hard shoes); the Irish step-card source is named there; day 49 work cards for Re9.1.3a.
For the brief: a unit plan names the piece, not only the dancer, for every work the frame leaves "the unit plan picks"; open each rights url on the day of the read (a repertory url can move).

Checked:
- Day list against days.csv (unitplan.py); kinds, codes, retrieval day 36 (3+5+10+15+4+3 = 40), baseline day 38, critique 45, rehearsal 46, scored 48 and 49, respond 50.
- Showing 3+5+24+5+3 = 40, two look-fors in about 4 minutes a group; written and show day 3+4+15+12+3 = 37, three written items a student, show items about 2 minutes a group; respond 3+5+25+4+3 = 40.
- Kathak: non-devotional piece, no bells, costume or devotional gesture; leave-out line kept; spins slow, at most three.
- Web: Accumulation's company page (1971, NYU Gymnasium); Widening Circles' own page (2014, Chennai, theme, footwork and spins) and Mangaldas's site (2027 dates); Riverdance's 1994 debut (RTÉ Archives) and 2026 touring (riverdance.com, theater listings).

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. s03.md:20, closing claim, family notes, field 10: kathak piece named with its page.
2. s03.md:21, field 10: Riverdance 1994 piece with makers and the RTÉ Archives page.
3. s03.md:19: Accumulation rights link corrected.
4. s03.md:120: spin control over days 41 to 50.
Word cap kept by cutting duplicated source urls, the range line, duplicated sensitive-ground clauses and the "students 18+" clause of the family notes.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

Filed by the lead as the fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader; an independent cold final re-check follows.

<!-- read-hashes {"unit:dance-grades-3-to-5:3": {"docs/courses/dance-grades-3-to-5/s03.md": "a5d1fe703e503b58"}} -->
