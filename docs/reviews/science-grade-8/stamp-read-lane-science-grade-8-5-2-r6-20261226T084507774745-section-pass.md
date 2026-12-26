STATUS: PASS
Line: section science-grade-8 5.2

I read the complete section plan, all 13 non-day pieces, the complete unit plan, the relevant course rules and ledger rows, and the six teaching days. Section 5.2 is ready for Claude's final read. The progression from parental chromosomes to whole cells, protein function and trait effects supports M1 and M2 without rehearsing their assessment cases. The investigation run protects enough independent work, and the error repairs have identifiable slots. I found three SOFT issues and no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/science-grade-8/u05-2.md:167,233` | SOFT | other | The plan still tells the data writer to confirm the later muscle measurements and lists completed materials as outstanding. Source rows 111A, 112A and 114A now exist, and the measurements check out. | Replace the conditional instruction at 167 with a direction to use the later measurements separately from the live scans. Update field 11 to identify the existing masters and the three checked source rows. |
| `courses/science-grade-8/u05-2/opener.md:8-20` | SOFT | content | The opener lists the sequence and materials in brief but leaves most of the adult explanation of the model to the individual days. `LESSON-DAY.md:32-34` calls for that explanation and the reason for choosing the model in the opener. | Add a short paragraph explaining why one representative chromosome pair suffices, why inherited instructions remain in the nucleus, and why separate information and matter arrows are necessary. Add the six-table supply quantities from the day headers. |
| `docs/courses/science-grade-8/u05-2.md:70` | SOFT | other | The print allowance deserves reconciliation. Six double-sided pages and six half slips for 30 students cost 6 × (60 + 15) = 450 impressions. The listed pair and table masters add 15 + 12 + 6 + 12 + 15 = 60. That is 510 impressions before catch-up materials, against 930 estimated for all 27 unit days. The scope explicitly describes these as estimates, so this does not establish an impossible supply limit. | Record the section's 510-impression full-print estimate. Identify which masters can be reused or displayed and have the lead reconcile the remaining unit allowance against actual print requirements. |

Counts: 0 FIRM, 3 SOFT

Data fixes for the lead: none

For the layer above: none. The full-print estimate warrants a cost review when the remaining sections are available. No change to the unit's teaching requirements is needed.

For the layers below: Four SOFT day findings on days 111, 112, 114 and 115, detailed below. Day 117's writer must carry the X116 return, sibling questions, error C repair and absence example.

Checked / not checked:

- Read `lessons.txt` first, the specified engine and lesson rules, section-plan fields and rules, course defaults, relevant frame and scope provisions, and the two governing AGENTS.md bullets.
- Checked all six `days.csv` rows, 33 practice items, six exits, associated wrong answers, standards parts, error register, handbacks, materials, source assignments, relevant ledger entries and hard-to-see rows.
- Both requested `dayshape.py` reports completed. No finding names section 5.2 or days 111-116. The reported exceptions concern days 99-102.
- `lesson.py check` stopped because the read-only sandbox has no usable temporary directory. Its non-print day and piece checks ran separately with no failures. `frame.py check science-grade-8` and `kit21.py check science-grade-8` both returned zero failures.
- Verified the cattle data against [Short et al., 2002, Table 2](https://www.ars.usda.gov/ARSUserFiles/30300500/Publications/JAS%202002%2080%201-11.pdf#page=5). The earlier live measurements are 59.9, 67.4 and 84.0 square centimeters. The later measurements are 74.3, 86.4 and 109, correctly rounded on the strip. The heifer difficult-birth percentages are 12.9, 43.1 and 49.6.
- Verified chromosome copying against [National Library of Medicine, How do cells divide?](https://medlineplus.gov/genetics/understanding/howgeneswork/cellsdivide/) and the normal limiting function of myostatin against [National Library of Medicine, MSTN gene](https://medlineplus.gov/genetics/gene/mstn/).
- Checked the base lesson allocations and credits against `source-map.csv`. I did not independently inspect the base teacher edition. The anticipated misconception frequencies remain from memory, as the unit and section acknowledge. Timing feasibility is a desk estimate, without classroom trials.
- Inspected the supplied SVG content, labels, pathways and family combinations for factual agreement. Printed pagination and rendered appearance were not checked.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-8:5.2": {"courses/science-grade-8/u05-2/atoms-114.md": "3af5e0b9e598d601", "courses/science-grade-8/u05-2/catch-up.md": "1be4ca6906c1e48c", "courses/science-grade-8/u05-2/cells-112.md": "c73960a2ed40d42c", "courses/science-grade-8/u05-2/effects-115.md": "0b0b951f6b6a5864", "courses/science-grade-8/u05-2/exchange-113.md": "843d880ce1f7c42a", "courses/science-grade-8/u05-2/exit-111.md": "b80e8deef3296b55", "courses/science-grade-8/u05-2/exit-112.md": "f2863b55187b0371", "courses/science-grade-8/u05-2/exit-113.md": "5dc15bc270cce076", "courses/science-grade-8/u05-2/families-111.md": "caf2a28763f0f46f", "courses/science-grade-8/u05-2/mats-112.md": "416c1889d3c563ae", "courses/science-grade-8/u05-2/mechanism-114.md": "549b1e1ac4dcc676", "courses/science-grade-8/u05-2/opener.md": "c9c1ace73bedb2c9", "courses/science-grade-8/u05-2/parts-112.md": "6507c6b83c93f2e8", "docs/courses/science-grade-8/u05-2.md": "a9b97c372e39f10e"}} -->
