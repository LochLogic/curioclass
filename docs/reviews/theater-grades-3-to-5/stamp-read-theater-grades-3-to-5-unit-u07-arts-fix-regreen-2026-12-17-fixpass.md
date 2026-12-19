STATUS: PASS
Line: delta unit:theater-grades-3-to-5:7
RIPPLE: none

The change rewrote the FastHorse line in the works list and in day 103. Both now say a touring production "that began in 2024" and paraphrase her words on Tiger Lily's people. The paraphrase matches her published words. The year was wrong: the tour premiered at the Ordway, Saint Paul, on 5 December 2023. It is now fixed in the works list, the day list and days.csv, with the Ordway page added to the sources. PASS after the fix.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s07.md:19 | FIRM | "for the tour that began in 2024": it premiered in December 2023 | "began in 2023" |
| s07.md:139 (day 103) | FIRM | Same year, quoted from days.csv | "began in 2023"; days.csv fixed under the ss node |
| s07.md:127 | SOFT | The sources had no page for the tour's start date | Ordway premiere page added |

Counts: 2 FIRM, 1 SOFT.
For the layer above: none (frame and days.csv fixed under their own nodes)
For the lower layers: none
Checked:
- Ordway press release: premiere 5 to 31 December 2023 in Saint Paul, then about 40 cities. Playbill: official opening February 2024, Baltimore.
- FastHorse says each of Tiger Lily's people is the last of a culture from elsewhere in the world.
- The day list matches days.csv word for word.
Fixed and re-checked:
1. s07.md:19, 2024 changed to 2023.
2. s07.md:139, the same change in the day 103 line.
3. s07.md:127, Ordway URL added to the sources. Source wording was trimmed to stay at the 1600-word cap.
unitplan.py check: PASS.

<!-- read-hashes {"unit:theater-grades-3-to-5:7": {"docs/courses/theater-grades-3-to-5/s07.md": "17c8dd05692aa1e9"}} -->
<!-- read-kind delta -->
