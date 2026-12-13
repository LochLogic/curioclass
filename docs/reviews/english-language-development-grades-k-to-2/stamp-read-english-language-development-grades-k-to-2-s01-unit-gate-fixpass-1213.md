STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:1 (fix pass: unitplan.py gate)

## Changes made
1634 to 1589 words outside fields 4-6 and the day list.
- Field 2, Inform paragraph: cut two sentences restating the end assessment (days 28-29 listening and labeled page; days 27-29 telling), which field 5 holds.
- Field 3: joined "Kindergarten starts both rows. There is no earlier handoff." into one sentence.
- Field 7, day 28 timing: cut the remark "Partners rehearse their descriptions as they start the drafting block." (minute budget unchanged).

## Checked (unitplan.py result; nothing required lost)
`python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2`: s01.md PASS. 1589 words, under the 1600 cap. No item, key, id, code, day number, minute, day-list row, or safety, access or privacy line changed. The assessment content that was cut stays in field 5; the code table still names T and W evidence.

## Late leans

None of the flagged late leans fall in the changed lines.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:1": {"docs/courses/english-language-development-grades-k-to-2/s01.md": "a8fdee42b77883c4"}} -->
