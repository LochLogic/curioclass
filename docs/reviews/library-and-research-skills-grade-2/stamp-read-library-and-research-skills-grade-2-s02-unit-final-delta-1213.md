STATUS: PASS
RIPPLE: yes: u02-1.md (book table: "Rock Colors, Ren Yu, 550 YU") and its ledger row (data/plans/library-and-research-skills-grade-2/ledger.csv:187, "Ren Yu ... Use YU on the label") need the new byline Ren Yun and the matching three-letter call label (550 YUN)

Line read: delta unit:library-and-research-skills-grade-2:2

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/library-and-research-skills-grade-2/s02.md:106 | SOFT (lower-layer disagreement) | The byline changed from Ren Yu to Ren Yun. The section plan's catalog table and the ledger still say Ren Yu with call label 550 YU. The other labels use three letters of the surname (VAL, MOS, CHE ...), so Yun gives YUN. | List for the section: change it to Ren Yun, 550 YUN, in u02-1.md and the ledger row. |
| s02.md:17 | SOFT | "u01-1" here means grade 2's own section 1.1. Unit 1's plan uses "Grade 1 u01-1" for the grade 1 section, so the bare id is ambiguous. | Proposed: "Retrieve unit 1's source choice (section 1.1)". |

## Fixed and re-checked
none (no FIRM found)

## For the layer above
none

## For the layers below
- u02-1.md line 55 and ledger.csv row 187: change the byline to Ren Yun and the call label to 550 YUN, so they match s02.md.

## Checked / not checked
Checked: the Where it sits paragraph against frame.md's grade 1 table and the days.csv retrieves for days 8 and 9. g1-find-in-a-book and g1-device-stop-rule are on day 8 and g1-author-and-title is on day 9; these match "days 8 and 9". The byline change was checked against s02.md (one mention only), u02-1.md and the ledger. Not checked: unchanged sections.

<!-- read-kind delta -->

<!-- read-hashes {"unit:library-and-research-skills-grade-2:2": {"docs/courses/library-and-research-skills-grade-2/s02.md": "beaaf23b4cb04b58"}} -->
