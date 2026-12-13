STATUS: FAIL
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:9

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s09.md:69 | FIRM | Changed lead-in said the examples show "shown" and "not yet", while the table it introduces (line 71) and every other scale line in the file now say "Not yet seen": the changed line contradicted the same file. | Made: "not yet" changed to "not yet seen". |
| docs/courses/english-language-development-grades-k-to-2/s09.md:151 | SOFT | "Leave unobserved cells blank" sits at the end of the paragraph, after the respond-day routine. | Proposed: move it next to the recording sentence. |

Timings re-added: marking 30 x 90 s = 45 min; day 226 = 3 + 4x5 + 5 + 2 = 30.

## Fixed and re-checked
- s09.md:69: lead-in now reads "show “shown” and “not yet seen.”". Re-checked: matches the column headers at lines 71, 80 and 112 and the scale at line 151; no other text changed; day-list rows copied from days.csv untouched.

## For the layer above
- days.csv notes on the check days still name the sheet scale "seen" or "not yet", copied verbatim in the plan's day list; the plan prose now uses "shown", "shown with help" or "not yet seen" (with "not yet seen" mapping to the respond day's "not yet" cells). Not a contradiction of substance, but the days.csv wording could be brought into line if the three-level scale is the course's choice.

## For the layers below
none

## Checked / not checked
Checked: all changed hunks of s09.md in context (section 5 keys, goal-map header, section 7), days.csv rows 224 to 226; parent diff empty. Not checked: unchanged sections.


(Filed as FAIL on the text it read: the FIRMs above were found there; the fixed text is filed next as a fix pass.)

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:9": {"docs/courses/english-language-development-grades-k-to-2/s09.md": "c9a73c0190f38f4c"}} -->
