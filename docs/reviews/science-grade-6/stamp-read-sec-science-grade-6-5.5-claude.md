STATUS: PASS
Line: section science-grade-6 5.5

Read in full: docs/courses/science-grade-6/u05-5.md and all 16 pieces in courses/science-grade-6/u05-5/ (opener, local0 to local4, lake, case-133, case-134, case-135, alternate, valley, update, audit, options, response, score), against s05.md (fields 5, 6, 9), the days.csv rows 133 to 135, items.csv, wrongs.csv, errors.csv, handbacks.csv, ENGINES.md and DEFAULTS.md. Item stems and keys in the plan match items.csv word for word. Item 1 components (6, 6, 4, 2) match score.md and the s05 look-fors. Item 2 has 8 components. Days, minutes and kinds match days.csv (133: 5, 5, 10, 10, 5, 15; 134: 5, 4, 6, 15, 5, 15; 135: 12, 8, 8, 4, 3, 5, 5, 5). Piece arithmetic checks out: Port Alder A is 7+3+2=12 and B is 7+3+1+2=13; Reed Bay options 8+1=9; Marsh End 1+4=5 within 6; histograms 6+4+2=12. No child page prints a key. Verdict: no FIRM found beyond the observation-record gap named by the lead, which is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-5.md, day 133 "Tools: ... Evidence:" line | FIRM | other (layers align up) | Day 133 is assess=observe, but the plan named only "E133 and unscored Item 2 draft" with no statement of what record is kept or scored later. | Line now reads: "Evidence: E133 (shown or not yet on Evidence of learning) and the unscored Item 2 draft, held for the scored 134 revision." |
| u05-5.md, day 134 "Tools: ... Evidence:" line | FIRM | other (layers align up) | Day 134 is observe with ~MS-ETS1-1 and ~MS-ETS1-2, and s05 line 64 has a formative observation row with three look-fors. The plan named the record but not its look-fors. | Line now adds: "after class, note per portfolio whether criteria are measurable, constraints include people and environment, and each option meets the same criteria; no points." |
| u05-5.md section 4, row J | SOFT (fixed) | other | The wrong example "Daytime notices cover everyone at night" differed from wrongs.csv s05-X134 ("Day staff cover everyone at night") and the if_many from errors.csv J. | Row now reads "Day staff cover everyone at night." and "Day 135 corrections, five minutes comparing service hours with the need." |
| local0 to local4 | SOFT | content | The real archive counts and IDs (59, 16, 42, 10, 7 reports; IDs) are not in any CSV here, so I could not check them. The plan says the data job settles them. | None here. Lead to confirm against the government pages. |

Counts: 2 FIRM (both fixed), 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none required. Optional: the days.csv row for 133 is observe, but s05 field 5 has no day 133 row (134 has one). The plan now names E133 and the Item 2 draft as day 133's record. If the lead wants a 133 row in s05, it belongs there.
For the layer above: Same point, optional: s05 field 5 could add a one-line observation row for day 133 (E133 recorded shown or not yet; Item 2 draft held for the scored 134 revision). unitplan.py passes without it, because the codes appear in other item rows.
For the layers below: none open. The day pages were given the matching record lines (see days report).
Checked / not checked:
- Checked: plan against s05, days.csv, items.csv, wrongs.csv, handbacks.csv, score.md; all pieces for content, safety, giveaways, arithmetic; plan word cap; error letters A to H and J.
- Not checked: real archive IDs and counts in the regional sheets (local0 to local4); art.
The read found 2 FIRM. Fixed and re-checked:
1. Day 133 Evidence line in u05-5.md now names the observation record.
2. Day 134 Evidence line in u05-5.md now carries the three formative look-fors for the engineering starts.
Checks after fixes: clean (unitplan PASS u05-5; daycheck 0 FAIL; dayshape no lines for 133 to 135).

<!-- read-hashes {"section:science-grade-6:5.5": {"courses/science-grade-6/u05-5/alternate.md": "e3ea290dd70bf65d", "courses/science-grade-6/u05-5/audit.md": "ce2b5bfa1ed7811b", "courses/science-grade-6/u05-5/case-133.md": "2fbbc598d9b7205c", "courses/science-grade-6/u05-5/case-134.md": "6ac719a85109e9bf", "courses/science-grade-6/u05-5/case-135.md": "38bccb1cc634b73b", "courses/science-grade-6/u05-5/lake.md": "10a7781bcfc83784", "courses/science-grade-6/u05-5/local0.md": "72a63e8d9ce5d842", "courses/science-grade-6/u05-5/local1.md": "70e70b5ecdb92227", "courses/science-grade-6/u05-5/local2.md": "dd72feb60827f0f2", "courses/science-grade-6/u05-5/local3.md": "52a71637a8bc6508", "courses/science-grade-6/u05-5/local4.md": "c0ad214a916c919f", "courses/science-grade-6/u05-5/opener.md": "633e71dfaa294de9", "courses/science-grade-6/u05-5/options.md": "78dba1e6a4d34531", "courses/science-grade-6/u05-5/response.md": "6286d18e630fef92", "courses/science-grade-6/u05-5/score.md": "f8896e63bfbfd043", "courses/science-grade-6/u05-5/update.md": "723bf1883c278002", "courses/science-grade-6/u05-5/valley.md": "5b21f6544eaf2e7c", "docs/courses/science-grade-6/u05-5.md": "1d9f4b3bcd8f685a"}} -->
