STATUS: PASS
Line: section social-studies-grade-5 4.4 (trusted final read)

Read cold: docs/courses/social-studies-grade-5/u04-4.md in full and every non-day piece in courses/social-studies-grade-5/u04-4/ (assessment, assessment-directions, held-exits, next-readiness, opener, practice-56 and 57, recording, retry, teaching-sources; assessment-print.html and assessment-map.svg labels checked), against s04.md, days.csv 56 to 59, items.csv s04 rows and the read brief. Assessment stems match Q1a to Q7e; timing 36 + 4 and day 59 5/20/5/10 match; map dots A to D lie in the right order and distances at the 100 km scale; facts right (Dartmouth petition 1780, Adams letter March 31 1776, Onondaga 1779 destruction from Onondaga Lake, fetched). Day files 56 to 59 do not exist yet (known). As found, it overrode s04's 1/0 scoring and 45-minute marking, quoted retry asks off the data, and two exit captions gave away scored components; all fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/u04-4.md:22 | FIRM | contradicts layer above | "replacing s04's points" with a three-level scale; s04 fields 5 and 7 record each component 1 or 0 | Daily scale kept; day 58 records each component 1 or 0, as s04 field 7 says (done) |
| docs/courses/social-studies-grade-5/u04-4.md:120 | FIRM | contradicts layer above | Marking 120 minutes and one scale; s04 field 7 says 45 minutes and 0/1 | "45 minutes for thirty (s04 field 7), untested; E57 feedback is extra. Each component 1 or 0; no totals." (done) |
| courses/social-studies-grade-5/u04-4/opener.md:16 | FIRM | contradicts layer above | 120-minute marking | "45 minutes for thirty (unit plan), untested, plus E57 feedback. Record day 58 components 1 or 0." (done) |
| courses/social-studies-grade-5/u04-4/opener.md:20 | FIRM | contradicts days.csv | "Only day 54 has an additional covered Exit box" | Same corrected line as 4.1 to 4.3 (done) |
| courses/social-studies-grade-5/u04-4/assessment-directions.md:21 | FIRM | contradicts layer above | "single record scale" for day 58 | "Record each component 1 or 0 (unit plan); never total." (done) |
| courses/social-studies-grade-5/u04-4/held-exits.md:20 (and exit-56.html) | FIRM | caption gives answer away | Caption prints "this timeline is not a contemporary eyewitness account", X56b's scored "Nation account and scope" judgment | Cut that clause; maker and date ("present timeline about 1779") stay (done in both) |
| courses/social-studies-grade-5/u04-4/held-exits.md:42 (and exit-57.html) | FIRM | caption gives answer away | "Her letter comes before July independence" prints X57's scored "March before July" component, which s04 E57 asks children to explain | Cut the sentence; both dates stay (done in both) |
| docs/courses/social-studies-grade-5/u04-4.md:30, 34 | FIRM | copy of data | R59-1 to 8 and R59-next asks and keys quoted in words that differ from items.csv (e.g. "this law" vs "this rule") | Replaced with items.csv stems and answers word for word (done) |
| courses/social-studies-grade-5/u04-4/assessment.md:88 | SOFT | layout | Q7a has no answer line of its own in the .md (assessment-print.html has one) | Add a line after Q7a |
| courses/social-studies-grade-5/u04-4/assessment-print.html | SOFT | caption | Q2a says "M's four dots" but the map carries no "M" label | Caption the map "M" |
| courses/social-studies-grade-5/u04-4/assessment.md:20 | SOFT | browser check | P prints the Bay of Quinte alliance as fact while it waits on a browser check (teacher records not yet seen) | Keep until confirmed; lead opens the page |
| docs/courses/social-studies-grade-5/u04-4.md:106 | SOFT | layer conflict | Day 57 claim uses Onondaga 1778; s04 closing claim names 1779. Follows items.csv P56/P57 (listed above) | none in section |
| docs/courses/social-studies-grade-5/u04-4.md:22 | SOFT | owner | Owns Q7 comparison/claim parts that s04's placeholder column lists as 4.1 | Fix the column above |

Counts: 8 FIRM, 5 SOFT.

Items whose printed task or key changed: s04-X56a and s04-X56b (shared E56 stimulus), s04-X57 (E57 stimulus). Stems and keys unchanged.
For the layer above: (1) s04 "Closing claim, day 57" names the Onondaga 1779 account; items.csv P56/P57 use the 1778 entry and hold 1779 for E56; pick one. (2) s04 field 7 marking 45 minutes for about 20 components and a paragraph per paper is likely short; trial or raise to 120. (3) s04 field 5 Owner column: Q7 comparison/claim/unit question/argument rows should read 4.4.
For the layers below: day files 56 to 59 missing; assessment.md and assessment-print.html must stay in step.

Checked:
- Plan exits, assessment, retries and readiness against items.csv; parts against days.csv
- Assessment packet panels, map labels and scale, 350-word limit, timing
- Sensitivity: no slurs or racial labels, no identity representation, qualified judgments accepted
- Facts listed above
Not checked: day files.

The read found 8 FIRM. Fixed and re-checked:
1. u04-4.md:22 scoring aligned to s04.
2. u04-4.md:120 marking minutes and scale aligned to s04.
3. opener.md:16 marking minutes aligned.
4. opener.md:20 Exit box line aligned to days.csv.
5. assessment-directions.md:21 scale aligned.
6. held-exits.md and exit-56.html: eyewitness clause cut.
7. held-exits.md and exit-57.html: chronology sentence cut.
8. u04-4.md:30, 34 R59 copies now match items.csv.
Checks: unitplan.py PASS for u04-4.md; plan.py lines for days 56, 58, 59 are baseline only; printday.py and keypages.py clean; gate.py 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:4.4": {"courses/social-studies-grade-5/u04-4/assessment-directions.md": "ad45d50b7528d79a", "courses/social-studies-grade-5/u04-4/assessment.md": "dae84a5782708da5", "courses/social-studies-grade-5/u04-4/held-exits.md": "64b877a93ac7c371", "courses/social-studies-grade-5/u04-4/next-readiness.md": "007f3841a176be26", "courses/social-studies-grade-5/u04-4/opener.md": "46cb0d1c088d900e", "courses/social-studies-grade-5/u04-4/practice-56.md": "465c64dfd1d1e093", "courses/social-studies-grade-5/u04-4/practice-57.md": "2e62105e56dbac74", "courses/social-studies-grade-5/u04-4/recording.md": "79f031fa8b534702", "courses/social-studies-grade-5/u04-4/retry.md": "b9e628fb4b6d05f1", "courses/social-studies-grade-5/u04-4/teaching-sources.md": "35d82d7cdba82492", "docs/courses/social-studies-grade-5/u04-4.md": "17e59bedfaa687ee"}} -->
