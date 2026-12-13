STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:1

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s01.md:11 | SOFT | The cut drops field 2's pointer to the days 27 to 29 check ("listen to a new information page and make a labeled page"; "each child tells the teacher about a new object"). Nothing above is lost: field 5 (line 57 onward, items for days 28 and 29) and the day list (days 27 to 29) still carry the heard page, the kept page and every child's talk visit, word for word with days.csv. | None needed. |
| docs/courses/english-language-development-grades-k-to-2/s01.md:128 | SOFT | "Partners rehearse their descriptions as they start the drafting block" was cut. It had no minutes of its own. Day 28 still adds to 30 (2+5+4+1+17+1), so the timing is unchanged. The only loss is a cue for what the non-visited children say before drafting. | None needed. |

The line 31 change is a rewording only ("with no earlier handoff"). Its leans, codes and claim are unchanged.

## Fixed and re-checked
none (no FIRM found). Re-added the day timings the cuts touch: day 27 3+20+5+2 = 30; day 28 2+5+4+1+17+1 = 30; day 29 2+17+9+2 = 30. The visit lengths are still stated (day 27: 120 seconds; days 28 and 29: 100 seconds, ten in about 17 minutes, field 5 line 57). Day 30 is unchanged. `python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2`: "PASS docs/courses/english-language-development-grades-k-to-2/s01.md" (u01-1.md also PASS).

## For the layer above
none

## For the layers below
none

## Late leans
- k-si-inform leans on ela:ek-describe-aloud (ELA unit 2, week 8), and k-la-inform leans on ela:ek-sentences (ELA unit 2, week 8). Both are named in changed line 31: (d) it stands as written. The line already says ELA unit 2 teaches these later, and that this unit models the turns and spoken patterns itself, so no day depends on the host lesson.
- Overlap notes k-la-inform on ek-inform and ek-main-topic (ELA unit 1, week 2) are named in changed line 31 as host leans: (d) it stands as written. This is a during-unit overlap, and the plan models topics here.

## Checked / not checked
Checked: all three hunks of the node's diff, in context (fields 2, 3, 5 and 7, and the day list rows 25 to 30), against the days.csv rows for days 27 to 30 (copied in the day list). Checked the owner's end-of-unit talk-task rule: about ten heard on day 27, ten on day 28 and ten on day 29, each up to about two minutes. The talk task is about the new object, not the new page, so the small-group heard part before the check does not apply, and line 57 says so. The parent diff is empty. Not checked: the unchanged lines beyond what the hunks touch, the items' keys (not changed), frame.md and scope-and-sequence.md in full (no parent change).

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:1": {"docs/courses/english-language-development-grades-k-to-2/s01.md": "a8fdee42b77883c4"}} -->
