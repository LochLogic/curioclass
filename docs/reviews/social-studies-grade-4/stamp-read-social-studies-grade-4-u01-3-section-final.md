STATUS: PASS
Line: section social-studies-grade-4 1.3 (trusted final read)

Read cold: docs/courses/social-studies-grade-4/u01-3.md in full and its 10 pieces (opener, canada-trails, mexico-caribbean-trails, containment-government, exit-09 to exit-11, key-09 to key-11), against s01.md, days.csv days 9 to 11 and the s01 items.csv rows. The days, kinds, codes and minutes (40 each, matching days.csv) agree with the data. The exits (X9 Prince Edward Island, X10 Sonora and Barbados, X11 Tucson chain, P11-E Card N) and the owned Q2 locations and terms match the unit plan's E9 to E11 rows and Q2. Facts are right:
- Prince Edward Island is a province. Yukon and Northwest Territories are territories.
- Tucson is in Pima County, Arizona.
- Cherokee Nation has executive, legislative and judicial branches.
- Citizen Potawatomi Nation governs itself within the United States.
- The Caribbean includes countries and other territories.

The rendered index maps put Ontario at C3, British Columbia at A3 and Jalisco at B3, as the trails say. Verdict as found: no FIRM, three SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-4/u01-3/key-09.md, key-10.md, key-11.md | SOFT | key (built) | Every item carries a catch-all wrong "Any other unsupported response." under error "x", which is not a register letter. | wrongs.csv rows (see For the layer above). |
| courses/social-studies-grade-4/u01-3/canada-trails.md (SVG) | SOFT | picture | The BC dot sits almost on the row 2/3 grid line, so A3 versus A2 is hard to see for s01-P9-1's trail. | Move the BC dot about 10 units south inside row 3. |
| courses/social-studies-grade-4/u01-3/mexico-caribbean-trails.md (Cuba inset SVG) | SOFT | picture | The inset letter C overprints the island's coast. | Set C beside the island. |

Counts: 0 FIRM, 3 SOFT.

Items whose printed task or key changed: none
For the layer above: wrongs.csv: replace the "x" catch-all rows on unit 1 items with the item's real letter, or drop them, since the look-fors already cover them.
For the layers below: d011 Side 2 prints "Reference: Native nations can govern themselves within the United States" beside Card N, which states s01-P11-E's answer. Keep Card N's own present-government lines and remove the general reference from the exit box.

Checked:
- Plan fields against s01 fields 2 to 7 and the goal map rows for days 9 to 11. Error letters D, H, N, E, F and L, with their moves.
- Minutes match days.csv.
- Every exit stem matches items.csv. Keys credit the equivalent wordings the plan allows.
- Sensitivity: Native nations in the present, no invented nation, Nunavut not called a nation, no child's address or identity.
- Pictures: all SVGs were rendered and inspected.

Not checked: day files (opened d011 Side 2 only, to compare the Tucson inset with the day 15 Madison inset).

The read found 0 FIRM. Fixed and re-checked: none
Checks: unitplan.py: PASS for u01-3.md. plan.py: the day 11 note on "Native nations are nations too" is a SOFT-level question that the plan answers through P11-E. printday.py and keypages.py: no FAIL. gate.py: 0 failing findings against the baseline. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:1.3": {"courses/social-studies-grade-4/u01-3/canada-trails.md": "83eb0ce83da2e5a8", "courses/social-studies-grade-4/u01-3/containment-government.md": "12869cc2cded1f57", "courses/social-studies-grade-4/u01-3/exit-09.md": "5087aa3e2ca39a9c", "courses/social-studies-grade-4/u01-3/exit-10.md": "f09d4766ffac3110", "courses/social-studies-grade-4/u01-3/exit-11.md": "5c5ef7e1425f194e", "courses/social-studies-grade-4/u01-3/key-09.md": "5cd4aa1cc6015d43", "courses/social-studies-grade-4/u01-3/key-10.md": "cfd3a6f3ff182453", "courses/social-studies-grade-4/u01-3/key-11.md": "d3cedcd62d97957b", "courses/social-studies-grade-4/u01-3/mexico-caribbean-trails.md": "a23cfc9f1a219d99", "courses/social-studies-grade-4/u01-3/opener.md": "45a75a7c06ca43e7", "docs/courses/social-studies-grade-4/u01-3.md": "43afa1fb93852ace"}} -->
