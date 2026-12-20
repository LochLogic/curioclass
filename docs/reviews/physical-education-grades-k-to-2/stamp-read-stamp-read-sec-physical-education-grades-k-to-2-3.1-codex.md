STATUS: FAIL
RIPPLE: yes (days 28 and 31, including the roll evidence carried to days 32 and 33)

# Independent read of section 3.1, Roll and catch

Physical Education, grades K to 2. Kindergarten, days 24 to 34.

## FIRM faults

1. **A receiver's mistake can invalidate the sender's evidence.** `docs/courses/physical-education-grades-k-to-2/u03-1.md`, lines 21, 23, 57, 69 and 216.

   E28 and E31a require the receiver to gather the roll. Neither specifies what happens when a correctly aimed, reachable roll slips through the receiver's hands. The general replacement rule covers unreachable feeds. `items.csv`, lines 80 and 89, explicitly requires replacing receiver errors. The omission matters because E31a contributes to assessment item 1.

   **Exact fix.** Add to both E28 and E31a, “If the receiver misses a reachable roll or moves unnecessarily, repeat the turn without coaching the sender. Do not assign the sender an error for the receiver's mistake.” Allow replacement turns within day 31's change allowance. Leave unresolved observations pending.

2. **The placement template names the wrong shape.** `courses/physical-education-grades-k-to-2/u03-1/marks.md`, lines 10 and 12.

   The instruction asks the adult to trace a square. The SVG outline measures 158 by 112 units. There is no square to trace.

   **Exact fix.** Replace line 10 with “Trace the rectangle on a nonslip surface. Keep paper off the floor.”

## SOFT notes

- **Day 24 scoring.** `u03-1.md`, lines 39 to 41. Explicitly exempt E24 from error J. `items.csv`, line 75, sets no minimum distance. A low roll directed toward the strip can stop short and still qualify.
- **Day 27 spacing.** Lines 53 to 55, 120 and 168. Specify that the teacher stays fixed while the receiving mark moves slightly for E27. This would distinguish the changed distance from the usual one-step practice feed.
- **Day 30 workload.** Lines 203 and 258. On the shorter path, eight private observations at 20 seconds each consume the entire 160-second station round. Pre-draw common cue symbols and mark the selected one privately to leave time for safety stops and supervision.
- **Teacher record.** `record.md`, lines 123 to 135. Print the invented scarf situation immediately before both position prompts. The section supplies it, but the record alone leaves “it” without a referent.

## For the layer above

- **Short periods.** `scope-and-sequence.md`, lines 331 to 332, promises a 20-to-25-minute version. Applying its stated reductions to the assessment schedule in `s03.md`, line 52, leaves 28 minutes. Supply a separate compressed schedule that preserves individual observations, replacement feeds and communication access.
- **Balloon wording.** The day 26 goal still names a balloon. The section reasonably selects the permitted latex-free soft ball throughout. The progression allows that alternative, and the [toy safety guidance](https://www.cpsc.gov/Newsroom/News-Releases/2023/CPSC-Reminds-Early-Holiday-Shoppers-to-Follow-These-Top-Safety-Tips) supports avoiding balloons for this age. Align the upstream wording when authorized.

## For the lower layers

`d028.md`, line 58, and `d031.md`, line 69, already require replacement of receiver errors. Preserve those instructions when correcting the section.

`d031.md`, line 93, permits skipping the home session. Specify that the conduct and closure observations must be made up before completing assessment items 1, 2 and 4.

## What I checked

- Read all nine requested files in order against the unit plan, frame, scope and sequence, and relevant CSV rows.
- Matched all 29 exit and assessment calls to `items.csv`. All 59 associated wrong-answer rows have one registered letter. The additional practice response `s03-P30-1` uses the repository's permitted miscellaneous `x`.
- Checked the distinct practice and assessment cases, baseline watches, conduct observations, private feedback, cue withdrawal and handoffs.
- Verified all 11 daily totals at 30 minutes. The 64-session route retains eight days totaling 240 minutes. Both assessment rotation variants total 960 seconds per day.
- Checked the 1,300 counted section words, bilingual family note, seven SVGs, equipment alternatives, both rooms, accessibility, privacy and disclosure wording.
- Verified the indicator coverage against the [National Physical Education Standards](https://shapeamerica.org/standards/pe/new-pe-standards/), the equipment and space precautions against the [physical education safety guidelines, printed pages 113 to 114 and 232](https://www.princeedwardisland.ca/sites/default/files/publications/eelc_physed_safety_k-12.pdf#page=120), and the weather precautions against [Heat and Athletes](https://www.cdc.gov/heat-health/risk-factors/heat-and-athletes.html). The disclosure references resolve to the [National Child Abuse Hotline](https://www.childhelphotline.org/) and [crisis support service](https://988lifeline.org/).

**Gates.** Frame, sequence and unit-plan checks passed. The course-filtered plan check stopped on missing `markdown`. The full gate writes files, so it was excluded under the read-only instruction.

**Limits.** Classroom timing and movement intensity remain untested. The error register identifies its anticipated mistakes as from memory. No outside factual finding in this report rests solely on memory. Day pages were consulted for clashes only. No files were changed.

<!-- read-hashes {"section:physical-education-grades-k-to-2:3.1": {"courses/physical-education-grades-k-to-2/u03-1/catch.md": "24d88ef042e20ed8", "courses/physical-education-grades-k-to-2/u03-1/equipment.md": "b0cbedb857503fd6", "courses/physical-education-grades-k-to-2/u03-1/family.md": "f785367bee39c1d9", "courses/physical-education-grades-k-to-2/u03-1/marks.md": "06046c57ac6fc909", "courses/physical-education-grades-k-to-2/u03-1/opener.md": "64092e5e244180ed", "courses/physical-education-grades-k-to-2/u03-1/record.md": "d2c077c7c2f9aa61", "courses/physical-education-grades-k-to-2/u03-1/roll.md": "05113b334ffbba82", "courses/physical-education-grades-k-to-2/u03-1/slips.md": "a070cb0cd4e40f02", "docs/courses/physical-education-grades-k-to-2/u03-1.md": "9e8bf8f061bf7694"}} -->
