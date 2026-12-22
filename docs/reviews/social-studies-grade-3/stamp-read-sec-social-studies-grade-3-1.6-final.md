STATUS: PASS
Line: section social-studies-grade-3 1.6

Read in full: docs/courses/social-studies-grade-3/u01-6.md, DEFAULTS.md, all fourteen pieces in courses/social-studies-grade-3/u01-6/ and d019 to d024. Read in part: s01.md (its day 19 to 24 rows, exit rows and error register), the matching rows of days, items, wrongs, handbacks, materials, ledger, key-pages and sources, u02-1/readiness.md, the Southeast list in cards-five-regions.md, and the parts of section 1.3 that these days reuse. LESSON-DAY.md was read in part; ENGINES.md was not opened.

Checked: goals, codes, kinds and minutes agree between the plan, days.csv and the day files. The repairs in field 4 land in the parts named in handbacks.csv. Both teacher keys match items.csv and wrongs.csv. The nineteen error letters A to S each have a move card and one day 24 group. The three readiness cases match u02-1/readiness.md. E22 (5 bars) differs from E8 (4), E7c (2) and the Practice Map (3). Maputo at 25.97 S, 32.58 E (from the sources.csv row; the GeoNames page gave no text to a script today) falls in D2. The two tribal pages were opened today and support P2. The pages were built in a temporary folder; the student page, the day 22 slips and the Source Table were looked at as printed.

Verdict: sound after three fixes. Two exit maps were said to be printed on slips that print an empty box, and the Source Table printed as a paragraph with no table.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| courses/social-studies-grade-3/u01-6/blank-source-table.md:9 | FIRM | Each child is to fill two rows on day 20, but the sheet printed one paragraph describing a table, including a note to staff about the sensitivity read. | Real table with the four sources and room to write; teacher lines moved to teacher_note; heading says day 20. |
| courses/social-studies-grade-3/u01-6/opener.md:51 | FIRM (with d022 and d024) | The opener asks for fresh maps; days 22 and 24 say they are already printed on or beside the slip. The built slip has an empty box. | The opener now says to draw each map in that box, then copy, with a size that fits (half-inch bar, marks 2.5 inches apart) and uncut strips. |
| courses/social-studies-grade-3/u01-6/blank-feedback-cue-sheet.md:10 | SOFT | A teacher's sheet, all teacher directions, filed as a student blank with no teacher_note. | none |
| courses/social-studies-grade-3/u01-6/blank-day23-score-sheet.md:11 | SOFT | Points to look-fors in key-day23.md, which prints answers and wrong answers; the look-fors are on the generated day 23 key. | none |
| courses/social-studies-grade-3/u01-6/cards-exits-19-22.md:14, 30 | SOFT | The Court Pair and Town Exit Pair are given in words, not drawn. They can be answered as printed. | none |
| courses/social-studies-grade-3/u01-6/packet-day23.md:34 | SOFT | The live park page for source 23B no longer shows the text P1 rests on. | none, see For the lead |
| docs/courses/social-studies-grade-3/u01-6.md:169 | SOFT | "Still to make" lists pieces that now exist. | none |

RIPPLE: none in the unit plan or data/plans. The Source Table is now headed for day 20 only, which matches materials.csv (used_days 20).

## For the lower layers
Days 20, 22 and 24 use the fixed pieces; see the days report.

## Fixed and re-checked
Source Table rebuilt and viewed: one page, four rows with writing room. Opener re-read against d022 and d024: they agree. chk.py: 0 failures in all section files.

## For the lead

1. Source 23B (P1 of the day 23 packet). On 2026-12-22 https://www.nps.gov/olym/learn/nature/elwha-ecosystem-restoration.htm (last updated 2026-10-21) loads with only a title and the footer, by fetch and in a browser. The body read on 2026-11-21 is gone, so three P1 lines could not be re-read there: removal began September 17, 2011; Glines Canyon came down in 2014; the park service lists the tribe as a partner. Wikipedia (Elwha Ecosystem Restoration) agrees on September 2011, August 2014, the blocked fish and the tribe as a major partner. The park's dam-removal.htm says September 17, 2011 was the groundbreaking ceremony, with work starting September 15 (Glines Canyon) and September 19 (Elwha). The key asks only for 2011 to 2014, so no answer changes. Suggested, not applied: re-check 23B later or find another park page, and in packet-day23.md:34 change "Removal began on September 17, 2011" to "Removal began in September 2011".
2. Optional: a `figure` for s01-E22 and s01-E24 in items.csv would print the two maps on the slips and save the teacher the drawing.

<!-- read-hashes {"section:social-studies-grade-3:1.6": {"courses/social-studies-grade-3/u01-6/blank-day23-score-sheet.md": "414f0c4911d830de", "courses/social-studies-grade-3/u01-6/blank-feedback-cue-sheet.md": "fb911d10fc68c81c", "courses/social-studies-grade-3/u01-6/blank-question-record.md": "bae92bf3fe71ef04", "courses/social-studies-grade-3/u01-6/blank-source-table.md": "abc5b9a65afa4dd1", "courses/social-studies-grade-3/u01-6/cards-claim-frame.md": "d53330c1c72b8450", "courses/social-studies-grade-3/u01-6/cards-exits-19-22.md": "953b477c1c605ae4", "courses/social-studies-grade-3/u01-6/cards-fountain-square.md": "0e3085682dcec610", "courses/social-studies-grade-3/u01-6/cards-parallel-redo.md": "34a9eeb5196c8787", "courses/social-studies-grade-3/u01-6/cards-retrieval-day22.md": "d9fd108bc1ebea18", "courses/social-studies-grade-3/u01-6/cards-written-moves.md": "dbcdd6682cd742a4", "courses/social-studies-grade-3/u01-6/key-day23.md": "f2aa9a78b67eef58", "courses/social-studies-grade-3/u01-6/key-exits-19-22.md": "56a02fa536d23ef3", "courses/social-studies-grade-3/u01-6/opener.md": "8b16b394fccfb163", "courses/social-studies-grade-3/u01-6/packet-day23.md": "dd696a8afa11b72e", "docs/courses/social-studies-grade-3/u01-6.md": "8ee66fab7ff79ace"}} -->
