STATUS: PASS
Line: unit visual-arts-grades-3-to-5 06 (trusted final re-check of the fixed text)

The fix (drift 0.047) dropped the proposed section breaks. It named one Chicano Park mural, *Chicano Park Takeover* (1976, Guillermo Rosette, Felipe Adame and Octavio Gonzalez), in the hook and the work line, with an SDSU item page and a "picture not seen: the teacher checks it for fighting first" control. It rewrote the Tiébélé line with the UNESCO gallery as a browser check and kept the park's own pages in field 10 for the sensitivity read. It also corrected the readiness last-use days: `va-g3-ideas` day 36, `va-g3-revise` day 52, `va-g4-craft` day 80. The days.csv day 81 goal ("the murals of Chicano Park") is still met by studying one named mural among them. PASS.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| s06.md:15 | SOFT | The Purpose ("records the neighborhood's April 1970 claim") comes from the title and the SDSU page's history, not from a description of the mural itself. The plan flags the picture as not seen. | Confirm the subject at the browser check and adjust the Purpose if needed. |
| s06.md:15 | SOFT | "begun 1973" is not on the cited SDSU page (its earliest listed murals are 1975). It is widely documented (March 1973), and the park's own pages are in field 10. | Optionally source 1973 to `https://chicanoparkmuseum.org/`. |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the layers below: none
Checked:
- SDSU Monuments and Memory page (web, opened): *Chicano Park Takeover* (1976) by Guillermo Rosette, Felipe Adame and Octavio Gonzalez, restored 2011; April 1970 movement under the Coronado Bridge.
- Royal Court of Tiébélé: UNESCO World Heritage List 2024; looking only, no copied symbols (unchanged control).
- days.csv last use: va-g3-ideas day 36, va-g3-revise day 52, va-g4-craft day 80 (unit 5's respond day). Retrievals on days 82 and 90 match.
- Day list against days.csv (unitplan.py check PASS).
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:visual-arts-grades-3-to-5:6": {"docs/courses/visual-arts-grades-3-to-5/s06.md": "85606adff6927ade"}} -->
