STATUS: PASS
Line: unit physics 10 (trusted final read)

Read cold: docs/courses/physics/s10.md in full, against the frame's unit 10 row and lines naming unit 10, the scope's unit 10 section, cost row and check 3, days.csv days 145 to 160 (the day 151 supplies and safety), the progression row phys-early-earth-history (one hop to s6-geologic-time, s8-solar-system-scale and chem-nuclear-processes), and the shared context. Several things match the layers above: the span, the sections, the kinds (3 understanding, 4 application, 1 check, 2 respond), the day 145 readiness and day 147 reteach (20+10+15+5), the day 154 split (35+10+5, 20 of 20 points on transfer), the dated Allende and Murchison samples beside the ancient and younger lunar rocks, and the damp-sand crater work (a release height of at most 20 cm, eye protection, damp cleanup, no flour or cocoa). The arithmetic is right: 24 million years and $42. The source facts were checked: Allende 4,567.44 ± 0.34 million years (Yin and colleagues, LPSC 2008, checked live), Murchison carbonates 4,562.6 +1.4/-1.9 million years (Fujiya, checked live), sample 60025 at 4.36 billion years, the Chang'e-5 basalt at 2.03 billion years, and the USGS 4.54 billion years. One FIRM was found: the field 10 labeling instruction gave a single method, "lead-lead", and a single component, "inclusions", for both meteorite cards. The Murchison age is a manganese-chromium carbonate age, so its card would have been mislabeled. Fixed. Verdict as found: FAIL on one FIRM; after the fix, PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/physics/s10.md:140 | FIRM | fact | "label component (inclusions), method (lead-lead), uncertainty" follows both meteorite records, but the Murchison date is a carbonate Mn-Cr age, not a lead-lead age of inclusions. | Replaced with "label each component, method and uncertainty: Allende inclusions, lead-lead; Murchison carbonates, manganese-chromium." Also changed "Yin, 2008" to "Yin and colleagues, 2008" in the same line (done). |
| docs/courses/physics/s10.md:61 | SOFT | spelling | UK "favour". | "favor". |
| docs/courses/physics/s10.md:141 | SOFT | source | The LPI sample page's license is "CC BY 4.0 (unverified)". | Keep "source to check" until it is confirmed. |
| docs/courses/physics/s10.md:149 | SOFT | source | The observatory text was not reached (the plan says so). | Obtain it before the sensitivity read. |
| docs/courses/physics/s10.md:83 | SOFT | checker note | unitplan.py notes that "(E, F)" tags two letters (it reports line 140). These are two distinct errors on day 149, so this is acceptable. | none |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: The day 151 section plan must hold the 7-minute cleanup and the three trials per sphere inside 50 minutes. The day 155 split (5+20+15+5+5) belongs in section 10.2.

Checked:
- Span, sections, kinds, goals, codes and supplies and safety against days.csv; cost against the scope.
- Readiness only on s6-geologic-time; retrieval of the solar-system scale, orbits, crust resetting and half-life on day 147.
- Assessment coverage of every HS-ESS1-6 part named in the day 154 note; component arithmetic (8×2 + 2×2 = 20).
- Exits on days 150 and 155: new cases, keys right.
- Facts and named sources (two checked live); the frame's fall years and places.
- Sensitivity: belief privacy and the limit of the faith sources is named.
- unitplan.py check: PASS on s10.md before and after the fix.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s10.md line 140, field 10 meteorite row: the labeling instruction now gives each sample its own component and method (Allende inclusions, lead-lead; Murchison carbonates, manganese-chromium), and the citation is "Yin and colleagues, 2008".
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physics:10": {"docs/courses/physics/s10.md": "a25cde323216db98"}} -->
