STATUS: PASS
Line: frame visual-arts-grades-k-to-2 (trusted final read, align up)

Read the full frame (290 lines), its frames.csv row, the 24 va K to 2 progression rows, the arts lens, STANDARD.md and the named APPROACH sections, and the grade 3 seam of the 3 to 5 frame; checked the linked museum pages. No hard fault: ids, totals, check weeks, the once-a-week path, the Cn10 options and the hand-ons all hold, so the verdict is PASS with two wording notes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/visual-arts-grades-k-to-2/frame.md:34-35 | SOFT | self-contradiction (wording) | Says the once-a-week respond sessions (weeks 19 or 18, and 27) "are not check weeks", but line 102 lists week 19 as a grade 1 core check week and week 18 as a grade 2 core check week. A respond session is not a check, so nothing taught or assessed changes. | Replace "which are not check weeks" with "a respond session holds no course check, so it may share a week with a core check (year 1 week 19, year 2 week 18)". |
| docs/courses/visual-arts-grades-k-to-2/frame.md:83 | SOFT | wording | "two in units 3, 7 and 11, which own two products": unit 3 has one product (the place-story picture carries both VA:Cr2.3.Ka and VA:Cn10.1.Ka, line 215). Its second check day is the judging talk day (line 231, "product and judging records (days 48 and 49)"). | Replace "which own two products" with "which each own a product day and a judging talk day". |

Counts: 0 FIRM, 2 SOFT.

Checked:
- frames.csv: 12 units, 192 days, 40 minutes, 2 a week. Units table: year K 18+16+14+12, year 1 18+16+14+12, year 2 16+16+16+12, 60 a year, 180 in all, plus 12 check and respond days, 192. Matches the prose and `frame.py check` (0 failures; the note gives K 60, 1 60, 2 60).
- Progression slice: all 24 va rows (K, 1, 2) placed once, in the right unit pairs. Each year claims exactly its 15 ids in its own year (`.Ka` in units 1 to 4, `.1a` in 5 to 8, `.2a` in 9 to 12), 45 in all, as STANDARD.md 3.1 and 3.2 require. No id is placed twice or in the wrong year. Each unit's End-of-unit evidence names every owned id. `progression.py check arts`: 0 failures, nothing naming this course.
- Day ranges and check weeks recomputed (week = day / 2, rounded up). K and year 1: units 1 to 18, 19 to 34, check 35 and 36 (week 18), 37 to 50, check 51 and 52 (week 26), 53 to 64. Year 2: 16, 16, check year days 33 and 34 (week 17), 16, check 51 and 52 (week 26), 12. The band days in the course-level checks table (99, 100, 115, 116, 161, 162, 179, 180) and the carried-record days (33, 48, 49, 97, 112, 113, 159, 176, 177) all fall inside the right units. None of the check weeks is on a core check week listed on line 102.
- Once-a-week path: K and year 1 9+8+6+5, year 2 8+8+7+5, each with 4 check and respond sessions, 32 sessions. The check sessions land in week 18 (17 in year 2) and week 26, as stated.
- Check-day minutes: 5 + 5 + 24 + 4 = 38, inside 40. Six groups of five is 30 children. There is no paint or clay on a check day.
- Cn10 (own-life) tasks: units 3, 7 and 11 each offer an invented, story-character or public option, marked the same, in the teaching line, the evidence line and the sensitive-topics column.
- Safety: no heat source, blades by an adult only, non-toxic labels, the dough allergy, no powdered clay, cast-offs with no glass or sharp lids. These are consistent with APPROACH "Safe use".
- Pacing statement: 80 minutes against the 50-minute elementary figure (30 over, 10 short on the once-a-week path), matching STANDARD.md 3.4.
- Works and facts. Museum pages opened: LACMA 285405 is Esther Mahlangu, Ndebele Patterns, 2015, artist born 1935. Met 654092 is Annie Mae Young's Strip Medallion quilt, 1976, artist 1928 to 2012; the frame defers the title to the museum, which is fine. Whitney 2260 is Ruth Asawa, Untitled (S.270 ...), 1955 (refabricated 1957 to 1958). Walker "bicho" is Lygia Clark, Bicho, 1960, aluminum. Met 319872 is El Anatsui, Between Earth and Heaven, 2006, recycled bottle caps. Search confirmed Kandinsky, Improvisation 27 (Garden of Love II), 1912, at the Met, and Ringgold's Woman on a Bridge #1 of 5: Tar Beach, 1988, at the Guggenheim. Also consistent: Hokusai (about 1830 to 1832, Met), Cassatt, The Child's Bath (1893, Art Institute of Chicago), Durer's Young Hare (1502, Albertina), the Met's William hippo (Middle Kingdom, about 1961 to 1878 BCE, tomb object), Hiroshige's Sudden Shower (1857, Brooklyn), Monet's bridge (1899, Met), Bruegel's The Harvesters (1565, Met), Cloud Gate (completed 2006), Chinese paper-cut (UNESCO 2009), the origin of alebrijes, and the birth years of Kusama, Wiltshire, Goldsworthy and Anatsui. No wrong fact found.
- Seams: the eight hand-ons to grade 3 match the 3 to 5 frame's "Picked up from" table and its unit 1 to 4 retrievals (feeling sort, clean-up card, many solutions and own question, two-way talk, new use for an old object, meaning from mood, theme exhibit, work cards). Each of these is taught here. There is no frame before this one. All eight models are carried.
- Lens "Across the arts": the disciplines are not merged, and there is no Cn10 gap. Every year touches all four processes. Each year has works from several regions and periods and includes living makers.

For the layer below (not judged): none.

Not checked:
- scope and sequence, days.csv and every layer below (align up)
- the open-access status of each work, which each unit plan checks on the item's own page as the frame states

<!-- read-hashes {"frame:visual-arts-grades-k-to-2": {"docs/courses/visual-arts-grades-k-to-2/frame.md": "ec15021d01958e00"}} -->
