STATUS: PASS
Line: unit visual-arts-grades-6-to-8 06 (trusted final read)

Read cold: docs/courses/visual-arts-grades-6-to-8/s06.md in full and through plan_facts.py, against the frame (unit 6 row, the year-to-year table, Models carried, the year 7 mid-year and year-end check rows, safety and sensitivity bullets), the scope and sequence (unit 6 section, checks, shorter path), days.csv days 83 to 96 (every column), progression rows va-g7-ideas and va-g7-revise with va-g6-ideas and va-g6-revise, APPROACH, STANDARD, the arts lens, UNIT-PLAN, plan-arts.md and the three ids' words lines. As found, the plan failed. The header's school days disagreed with days.csv. Three of the four works were not picked, although the frame and days.csv say the unit plan picks them: the Persian or Mughal painting, the LeWitt wall drawing and the Mehretu work were each a category with a collection or home-page link. Day 96 also left no minutes for set-up or clean-up, and the safe-use line named no days. All were fixed in s06.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s06.md:3 | FIRM | day numbers disagree with days.csv | "school days 48 to 80"; days.csv school_day for days 83 to 96 is 208 to 240 (band-wide) | "school days 208 to 240, days 48 to 80 of year 7" |
| s06.md:20 | FIRM | work not picked (days.csv day 86: "The unit plan picks an open-access painting with its maker, place, date and purpose") | "e.g., Shahnama of Shah Tahmasp / Hamzanama folio", Met collection home page | Shaikh Zada, *Bahram Gur in the Turquoise Palace on Wednesday*, folio 216 of a Khamsa of Nizami, Herat, 1524 to 1525, Met 13.228.7.10, public domain open access, its object page |
| s06.md:21 | FIRM | work not picked (frame: "the unit plan picks one and links the holding museum's page") | "wall drawing instructions (from 1968)", MASS MoCA home page | *Wall Drawing #118: 50 randomly placed points connected by straight lines* (1971), Art Institute of Chicago, described and linked, LeWitt estate copyright |
| s06.md:22 | FIRM | work not picked; living line without its source (frame and days.csv day 89: the unit plan picks the work and records whether living) | "layered architectural drawing", MoMA home page | *Empirical Construction, Istanbul* (2003), Museum of Modern Art, its object page (browser check); "As of December 2026: living and working, with solo shows in New York and Warsaw in 2026" |
| s06.md:93 | FIRM | cannot run in its minutes | Day 96: 5 + 25 + 10 = 40 with no set-up or clean-up, though groups draw thumbnails and rework | Set-up 4 + sort 3 + groups 23 + reflection 7 + clean-up 3 = 40 |
| s06.md:99 | FIRM | safe use incomplete | No days named for the drawing days, the wall showing (93) or the recorded talk (94, 95) | Day list added: 84 to 92 and 96 pencil and ruler at tables; 93 taped at reach, adult hangs higher, clear walkway; 94, 95 quiet corner, school device, sound only |
| s06.md:32 | SOFT | Builds on | "Unit 5 material control (retrieved day 92)": day 92 retrieves display, audience and the sharing plan (va-g7-look, va-g7-craft), not material control; and Builds on should come from `assumes` and the Seams row only | Keep va-g6-ideas and va-g6-revise; name day 92's retrieval in field 4 only |
| s06.md:47 | SOFT | retrieval miss | The day 92 miss is a "3-minute review" where other retrievals carry the ten-minute reteach | Ten-minute reteach from the unit 5 sharing-plan card |
| s06.md:24 | SOFT | showing | Day 93 shows no minutes (brief settled list) | Add the day's minutes |
| s06.md:23, 103, 104 | SOFT | wording after the pick | Range and family notes still say "Persian/Mughal" | "Persian (Herat)" |
| s06.md:60 | SOFT | look-for wording | "converge cleanly" reads close to neatness | "meet at the vanishing point" |
| s06.md:62 | SOFT | check minutes | "recorded quietly at teacher's table" while days.csv day 95 says a quiet corner | Quiet corner on the school's device |

Counts: 6 FIRM, 6 SOFT.

For the layer above: none.
For the layers below:
- Section 6.1 day 86 uses the Shaikh Zada folio (ten minutes), day 87 the LeWitt #118 instruction (a written rule students can follow), day 89 Mehretu's *Empirical Construction, Istanbul*.
- The Mehretu object page refused an automated read; the lead opens it at grade close (browser check).
For the brief:
- Where the frame or days.csv says "the unit plan picks", name the one piece with its item page; "e.g." and a collection home page are not a pick.
- Write school days as days.csv counts them (band-wide).
- A respond day shows set-up and clean-up minutes.

Checked:
- Caillebotte, *Paris Street; Rainy Day*, 1877, Art Institute of Chicago 20684, public domain (museum API).
- Shaikh Zada folio, Met 446606: painter, Herat, dated 1524 to 1525, public domain (museum API).
- LeWitt *Wall Drawing #118*, 1971, Art Institute of Chicago 196148, copyright the LeWitt estate (museum API).
- Mehretu *Empirical Construction, Istanbul*, 2003, MoMA, made for the 2003 Istanbul Biennial (search; MoMA page 403). Living: 2026 solo shows at a New York gallery (April to June) and the Museum of Modern Art in Warsaw (March to August) (search).
- Day list against days.csv; kinds (6, 1, 5, 1, 1); day 95 minutes (3 + 5 + 27 + 3 + 2 = 40); retrieval days 84 and 92 match `retrieves`; Carried matches the frame; recorded talk sound only, school device, never required; family note English and Spanish, yes asked, ids named; supply cost $10 matches the frame; no Cn10 task in the unit.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:
1. Header school days (line 3).
2. Persian painting picked with its object page (line 20) and the Sources line (line 108).
3. LeWitt wall drawing picked (line 21) and the Sources line.
4. Mehretu work picked with the As of line (line 22) and the Sources line; the "still to make" note for those URLs removed.
5. Day 96 minutes (line 93).
6. Safe use by day (line 99).
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

Filed by the lead as the fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader; an independent cold final re-check follows.

<!-- read-hashes {"unit:visual-arts-grades-6-to-8:6": {"docs/courses/visual-arts-grades-6-to-8/s06.md": "069c38887db8633a"}} -->
