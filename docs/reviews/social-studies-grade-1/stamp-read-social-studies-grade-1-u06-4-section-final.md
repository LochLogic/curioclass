STATUS: PASS
Line: section social-studies-grade-1 6.4 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-1/u06-4.md and its seven pieces in courses/social-studies-grade-1/u06-4/ (opener, cards-day-66-sources, cards-exits-66-68, packet-day-67 and its built key, cards-repairs-and-fresh-tries-day-68 and its key). I judged them against s06.md (field 5 in full), days.csv days 66 to 68, items.csv s06-X66, s06-X68 and s06-E1 to s06-E16, wrongs, sources.csv 59A to 68A, DEFAULTS.md and UNIT-PLAN.md. As found, the read was FAIL on two FIRMs.
- The day 67 hearings could not run in their minutes. Five groups of six at two minutes a group gives 20 seconds a child for two asks (a symbol meaning with its detail, and a closing). By the section's own pace of about 20 seconds an ask, that needs 6 x 2 x 20 s = 4 minutes a group, or 20 minutes, against 10 planned. s06.md sets three minutes a group.
- The plan said photographs, an E66 photograph and a Cedar Town card, while the packet and the items use drawings and Aspen Town.

The built key block matches items.csv. The packet's facts and captions are supported (67A school lunch, 56C, 56D, 59A Article II, 62A to 62E, 63A and 63B, 65C and 65D). Both FIRMs are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-4.md:29; packet-day-67.md:10; opener.md:9; u06-1/record.md:17 | FIRM | cannot run in its minutes; contradicts the layer above | 30 children x 2 asks had to fit in 10 minutes (20 s a child), against the section's own pace (above) and s06.md's "about three minutes a group". | Hearings now run about three minutes a group, about 30 s a child for two short asks, in the working minutes of items 1, 2 and 4 plus item 5's matching minutes after the humming (about 14 minutes). Any child not reached is heard first on day 68. The packet, opener and record now say the same. Done. |
| u06-4.md:16, :68, :124 | FIRM | plan contradicts pieces and items | "Unseen photographs", "E66: photograph read aloud" and "the Cedar Town card and the E66 photograph". The packet (sources.csv 67D), s06-X66 ("a new drawn picture") and s06-X68 (Aspen Town) say otherwise. | Changed to drawings of real streets, "drawn picture and caption", and "the Aspen Town card and the E66 Larkspur Lane picture". Done. |
| u06-4.md:91 vs cards-repairs-and-fresh-tries-day-68.md:31 | SOFT | plan and piece drift | Plan: "up to six at a time in this 7 minutes". Piece: "up to ten children, 35 seconds each, in two sittings of five". | Use one number (ten fits: 5.8 minutes). |
| cards-repairs-and-fresh-tries-day-68.md:23 | SOFT | weak transfer | The item 5 fresh try uses a made-up song. It checks the meaning move but not recognition of the two songs (T3.2c). | Add a title-card match with a hummed tune. |
| u06-4.md:125 | SOFT | stale | Says "no sources.csv yet". 59A, 65C and 65D are checked. | Point the line at those rows. |
| key-packet-day-67.md:91 (built) | SOFT | item row | s06-E16's spoken stem asks four things in one (DEFAULTS.md: one ask). | Listed for the layer above. |
| key-packet-day-67.md:25 to :84 (built) | SOFT | item rows vs unit plan | E1, E2, E4, E5, E10b, E11, E12, E13b, E14 and E15 carry spoken asks, but s06.md makes items 1, 2, 4 and 5 paper only, and the day 67 run hears only items 3 and 6. | Listed for the layer above. |

Counts: 2 FIRM, 5 SOFT.

Items whose printed task or key changed: none.

For the layer above:
- s06-X66 and s06-X66b: s06.md's day 66 exit row and the day 66 codes (MA.1.T3.2) add a flag over the town hall and ask "say what the flag adds". The item has no symbol, so the day's goal piece "evidence pointing to a symbol" is checked by no exit (plan.py notes this too). Add the flag to the item, or change the unit plan row.
- s06.md's E68 row (Cedar Town, courthouse, flag) vs s06-X68 (Aspen Town, bridge seal): align one to the other.
- items.csv s06-E1, E2, E4, E5, E10b, E11, E12, E13b, E14 and E15: drop the spoken asks, or plan time for them. s06.md field 5 makes items 1, 2, 4 and 5 paper only, and 25 minutes has no room for them.
- s06-E16: split the four-part spoken stem, or mark it as the drawn four-card task with one spoken closing.
- s06.md field 5: even at three minutes a group, two asks from each of 30 children in about 15 minutes is tight (30 s a child). Owner call to keep it with day 68 overflow, or hear one ask a child.

For the layers below:
- d066 and d068 name sixes under the old rotation (new: 66 first, 68 second).
- d067:17 "Plan the five groups of six" matches; if it gives minutes a group, use about three.

Checked:
- Plan fields 1 to 11 against s06.md and days.csv (days 66 to 68, the item order and minutes, the respond day, no unit 7 readiness).
- E66 and E68 against their items.
- Packet sources A, B and C, and items 1 to 6, against items.csv and sources.csv; the built key against the rows.
- Minutes: day 66 is 30, day 67 is 5 + 25, day 68 is 30.
- Accommodations, choice on the Pledge and singing, and invented Willow Town labeled.

Not checked: day files (only grepped).

The read found 2 FIRM. Fixed and re-checked:
1. u06-4.md:29, packet-day-67.md:10, u06-4/opener.md:9 and u06-1/record.md:17: day 67 hearings set to three minutes a group across about 14 minutes, with day 68 overflow.
2. u06-4.md:16, :68 and :124: photographs and Cedar Town changed to drawings and Aspen Town.

Checks: unitplan.py PASS for u06-4.md. plan.py shows notes only (the day 66 and day 68 goal pieces shown only by end items) plus the course-wide pre-existing "FAIL shape-note" lines for days 66 and 68. printday.py: every check item prints on its own day. keypages.py: 0 lines. gate.py: 0 failing findings, 0 new orphans, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:6.4": {"courses/social-studies-grade-1/u06-4/cards-day-66-sources.md": "149aa60db84edc16", "courses/social-studies-grade-1/u06-4/cards-exits-66-68.md": "283790be7ede7d3d", "courses/social-studies-grade-1/u06-4/cards-repairs-and-fresh-tries-day-68.md": "b8e09902a6478f16", "courses/social-studies-grade-1/u06-4/key-cards-repairs-and-fresh-tries-day-68.md": "ec85e5c3aeb8b9f5", "courses/social-studies-grade-1/u06-4/key-packet-day-67.md": "d684665002a12681", "courses/social-studies-grade-1/u06-4/opener.md": "7d6b6d3ca8afc918", "courses/social-studies-grade-1/u06-4/packet-day-67.md": "c94aaa0a8c6230c8", "docs/courses/social-studies-grade-1/u06-4.md": "b3ce51c99c9e79de"}} -->
