STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:9

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s09.md:69 | SOFT | The paper key's prose says the examples show "shown" and "not yet", but the table header two lines below says "Not yet seen". | Say "shown" and "not yet seen". |
| s09.md:71, 80, 112, 151 | SOFT | The three-value marking scale differs from the "seen" / "not yet" in days.csv 224 and the frame. | List above. |

Checked and sound: apart from the marking paragraph, the changes are label renames. The marking paragraph keeps its times: 30 sheets at 90 seconds each is 45 minutes. Day 226 adds up to 3 + 4 x 5 + 5 + 2 = 30.

## Fixed and re-checked
none (no FIRM)

## For the layer above
- The marking scale wording, as noted on unit 6.

## For the layers below
none

## Checked / not checked
Checked: every changed hunk (lines 69, 71, 80, 112, 151) against days.csv 224 to 226 and frame.md. Not checked: unchanged sections. The parent diff was empty.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:9": {"docs/courses/english-language-development-grades-k-to-2/s09.md": "c9a73c0190f38f4c"}} -->
