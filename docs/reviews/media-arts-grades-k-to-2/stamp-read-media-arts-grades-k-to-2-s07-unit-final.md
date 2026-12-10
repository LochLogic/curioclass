STATUS: FAIL
Line: unit media-arts-grades-k-to-2 07 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/media-arts-grades-k-to-2/stamp-read-s07-unit-read-gemini.md) found 4 FIRM. The fixes were made in the unit plan in the same change and are re-checked in media-arts-grades-k-to-2-s07-unit-final-recheck.md. The full read follows.


Read docs/courses/media-arts-grades-k-to-2/s07.md in full (through plan_facts.py) against the frame's unit 7 row, Seams, Models carried, safety and sensitivity lines, the scope's unit 7 section and check table, days.csv days 107 to 116 (every column), and progression rows ma-g1-make and ma-g1-judge (one hop to ma-k-make, ma-k-judge, ma-g2-make, ma-g2-judge), with APPROACH, STANDARD, the arts lens, UNIT-PLAN.md and plan-arts.md "Settled". As found the plan failed on four FIRM faults: both works linked only to museum home pages with "browser check" (and the Ojeikere print sent to two museums that are not its holder), the Carried list contradicting the frame's models, and a misstated screen-time rule. Day list, day span, kinds, codes, assessed days, retrieval days and talk check arithmetic all match. After the fixes it passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s07.md:18, :135 | FIRM | work fact / Settled | Bechers' *Water Towers* dated "1980 grid", linked only to guggenheim.org and moma.org home pages, "exact object URL needs browser check" (Settled: one specific piece, never a home page) | Dated 1968 to 1980, nine photographs as one grid, Guggenheim collection, linked to https://www.guggenheim.org/artwork/500 (checked) |
| s07.md:19, :135 | FIRM | work fact | *Onile Gogoro Or Akaba* (1975) linked to the Met and MoMA home pages; the print checked is held by the Hessel Museum of Art, Bard College | Linked to https://bard.emuseum.com/objects/6278/onile-gogoro-or-akaba (checked) |
| s07.md:24 | FIRM | contradicts frame | Carried names media-ethics-check, look-describe-interpret, critique-protocol; the frame's Models carried names revision-log and critique-protocol for unit 7 and storyboard as review (also the rows' model_in and model_out) | Carried now names revision-log and critique-protocol as used again, storyboard as review, the other two as review |
| s07.md:125 | FIRM | safety | "max 10-minute screen breaks" says the opposite of the frame's rule (no child at a screen for more than about ten minutes at a stretch); no small-items or hand-washing line though objects are handled by grade 1 children | Rule restated as the frame's; objects larger than a mouth, nothing in a mouth, hands washed after found objects (days 108 to 114 and 116) |
| s07.md:21 | SOFT | words | Four discipline words; the frame lists six (record and effect dropped), though APPROACH says three to five | Add record and effect, or the lead aligns the frame's "six words" line with APPROACH |
| s07.md:55 | SOFT | item | A day 112 MA:Re9.1.1 row on partner critique "checked day 115" is not an end-of-unit item (the evidence line is the day 115 talk item on an unseen piece) | Mark it as practice, not an item |
| s07.md:100 | SOFT | goal map | Day 110 exit holds two asks (meaning and a change) | One ask |
| s07.md:20, :91 | SOFT | minutes | Day 114 (showing and rotation 3) has no minute plan | Give the showing walk and rotation minutes inside 40 |
| s07.md:28 | SOFT | builds on | Last use given as day 51; the read view says day 52 | Use 52 |
| s07.md:15, :124 | SOFT | style | Slash chains ("make/record", "spot/circle", "pencils/crayons") | Plain words |

Counts: 4 FIRM, 6 SOFT.

For the layer above: frame.md Reading load bullet says "each unit teaches its six words in depth" while APPROACH says three to five; suggest "three to five of its six words in depth".
For the layers below: section 7.1 should take the Guggenheim and Bard links; day 114's minutes for the walk and rotation; day 112's Re9.1.1 is practice, not a score.
For the brief: Each work's link is the object's own page (accession page), found by search the same day; a home page with "browser check" fails. Write the frame's Models carried row for the unit, not a stock list. Copy the frame's safety rules word for word (the screen-time rule was inverted in units 7 and 9).

Checked:
- Day list against days.csv 107 to 116: matches word for word; header, kinds, sections, codes, assessed and retrieval days match.
- Talk check day 115 (5 + 5 + 21 + 4 + 5 = 40) and respond day 116 (5 + 25 + 5 + 5 = 40).
- Web: Guggenheim page for *Water Towers* (Bernd and Hilla Becher, 1968 to 80, nine gelatin silver prints); MoMA's *Water Towers* is a different 1988 grid; Bard Hessel page for *Onile Gogoro Or Akaba* (Ojeikere, 1930 to 2014, 1975).
- Sensitive ground: no hair or body task; no Cn10 task in this unit.
- unitplan.py check: PASS.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Line 18 and field 10: Bechers' date and Guggenheim object link.
2. Line 19 and field 10: Ojeikere link to the holding museum's object page; "Still to make" no longer asks for the URLs.
3. Line 24: Carried list follows the frame's models.
4. Line 125: screen-time rule restated; small items and hand washing added.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.
<!-- read-hashes {"unit:media-arts-grades-k-to-2:7": {"docs/courses/media-arts-grades-k-to-2/s07.md": "a6435afc39cea0ca"}} -->
