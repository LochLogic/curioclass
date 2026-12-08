STATUS: PASS
Line: section social-studies-grade-4 7.6 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-4/u07-6.md in full and all fourteen pieces in courses/social-studies-grade-4/u07-6/ (cards-158, cards-160, closing-display, end-packet, end-response, evidence-sheet, exit-158-records, exit-masters, opener, reflection, repair-cards, retry-cards, source-key, teacher-key), judged against s07.md, the days.csv rows 158 to 160, and the items.csv and wrongs.csv rows for X158a/b, P158, every 159 sitting item, R160-G/P/A/C/H and the K/F items. These agree with the unit plan: the day 158, 159 and 160 minutes (40 each; the sitting adds to 35), the A1 and A1-argument ownership, the canonical MW4, SW1, WE1 and WE6 selections, the J Christchurch case, the LN retry and the sensitivity controls. The strip, H, S, P and J text in end-packet matches s07. I checked the source-key facts: Sequoyah 1821, Bethune 1904, Castillo 1672, Abbott 1905, Boley 1903, Makah Museum 1979, Allensworth 1908, Delta levees 1860 to 1880, Itliong 1965, the WE6 federation in 1955, and the Lummi Indian Business Council as the elected governing body. Two FIRMs were found. The plan's day 159 prototype M lines contradicted s07's M diagram and the M1 key, and the end-packet. Three R160 stems quoted in the plan did not match items.csv word for word. Both are fixed. The verdict as found was FAIL. After the fixes it is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u07-6.md:104 (and :122, :70) | FIRM | contradicts layer above and its own piece | The prototype the plan orders as "the complete combined source/response text" read "M1850: riverboats/grain/books. M2020: river/rail/grain/newspapers; relatives attract arrivals". In s07, the M1 key and end-packet, the rail newspaper is in 1850 and produce and language teachers are in 2020. A child answering from the prototype would be marked against a key the text does not support. | Line 104 now reads "M1850: families to river towns; grain downstream; newspapers by rail. M2020: arrivals join relatives; produce to markets; language teachers travel." The line 122 audit now matches. The word count on line 70 went from 318 to 331, still under the 350 cap. (done) |
| docs/courses/social-studies-grade-4/u07-6.md:124, :128 | FIRM | copy of data not word for word | The R160-P, R160-A and R160-H stems quoted in the plan differed from items.csv ("Later, heat records...", "this policy developed and later changed", "smoky weather", "Make a claim and explain support", "repaired the roof ... requested by staff"). | Replaced with the items.csv stems word for word. (done) |
| courses/social-studies-grade-4/u07-6/end-response.md:57 | SOFT | response space | C5 has 7 lines for 7 group cells plus the C5-compare; "Other responses" has 18 unlabeled lines for H1 to A2b (about 13 responses, including the 7-minute A1 paragraph). | Add one C5 line and label or lengthen the Other responses area at the paper trial (the plan already asks for one). |
| courses/social-studies-grade-4/u07-6/teacher-key.md:128 | SOFT | key error letter (built) | M1's wrong "Only weather moves people; no ideas move" is tagged N. The error is D (land alone). This is 7.2's item printed on this page. | wrongs.csv s07-M1: N to D (For the layer above). |
| courses/social-studies-grade-4/u07-6/teacher-key.md:169 | SOFT | key note (built) | R160-H's wrong-answer note says the covers "protected exposed plants". The answer says the record does not establish the outcome. | wrongs.csv s07-R160-H note: "could protect". |
| courses/social-studies-grade-4/u07-6/retry-cards.md:37 | SOFT | answer shown | The line "LN source: the Lummi Nation's own council page" prints the "Name the source" half of R160-C's key. It is unscored-style retry sourcing. | Print the label as "LN" with its maker only, or drop "Name the source" from the item row. |
| courses/social-studies-grade-4/u07-6/source-key.md:103 | SOFT | fact to check | MW3 says the Chellberg family "moved in 1869 and owned farm by 1874". Other National Park Service accounts date their arrival in Indiana to 1863 and the farm purchase to 1869. The child packet carries no date. | Source to check: reopen the Chellberg transcript and correct the dates. |
| docs/courses/social-studies-grade-4/u07-6.md:187 | SOFT | timing (aligned up) | 25 group cells in 12 minutes and H1 to H4 at 1 minute each are tight for grade 4 handwriting. The allocation is s07's, and the plan already marks it unproved until a paper trial. | None in the section. A paper trial is required before use. |

Counts: 2 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: days.csv day 159: codes and shows omit D1.1.3-5 and s07-A2a/A2b, although s07 field 5 places A2 on 159 (the plan notes "despite its absence from the copied list"); add them. wrongs.csv s07-M1: N to D. wrongs.csv s07-R160-H note: "could protect exposed plants".
For the layers below: none

Checked:
- Days 158 to 160 against days.csv and s07: kinds, codes, minutes, the 159 item minutes (35), the 160 groups (4 x 5) and the retry and reflection.
- E158a/b and P158 against the unit plan and items: separate criteria, no claim written in practice, L/V held back.
- End-packet against s07 strips C, H, M, S, P and J.
- Source-key facts, spot-checked.
- R160 retries are fresh and unused, and LN is held back.
- Native nations present, forced labor named, no disclosure, no reenactment.
- The response sheet has space for each item.
- unitplan.py, plan.py, printday.py, keypages.py and gate.py.

Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u07-6.md lines 104, 122 and 70: the prototype M text and its audit now match s07, the M1 key and end-packet; the word count is restated as 331.
2. u07-6.md lines 124 and 128: the R160-P, R160-A and R160-H quoted stems now match items.csv word for word.

Checks: unitplan.py PASS for u07-6.md; plan.py prints no lines for u07-6.md; printday.py and keypages.py show no FAIL; gate.py has 0 new failing lines and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:7.6": {"courses/social-studies-grade-4/u07-6/cards-158.md": "43238fc0147444b9", "courses/social-studies-grade-4/u07-6/cards-160.md": "84328777296e8adc", "courses/social-studies-grade-4/u07-6/closing-display.md": "20b1a35d0cd681f7", "courses/social-studies-grade-4/u07-6/end-packet.md": "7d4341c8a00f77c3", "courses/social-studies-grade-4/u07-6/end-response.md": "a4be26d59a16f46c", "courses/social-studies-grade-4/u07-6/evidence-sheet.md": "1d622aa08e177aa4", "courses/social-studies-grade-4/u07-6/exit-158-records.md": "59644e9153d53222", "courses/social-studies-grade-4/u07-6/exit-masters.md": "e4754d3f9da6a056", "courses/social-studies-grade-4/u07-6/opener.md": "1e54bb751798c91f", "courses/social-studies-grade-4/u07-6/reflection.md": "1942222a5a4aacd5", "courses/social-studies-grade-4/u07-6/repair-cards.md": "1c796fb2dcd400c7", "courses/social-studies-grade-4/u07-6/retry-cards.md": "ee0db606b49366de", "courses/social-studies-grade-4/u07-6/source-key.md": "ea389af046eeece2", "courses/social-studies-grade-4/u07-6/teacher-key.md": "66d9547c7e2be264", "docs/courses/social-studies-grade-4/u07-6.md": "47da24af18895b42"}} -->
