# Science grade 3: ripple check after the layer-above fix, 2026-12-07

- Day 50: the days.csv note gains "flamingos fed less shrimp turning paler". The s03.md Day list row 50 is copied word for word. FIXED: courses/science-grade-3/u03-3/d050.md now teaches the flamingo case, retold from a zoo page (source G13), in 2 minutes inside the 16-minute cases part. Each of the four card cases now takes 3.5 minutes, hearing one pair instead of two. docs/courses/science-grade-3/u03-3.md day 50 matches. Re-read: PASS (45 minutes; 665 teacher words, cap 675). Mark restamped.
- Day 52: the exit "mint cuttings" became "mint seedlings grown from parent M's seeds" in days.csv, the s03.md day 52 exit item, u03-3.md (E52 and the day 52 shared shape), the exit card (cards-exits-47-52.md), items.csv s03-X52 and s03-X52b, wrongs.csv s03-X52, and two ledger.csv entries. The s03-X52 stem was split to keep sentences at 15 words or fewer. MATCH for d052.md itself: it renders the item and says "mint card", so no text change was needed. Mark restamped.
- Day 1: "and sk-weather-watch (last used grade 1)" was dropped from the days.csv note and the s01.md:156 copy. FIXED:
  - d001.md readiness now reads only s01-R1 and s01-R2, 4 minutes each, still 10 minutes in all (the frame's 10 minutes).
  - The ripple reached day 2's repair slot and the unit plan's readiness field. Changes, all small: readiness.md; s01.md field 4 (row 3 removed, rows 1 and 2 at four minutes, the day 2 paragraph and goal-map row 2); u01-1.md (lines 23, 30, 76, 86 and 148).
  - courses/science-grade-3/u01-1/d002.md: two piles; slot 3, weather, is now whole class, still 30 minutes. d002's row did not change, so its mark was not restamped.
  - handbacks.csv: the s01-R3 row was removed.
  Re-read: PASS. Day 1 mark restamped.
- Day 119: RED (needs new pieces). Real 1991-2020 Tucson numbers were reached:
  - NWS Tucson monthly normals: mean temperatures, °F.
  - Arizona State Climate Office Tucson sheet (from NOAA Regional Climate Centers, marked preliminary): days with 0.01 in or more of precipitation.
  - Seasonal means work out to about spring 21 °C / 7 rainy days, summer 31 / 21, autumn 22 / 11, winter 12 / 12.
  No sourced seasonal prevailing wind direction could be found: www.ncei.noaa.gov's data service was refused by the proxy (403), and the NCEI engineering sheet gives wind roses only. The card's wind lines and three items need it. Replacing the numbers would also rewrite all seven c3-E119 keys, the wrongs, the faulty table and graph, and the graph scale (0 to 22). Those are new pieces, so day 119 is unchanged.

Gate: `python -X utf8 scripts/gate.py --course science-grade-3`: 0 failing findings, 7 new note lines (word counts), 0 new orphans, and no changed-upstream line for days 1, 50 or 52. The 3 baseline UK-spelling lint lines are unchanged.
