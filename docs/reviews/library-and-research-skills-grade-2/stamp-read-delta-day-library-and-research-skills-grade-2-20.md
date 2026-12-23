STATUS: PASS
Line: delta day:library-and-research-skills-grade-2:20
RIPPLE: yes (small: the section plan and one materials row do not yet name day 21; no other day page needs a change)

The changed line is right. Slips are marked after class, so they cannot go home on day 20, and day 21 now hands them back. The day 21 Warm-up opens with "Hand back day 20's exit tickets, folded, to go home." The two pages agree on who returns the slips, when, and that they are folded. Dropping "only" from "Keep only the class mat" is also right, because the slips are now kept overnight too. No line says outright that the slips go home on day 20. Three lines are loose enough to be read that way, and they are listed as SOFT.

| Where (file:line) | FIRM or SOFT | Finding | Exact fix |
|---|---|---|---|
| docs/courses/library-and-research-skills-grade-2/u03-1.md:215 | SOFT | The plan says "After class mark each retry, give private feedback and send all marked papers home." It names no day, and the next lines say only the class mat and cycle pass to unit 4. | Change "give private feedback and send all marked papers home." to "and give private feedback. Day 21 returns the slips, folded to go home." |
| courses/library-and-research-skills-grade-2/u03-1/d020.md:16 (same words in the plan, u03-1.md:209) | SOFT | "one assigned retry slip and one family note to take home" can be read as both going home today. Only the note does. | d020.md: "one assigned retry slip, and one family note to take home today." Plan: "one assigned fresh slip, and one family note to take home that day, two sheets." |
| data/plans/library-and-research-skills-grade-2/materials.csv:89 | SOFT | Retry slips show used_days "20" and no return day. The stars slip, flag slip and caretaker slip rows all name theirs. | used_days "20 21"; note "One assigned slip only. Return on day 21." |

Counts: 0 FIRM, 3 SOFT.

For the layer above: the plan fixes at u03-1.md:215 and :209. The unit 4 plan, u04-1.md:16, says "Day 20 leaves only the anonymous u03-1 class mat and cycle." That is about teaching materials and can stand.

For the lower layers: the materials.csv:89 row. handbacks.csv has no row for the day 20 slips. That is not a fault, since they go home with no repair attached.

Checked:
- The line: d020.md:101 on disk matches the "+" side of the diff.
- The hand-back: u04-1/d021.md:35, first line of the 3 minute Warm-up.
- d020.md:72, "Send home the marked work, the old mats and the family note," means the returned work from days 17 to 19 and does not clash. The slips are collected in the sentence before.
- Searched for home wording: d020.md and the rest of u03-1, the u04-1 opener, record and d021, both section plans, s03.md, s04.md, and the materials and handbacks rows.
- Marking: 30 slips at 20 seconds is 10 minutes, equal to mark_min 10.
- Teacher page: 599 words, cap 600. Day 21 is 600.
- Day check and new day gates on d020.md: no failures. One note, that "strips" is not named in materials; this change did not cause it.
- Exit questions: the change touches no exit, slip, key or cue, and the slips come back after the exit is done. The taught and not-copyable checks do not apply.

| Exit | Touched by this change | Taught | Not copyable |
|---|---|---|---|
| s03-X20a to s03-X20h | no | not re-judged | not re-judged |

<!-- read-kind delta -->
<!-- read-hashes {"day:library-and-research-skills-grade-2:20": {"courses/library-and-research-skills-grade-2/u03-1/d020.md": "3b6825425ebd46f4"}} -->
