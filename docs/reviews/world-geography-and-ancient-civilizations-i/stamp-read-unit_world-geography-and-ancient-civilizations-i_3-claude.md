STATUS: PASS
Line: delta unit:world-geography-and-ancient-civilizations-i:3
RIPPLE: none

The Codex plan-fix job changed nine lines of s03.md, with no parent change. In the five day 37 assessment rows (52 to 56), the Owner cell now carries a build note: use the numbered component blanks and shapes in section 3.3, and read May rainfall once for both items. "harbour" became "harbor" (line 54). The day 31 exit (line 90) now uses two invented city graphs and asks which needs more backup water. Retry card R2 (line 105) now plots T with no coordinate caption and asks for a trace from zero. Retry card R16 (line 119) now shows S alone, with longitude above and latitude at the side. In the goal map, day 31 (line 130) now names two city graphs, and day 32 practice (line 131) now compares the river band with lower-density dry areas and keeps no data separate. I checked each change against u03-2.md (E31 at line 53, the shared shape at line 115, the day 32 "separate no data" step at line 96), u03-3.md (the day 37 sealed packet, item 1 using the item 3 rainfall reading as its graph component, and the R2 and R16 card notes at lines 153, 157 and 185), items.csv (s03-X31 stem and key, s03-E1-1 to E4b-3 numbered components, s03-E3-2 "Cross-reference item 1 without another mark") and days.csv (days 31, 32, 37 and 38). Every changed line agrees with them. The day 31 numbers match (A warms 19 °C and loses 16 mm; B warms 9 °C and gains 7 mm). The revised day 32 practice also fits the frame limit against calling the desert uninhabited. The Owner-cell build note follows the same convention s04.md uses. unitplan.py check passes s03 and u03-1 to u03-4. Verdict: PASS, no edits.

| File:line | Severity | What | Fix |
|---|---|---|---|
| s03.md:55-56 | SOFT | The 4a and 4b Owner cells repeat "Read May rainfall once for both items," which only concerns items 1 and 3. No period follows "section 3.1/3.2" before the note. | not fixed (convention shared with s04) |
| s03.md:119 | SOFT | The R16 stimulus no longer states S's position; whoever makes the card has to take 22° N, 13° E from the key. Workable, since u03-3 line 185 matches. | not fixed |
| s03.md:73, 74, 146 | SOFT | UK spellings "kilometres" and "millimetres" in unchanged lines (the job fixed only "harbour"). | not fixed |

For the layer above: none.

Data fixes for the lead:
- days.csv day 32 goal reads "dense river valleys beside nearly empty deserts". The plan (s03 line 131, u03-2) now compares the river band with lower-density dry areas and keeps no data separate. Suggest "dense river valleys beside lower-density dry areas". SOFT; no item stem or key gives away or contradicts its answer.

<!-- read-kind delta -->
<!-- read-hashes {"unit:world-geography-and-ancient-civilizations-i:3": {"docs/courses/world-geography-and-ancient-civilizations-i/s03.md": "8be4168ea3f4e158"}} -->
