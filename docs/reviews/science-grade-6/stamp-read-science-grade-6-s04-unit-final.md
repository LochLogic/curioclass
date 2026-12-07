STATUS: PASS
Line: unit science-grade-6 04 (trusted final read)

Read cold: docs/courses/science-grade-6/s04.md in full against the frame (unit 4 row, seams, models, cross-subject, source map), the scope and sequence (unit 4 section, returning-skills ledger, coverage rows, course-level check 2, minute ledger), days.csv days 91 to 115, source-map.csv rows OSE 6.4 L1 to L14, and progression rows s6-rock-cycle, s6-plate-evidence, s6-surface-change-scales and s6-geologic-time. As found the read failed on three FIRMs: day 92 opened on the marine fossil that the scope holds for day 114, the generated day list's day 92 goal did not match days.csv, and the MS-ESS2-2 end-of-unit record left caves, water, ice and wind transport and sudden events unscored, though days.csv day 113, the scope and the row assign them to that record. All three are fixed in s04.md. The remaining SOFTs do not fail the read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:16, s04.md:97 | FIRM | contradicts layer above | Day 92 showed "a description of marine fossils" and the goal map exit asked for an explanation of the marine fossils. The scope says the fossil "waits for lesson 14 on day 114", and the frame and days.csv anchor day 92 on Everest's height and position measurements. | Line 16: "Day 92 shows original records of Mount Everest's measured height and position changing over time, without causal arrows. Students draw a first explanation of what moves and raises the mountain and ask the compelling question; the marine fossil near the summit waits for day 114." Line 97: exit "Draws a first explanation for a mountain's changing height and position", practice "Studies Everest's height and position records and asks questions". (done) |
| s04.md:181 | FIRM | mechanical field vs data | The day list's day 92 goal ("Observe marine-fossil and elevation evidence from a rising mountain...") is not the days.csv goal. | Copy the days.csv goal: "Observe measurements of Mount Everest's changing height and position and open the question board." (done) |
| s04.md:64, s04.md:67 | FIRM | contradicts layer above | G (MS-ESS2-2) scored only 6 components and called cave enlargement, water, ice and wind transport, and landslide, eruption and impact changes "unscored practice". But days.csv day 113 says this record "completes its end-of-unit product evidence", the scope lists caves, water, ice and wind, and slow or sudden change, and the row says MS-ESS2-2 in full. All of that content is taught by day 113, and G is scored only after the day 114 revision. | G is now 9 points, adding cave enlargement underground; transport by water, ice and wind; and sudden landslide, eruption and impact changes. The "score only components taught before 113" sentence is replaced with "Every component is taught by 113 and scored only after the day 114 revision." The total is now 39 points. (done) |
| s04.md:142 | SOFT | response timing | The unit 4 letter repairs take 5 minutes of day 116, unit 5's condensed three-meeting anchor. s05.md:16 agrees, but the scope counts end-of-unit response once, on day 115. | Optional: run the repairs in day 115's ten response minutes from the day 114 draft feedback. |
| s04.md:148 | SOFT | feasibility | "At most 24 students per adult; larger classes use the paper path" sends a 30-child class with one adult to paper on every hands-on day. This clashes with the six-group allowance at :146. | Name a second adult, or a half-class rotation with the paper task running alongside. |
| s04.md:69, s04.md:89, s04.md:166 | SOFT | time | Day 112 keeps base lesson 12 "whole", but T (10), G (5) and the exit (3) leave 32 minutes for a 45-minute base lesson. The plan already offers to move G to 113. | Make the G move the default, or drop the day 112 exit. |
| s04.md:118 | SOFT | time | Day 114's goal-map exit has no minutes: 20 synthesis + 10 R + 10 P + 10 G/T = 50. | Mark day 114's exit as replaced by the R and P drafts. |
| s04.md:86, s04.md:89 | SOFT | exit form | The day 96 and day 112 exits each carry two asks. | Keep one ask each. |
| s04.md:64, s04.md:71 | SOFT | layer content | The frame and row say "with a local landform where possible", but no local landform option is named for G. | Add a local landform card as an option. |
| s04.md:22, s04.md:45 | SOFT | generated block | The dimension table and the earlier-rows table under these lead-ins are empty. The same is true in s01, s03 and s06, so it looks systemic. | Regenerate when the generator restores them; checker passes. |

Counts: 3 FIRM, 7 SOFT.

For the layer above: none
For the layers below: none (no section plans exist yet). Section writers: open day 92 on Everest's height and position records, and score G at 9 points.

Checked:
- Day span 92 to 115, sections and their days, and kinds (7/1/14/1/1) match days.csv. After the fix, every day-list goal, code and note matches days.csv (scripted diff).
- Readiness on day 91 (layers, stability-change, tectonic maps; 2+6+2 minutes) and the day 93 response (5+30+10+5) match the scope and rows. The day 94 retrieval matches.
- End items: R 12, P 10, G 9, T 8 components counted. The T arithmetic (46 cm; 4 and 3 cm at 1 cm per 100 million years) and the exit 96 rates (4 and 7 mm a year) are right. Day 115 minutes are 15+15+10+10.
- Facts: mantle mostly solid, relative versus numerical age, the 4.6-billion-year age, Everest marine limestone. Safety: enclosed samples, no acid, flame or melt, foam alternative.
- unitplan.py check run.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s04.md:16 and :97: day 92 now opens on Everest height and position records; the fossil waits for day 114.
2. s04.md:181: day 92 day-list goal copied from days.csv.
3. s04.md:64 and :67: G scores caves, water, ice and wind, and sudden events (9 points); the total is 39.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-6:4": {"docs/courses/science-grade-6/s04.md": "c794429f2eb8e121"}} -->
