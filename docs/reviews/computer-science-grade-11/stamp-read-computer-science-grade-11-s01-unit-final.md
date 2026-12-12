STATUS: PASS
Line: unit computer-science-grade-11 1

I read docs/courses/computer-science-grade-11/s01.md in full, both on its own and as plan_facts renders it. I checked it against the frame's unit 1 row, Seams, Models carried, Course order, Devices, Safety, Costs and Sensitivity lines; the scope and sequence's unit 1 section, Elective entry and mid-year lines; days.csv days 1 to 9; progression rows g11-fix-security-flaw and g10-breach-causes (one hop back); the subject APPROACH, STANDARD, lens, UNIT-PLAN and DEFAULTS; and the standards lines for HS-SYS-SE-33, HS-SYS-SE-32 and S1-CYB-TS-08. Everything agrees with the layers above: the day span, the sections, the kinds (4 understanding, 3 application, 1 check, 1 respond), the codes, the readiness check on day 1, the day 2 retrieval, the device days 4 and 5 with their four paths, the safety lines and the costs. The anchor (the pretend club page) is traced, then modified, then made, and the five unplugged days are counted. Every keyed answer traces right: the planetarium log ends on Comet, with integrity lost and the label in use; the tide pool loses availability in transit and the control is detective. Each sitting's minutes add up (3 + 40 + 2; 5 + 8 + 15 + 9 + 3). I found no FIRM. The NIST SP 1800-26A citation is supported: the summary names the CIA triad and data "in storage, during processing, and while in transit". Verdict as found: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:118 | SOFT | tools field | APPROACH field 8 asks for a link to the course's TOOL-ASKS.md. There is none, and the file does not exist yet. | Add "Asks: [TOOL-ASKS.md](TOOL-ASKS.md) (planned)." once the file exists. |
| s01.md:35-36 | SOFT | readiness item | Item 1's stem ("It stayed unchanged and available to the crew") hands item 2 its corner by elimination, and the stem itself states the cause item 1 asks for. | Drop "It stayed unchanged and available to the crew". Give the cause as an event to classify (for example, the crew followed a link in the notice). |
| s01.md:58-60 | SOFT | check items | Items 1a, 1b and 2 each bundle three to six asks. They are scored by part, so this is not a fault, but the brief asks for one ask per item. | Number the asks as sub-parts (1b-i to 1b-vi), each with its own look-for. |
| s01.md:27 | SOFT | where it sits | "Comes back" leaves out the retrievals that days.csv places on days 11 and 14 (g11-fix-security-flaw). | Add "unit 2's day 11 and 14 openings retrieve the flaw report". |
| s01.md:140 | SOFT | source link | The 1800-26A.html link failed to load when fetched. The same summary loads at .../1800-26/VolA/index.html. | Change the URL to https://www.nccoe.nist.gov/publication/1800-26/VolA/index.html. |
| s01.md:72 | SOFT | teacher load | The plan asks for "written comments on every draft before day 7" (about 90 drafts in three school days) and also says to read a rotating third each day. The two pull against each other. | Limit the written comments to the day 6 draft, or to the flagged third. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (no section plans exist for unit 1)

Checked:
- Header days, school days, weeks, sections and kinds against days.csv and the scope.
- Field 2: parts by verb, limits as the row notes set them, practices CT6, CT7, CT9, ESR1 and IC3 each with its day, the anchor shown, withdrawn and first built alone, and the five unplugged days counted.
- Field 4: the "Start-of-year check:" line on day 1, the day 2 retrieval, the reteach minutes (3 + 5 + 2), and the grade 10 day 26 sort confirmed in grade 10's days.csv.
- Field 5: every item traced and keyed, the sitting minutes, the owners, assessment only after teaching, and look-fors with meets and does-not-meet samples.
- The goal map, the error register (one mistake per letter), and the day 7 and day 9 minutes (3 + 12 + 18 + 9 + 3; 5 + 8 + 19 + 3 + 10).
- Field 8: the tool's jobs, the four device paths and the station arithmetic (4 rounds x 6 = 24), the $4 supplies, the safety line, and the technical staff line.
- Fields 9 and 10: the family note in English and Spanish, and the sources (the NIST summary checked on the web).
- unitplan.py check: PASS.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-11:1": {"docs/courses/computer-science-grade-11/s01.md": "149eb1222e91ff2b"}} -->
