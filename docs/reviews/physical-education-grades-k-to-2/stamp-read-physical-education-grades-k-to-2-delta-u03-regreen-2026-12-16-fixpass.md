STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:3
RIPPLE: none

There are two kinds of change. (1) The marking words switch to the DEFAULTS.md scale in the Marking paragraph, the day 34 line and the day 32 and 33 day-list rows. (2) Earlier lane edits:
- the balloon is cloth-covered, with a latex-free fallback (Carried, Day 26 safety);
- knowledge item 3 now asks its two parts separately and accepts signed or mimed reasons;
- the day 32 and 33 focus is re-timed with a separate 15-second position watch, a 30-second simultaneous reason slot, 90-second reserves and a speech-only arrangement;
- the rebound-ball requirement now says to reserve the lane and ball before day 26, or to reschedule those sessions intact.

The focus timing adds up and safety matches the frame. Verdict: no hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s03.md:43 / s03.md:52 | SOFT | Item 3 says "ask each child privately", but the allocation has all five show ready hands at once and give signed reasons behind screens. This is private in effect, but the wording differs. | In item 3, "ask the group, each child answering privately". |
| s03.md:52 | SOFT | The paragraph is very dense. "Use the initial 30 seconds for private preparation" only adds up if it means the in-group 30-second reason slot, not the reserve. | Name it as "the group's 30-second reason slot". |
| s03.md:96 | SOFT | "If either is missing, reschedule the affected sessions intact" gives no path if a rebound ball never arrives. The old pending-mark fallback is gone. | Add "if none can be had, leave the bounced catch mark open". |
| s03.md:52 | SOFT | "held below peer sightlines" is unclear to a teacher. | "held low, out of other children's view". |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Focus 16 min = 960 s. Per group: roll 30 + collect 30 + three tosses 75 + ready-hands watch 15 + reasons 30 = 180 s, which matches "three minutes per group". Three groups take 540 s, plus 150 s for directions and changes and 270 s of reserves (3 x 90), giving 960 s.
- Speech-only option: 30-second reason slot used for preparation, then in the 90-second reserve 15 + 5 x 12 + 15 = 90 s. Closure (2 min) holds 90 s for two more individual turns. One adult hears one child at a time.
- The balloon is cloth-covered only and never bare, with a latex check and a latex-free soft ball. This matches the frame's unit 3 safety cell and the days.csv safety notes.
- Ready hands and their job were taught on day 26 (model why hands get ready early) and practiced to day 31 before item 3.
- The Marking line agrees with DEFAULTS.md and frame.md line 68. The day list for days 24 to 34 matches days.csv.
Fixed and re-checked: none. unitplan.py check: PASS (s03.md not edited).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:3": {"docs/courses/physical-education-grades-k-to-2/s03.md": "fe37320fe02071c4"}} -->
<!-- read-kind delta -->
