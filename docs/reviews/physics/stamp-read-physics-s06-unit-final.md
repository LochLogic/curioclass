STATUS: PASS
Line: unit physics 06 (trusted final read)

Read docs/courses/physics/s06.md in full. I checked it against the frame's unit 6 row (crosscutting requirements, literacy, hazards) and its seam lines, the scope's unit 6 section, coverage rows and the day 90 shorter-path rules, days.csv days 76 to 94, and the progression rows phys-wave-math, phys-digital-information and phys-wave-technologies plus s8-wave-amplitude-energy, s6-digital-signals and s6-light-paths. The plan agrees on the span, sections, kinds, codes, the day 76 readiness and day 78 reteach, the day 86 light-path retrieval, the day 90 four-form record and the day 91 transfer. I recomputed every wave, encoding and decoding value. Three FIRMs were found and fixed: a wrong light speed in glass, wave-spring controls missing from the frame, and a wrong license for a named reference.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/physics/s06.md:102 | FIRM | data value | The day 81 exit gives light in glass at 225 million m/s. That is n = 1.33, which is water. Ordinary glass is about 1.5 (about 200 million m/s), and no common glass is near 1.33. | Fixed: light at 500 trillion hertz, 300 million in vacuum and 200 million in glass; key wavelengths 0.0000006 and 0.0000004 m. |
| docs/courses/physics/s06.md:155 | FIRM | safety vs frame | The wave spring controls left out the frame's "flat ... at low tension", "one person gripping each end throughout" and "bring the ends toward each other until the spring is slack before either person lets go", as well as the provided-records fallback. | Fixed: the frame's controls and the fallback were added to the field 8 line. |
| docs/courses/physics/s06.md:171 | FIRM | source fact | The OpenStax Physics pages are labeled CC BY-NC-SA 4.0. The book's own license line reads Creative Commons Attribution (checked 2026-12-07). | Fixed: "CC BY 4.0 (the book's own license line)". |
| docs/courses/physics/s06.md:38-40 | SOFT | minutes | The readiness items take 3 + 3 + 4 = 10 minutes, the whole slot, leaving no time for directions or collection. | Cut one item to two minutes. |
| docs/courses/physics/s06.md:42 | SOFT | pointer | The light-path repair points to grade 8 day 96 (the red-moon model). The scope's last use of reflection, absorption and transmission is grade 8 day 26. | Point to grade 8 day 26 or the grade 6 light days. |
| docs/courses/physics/s06.md:97 | SOFT | exit | The day 78 exit asks three things (amplitude, digital recovery, three light interactions), above the plan's own "at most two parts". | Split it, or keep two parts. |
| docs/courses/physics/s06.md:157 | SOFT | frame materials | The frame names a flashlight and a water stream or clear gelatin to show light guiding. The plan uses supplied records only. | Offer the flashlight and water-stream demonstration on day 86 as optional. |
| docs/courses/physics/s06.md:173 | SOFT | source | The digital-communication reference is called "federal instructional text", but it is hosted by a nonprofit mirror. | Say "U.S. Naval Academy course text, nonprofit mirror; source to check". |
| docs/courses/physics/s06.md:29 | SOFT | wording | "Day 76's Tomorrow line is unavailable within the permitted reading scope" is process noise. | Delete. |

Counts: 3 FIRM, 6 SOFT.

For the layer above: none
For the layers below: Section 6.1 should use the corrected glass speed in its media table (about 200 million m/s). Day 78 repair materials should draw on grade 8 day 26 for light paths.

Checked:
- Days 77 to 92, kind counts, codes, the day 76 readiness rows, the day 78 reteach (30 + 10 + 6 + 4), day 90 (8 + 20 + 18 + 4), day 91 (15 + 12 + 18 + 5), day 92 (5 + 15 + 15 + 5 + 10).
- Points 14 + 14 + 18 + 4 = 50, 46/50 = 92 percent.
- Values: 500 Hz at 0.68 m and 3.00 m gives 340 and 1500 m/s; copies reach 1.00 against a regenerated 1; strips 1001 and 1011; the exits on days 79, 80, 81 (sound 0.276, 1.18, 4.72 m), 83, 84 (0101 against 0001; 0.66 misread), 86, 89 (0111) and 90; day 92 at 400 Hz gives 340 and 1480.
- Physics: no bulk shear waves in liquids, the photoelectric threshold depends on frequency not intensity, the solar cell collects charge internally, the ultrasound echo delay.
- Frame crosscutting and literacy (RST.11-12.4 and .7, WHST.11-12.1); safety against the frame and days.csv; cost $155.70.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s06.md:102, the day 81 exit glass speed corrected (500 trillion hertz; 200 million m/s; wavelengths 0.0000006 and 0.0000004 m).
2. s06.md:155, the frame's wave spring controls and the records fallback added.
3. s06.md:171, the OpenStax Physics license corrected to CC BY 4.0.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physics:6": {"docs/courses/physics/s06.md": "9568c4081b37b77f"}} -->
