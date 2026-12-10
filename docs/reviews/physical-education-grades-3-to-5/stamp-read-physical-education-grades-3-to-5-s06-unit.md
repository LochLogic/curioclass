STATUS: FAIL
Line: unit physical-education-grades-3-to-5 6

I read Unit 6, “Strike with tools,” with its generated facts, frame, scope and sequence, eight day rows, progression links and four named indicators. The day list matches the ledger word for word. The read found two hard faults. The outdoor plan allowed a field without the wall needed for paddle practice and assessment. The generated standards list also puts ownership of the safety indicator after Unit 6, although Unit 1 owns it. The wall fix is in the plan. The generated error remains.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:6 (rendered field 2, line 16) | FIRM | Standard ownership | The generated entry for ~SHAPE.S3.5.4 says “begun here” and “owned and assessed later.” The frame assigns ownership to Unit 1 (frame.md:283). The day 61 note calls it review, as do the authored field 2 and item 4. | Render “Reviewed here. Unit 1 owns this indicator.” for this entry. Preserve the day 61 review code. |
| s06.md:86 | FIRM | Venue and assessment | The field option required only dry, level ground. In an open field without a wall, the day 55 and 58 wall practice and the day 60 three-hit observation cannot run. That would leave item 2 without a mark to carry on day 61. | Use a wall with swing and rebound clearance, choosing an indoor venue when the field lacks one. If access is delayed, provide wall practice before recording the observation. Fixed in field 8. |
| s06.md:31 | SOFT | Retrieval | Field 2 places the SEL retrieval on day 57, but the field 4 table stops at day 56. It gives no prompt or response for a child who has forgotten the four steps. | Add a day 57 row asking the child to recall the familiar steps after a pretend miss. If needed, show the SEL card and rehearse the steps before the child tries a personal reset. |
| s06.md:53 | SOFT | Exit | The day 56 exit asks for a self-toss down an empty lane. Practice ends with a self-toss, and the prompt gives no change of starting mark or target. | Move the start marker within the cleared bay for the exit and retain the swing-through look-for. |
| s06.md:74 | SOFT | Short-year timing | When days 58 and 59 both drop, day 60 assigns 10 minutes to stations, 12 to the wall observation and 5 to the private card. That leaves 8 of 35 minutes for the game, equipment, warm-up and cool-down. The plan does not say which groups can play during the wall rotation. | After the 10-minute rehearsal, run the zone game in separate visible bays while the teacher watches each group at the wall. Reserve the 5 minutes for the card and the remaining 8 for equipment, warm-up and cool-down. |

Counts: 2 FIRM, 3 SOFT.

For the layer above: Correct the generated field 2 label for ~SHAPE.S3.5.4 to “Reviewed here. Unit 1 owns this indicator.” The frame, scope and day 61 ledger row already agree. The error is in the mechanical text shown with the plan.
For the layers below: none.

Checked:

- Days 55 to 62, school days 110 to 124, section 6.1, kinds, goals, skills, codes, retrievals and assessment placement. Compared all six printed day-list columns directly with days.csv.
- Both owned progression rows, their grade 2 prerequisites, the grade 4 and 5 handoffs, the SEL retrieval, and the unscored carry to the grade 3 year-end check.
- Teacher-watched first tool attempts, three striking cues, partner feeds, changing targets, cue withdrawal, the private reset choice, six exits, four section-owned check items, scoring examples and day 62 responses.
- Six groups of five on day 61. In 35 minutes, each group's 5 × (25 + 10) seconds for striking and marking, 5 × 10 seconds for resets and 15 seconds to change total 240 seconds. Six groups take 24 minutes. In 25 minutes, 5 × 25 + 5 × 8 + 15 gives 180 seconds per group, or 18 minutes. The day 60 wall watch takes 30 × 24 seconds, or 12 minutes.
- Swing and rebound space, feeder and waiting positions, retrieval signals, heat and wet-weather options, limited space and equipment, injury roles, private records, family notes and sources still to check. All activities are on dry land. No named cultural game or dance is taught.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:

1. Field 8, s06.md:86, now places wall practice, the three-hit observation and any paddle retry at a suitable wall. The teacher keeps the mark pending if access is delayed. One FIRM remains in the rendered standards list.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-3-to-5:6": {"docs/courses/physical-education-grades-3-to-5/s06.md": "6d2be67e92d2494b"}} -->
