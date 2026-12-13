STATUS: PASS
RIPPLE: none

Line read: delta unit:physical-education-grades-k-to-2:7 (final re-check of the fix)

## Findings
| Where | FIRM or SOFT | What | Fix proposed |
|---|---|---|---|
| s07.md section 7, "Short periods" | SOFT | Five jumps one after another in 15 seconds leaves about 3 seconds a child to see both feet together and knees giving. This is workable for single in-place jumps on a pointed cue, but tight next to the 50 seconds the 30-minute day gives. | Optionally add "point to each child in turn". No change required. |
| s07.md item 1 | SOFT | "Puppet" is not introduced elsewhere in the unit, which uses animals and story characters. This was already there before the fix. | Optionally "your animal". |

## Checked
- Item 1 fix: the old prompt "What feeling dance could your puppet do?" supplied the activity (dance) and asked only for a feeling. That made the Partly cases ("Curious" or "a tiptoe dance" alone, error A) meaningless against the prompt. The new prompt, "What move could your puppet do, and what feeling would it show?", asks for both parts. It matches the days.csv day 79 goal ("one activity and one feeling") and SHAPE.S4.2.1 as stated in field 2. It gives away neither part, and the Meets/Partly key and error A still fit. Resolved. It does not test less.
- Short-period fix: "five spaced parallel jumps" could not be watched for two landing features at once, and it disagreed with the full day's "50 seconds for five successive jumps". It now says the jumps come one after another. Resolved.
- 20-minute day minutes: 1 + 2 + six 135-second visits (13.5) + 0.5 notes + 2 + 1 = 20. Per visit: 15 + 50 + 50 + 20 = 135. Unchanged and adds up. The 30-minute day 79 is untouched: 3 + 3 + 18 + 3 + 3 = 30, with 50 + 50 + 50 + 30 = 180 seconds a group.
- No safety text changed (soft surface, floor-level jumps, restricted-jump route).

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:7": {"docs/courses/physical-education-grades-k-to-2/s07.md": "23cefff1d10ce44e"}} -->
