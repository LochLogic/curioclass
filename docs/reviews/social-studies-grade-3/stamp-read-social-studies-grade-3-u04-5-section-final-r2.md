STATUS: PASS
Line: section social-studies-grade-3 4.5 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u04-5.md in full and its 11 pieces (opener, frame card, day 87 review cards and key, exit cards and key, day 88 packet and key, redo cards, day 89 key, written moves), against s04.md, days.csv and the items.csv rows for days 86 to 89. As found, there were 4 FIRM, all fixed:
- The plan described its owned Q8 as using Records A and B, and its look-for asked for "a detail from A". The item and the packet use B and D, so the plan's look-for would mark a right answer wrong.
- The plan's day 89 redo bank did not describe the printed redo cards.
- The day 89 grouped reteach could not fit its minutes: four groups of six minutes plus three moves is 27, in a 25-minute block.
- Packet page 5 printed the Q9 asks with no minutes, inviting a fresh day 88 answer, though D1.1 scores only the day 87 revision.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u04-5.md:10, 27, 108 | FIRM | plan contradicts data; scoring | Q8 was described "from A and B" with a look-for "a detail from A". s04-Q8, Q8b and Q8c use Records B and D. | Done: B and D in field 1, field 3 (with the item ids) and field 7. |
| docs/courses/social-studies-grade-3/u04-5.md:36-42 | FIRM | layer contradicts itself | Redo bank lines (an outline with dots, a lake map, Sandbar Camp, two questions for Q7) did not match cards-redo-day89.md (Name Bank, Reed Park, Mill Cove, one question plus one classification). | Done: rewrote the bank to the printed cards. |
| docs/courses/social-studies-grade-3/u04-5.md:99; courses/social-studies-grade-3/u04-5/written-moves-day89.md:10 | FIRM | cannot run in its minutes | 4 x 6 + 3 = 27 minutes in a 25-minute repair block. | Done: five minutes each with one to move (4 x 5 + 3 = 23), in the plan and the written moves. |
| courses/social-studies-grade-3/u04-5/packet-day88.md:83 | FIRM | scored work not as the unit plan sets | Page 5 printed the Q9 and Q9b asks with no minutes. D1.1 must score only the day 87 revision. | Done: a teacher line saying Q9 and Q9b are scored from the card as revised on day 87, the child writes nothing new, and no packet minutes go to them. The stems are unchanged. |
| courses/social-studies-grade-3/u04-5/packet-day88.md:12-33 | SOFT | layer above disagrees | The packet follows items.csv: invented towns for A, Records B and D for Q1, the Sugar Camp for C. s04 field 5's day 88 table says a real regional map for A, A and B for Q1 and Q8, and Makah Summer Places for C. | For the layer above. |
| courses/social-studies-grade-3/u04-5/cards-exits-86-87.md:39 | SOFT | answer near the page | The E87 legend says "common lands named on the Tribe's page", close to the E87 key. Reading the key against a wrong label is the skill, so it is kept. | None. |
| courses/social-studies-grade-3/u04-5/cards-exits-86-87.md:36-38 | SOFT | layer above | E87 shades all of Noepe (items s04-E87b, and the day 75 card's "across Noepe"). s04 field 5 row 87 says the southwestern end. | For the layer above. |
| courses/social-studies-grade-3/u04-5/packet-day88.md:30 | SOFT | accommodation | The plan allows "pointing" for Q2, but page 1 has no name bank to point to. | Allow naming aloud only for Q2, or add a bank, at the next key read. |
| courses/social-studies-grade-3/u04-5/packet-day88.md:25, 33 | SOFT | wording | Q3b asks for the town's "offices", but the map key says "town hall". A state border is drawn around each town box. | Say "town hall (its offices)" and draw the border apart from the town land, at the next key read. |

Counts: 4 FIRM, 5 SOFT.

Items whose printed task or key changed: none. Packet page 5 gained a teacher line; the Q9 and Q9b stems are unchanged.
For the layer above:
- Bring s04 field 5's day 88 table into line with items.csv, or the reverse (owner call): Q1 uses B and D; Q3 is Gull Bay, invented; Q4 and Q6 are the Sugar Camp Record; Q8 uses B and D. Record A as invented towns.
- Change the row 87 shading to all of Noepe, or change s04-E87b.
For the layers below: none.

Checked:
- Days 86 to 89 against days.csv.
- Exits E86 and E87, the packet asks, the redo cards and the review cards against items.csv and their built keys.
- The treaty preamble wording.
- Minutes: 86, 87 and 88 total 40; 89 totals 40 after the fix; day 88's items fit 30 minutes.
- No child is asked about home.
- The scripts.

Not checked: day files.

The read found 4 FIRM. Fixed and re-checked:
1. u04-5.md Q8 is B and D (fields 1, 3 and 7).
2. u04-5.md redo bank rewritten to the cards.
3. u04-5.md day 89 and written-moves-day89.md use five-minute groups.
4. packet-day88.md page 5 teacher scoring line.

Checks: unitplan.py PASS. plan.py shows baseline shape-note lines only. printday and keypages show no FAIL. gate.py shows 0 new failing lines. Result after fixes: PASS.

## Re-check after the layer-above changes (small-change read)

RIPPLE: none
Delta read of section 4.5 after the layer-above pass. The unit plan's day 88 table now matches items.csv and the packet: A is the made-up Pine Landing and Gull Bay map, Q1 uses B and D, Q3 is Gull Bay, Q4 and Q6 are the Sugar Camp Record, Q8 uses B and D; row 87 now shades all of Noepe as E87 does. These settle the full read's "For the layer above" notes. The key changes (Q5b and F89j "A book" under x) are right. The section plan still said the unit plan's Q8 line names A and B, and its limits line used "A and B prove my answer" as the H example for a B and D claim: 1 FIRM (owned Q8 described against the layer above), fixed. No piece changed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u04-5.md:13, 27 | FIRM | Q8 said to differ from the unit plan's "A and B" line; the unit plan now sets B and D. The H example named A and B. | Done: line 27 says the unit plan's line now sets B and D; line 13 says "B and D prove my answer (H)". |
| courses/social-studies-grade-3/u04-5/packet-day88.md:18-25 | SOFT | Carried from the full read: the dashed state border is drawn as each town's box, and Q3b says "offices" where the key says "town hall". | At the next key read. |

For the lower layers / the lead (data rows, not this node): key-day88.md:77 prints the built wrong "A and B prove my answer." for Q8, whose records are B and D (the unit plan's table now says "B and D prove my answer."): change the wrongs.csv s04-Q8 row. The s04-Q3 and s04-Q3b wrong reasons still say "homeland edge" and "the whole homeland" on a made-up town map.

Fixed and re-checked:
1. u04-5.md lines 13 and 27 re-read against s04 field 5 Q8 rows and the judgment table: agree.
unitplan.py check: PASS (every file). printday.py check: 8 FAIL, all s05-S1 to S8 (day 120, unit 5), none in unit 4.

<!-- read-hashes {"section:social-studies-grade-3:4.5": {"courses/social-studies-grade-3/u04-5/cards-day86-frame.md": "8803b89fdedfce09", "courses/social-studies-grade-3/u04-5/cards-day87-review.md": "3fc0481688acac45", "courses/social-studies-grade-3/u04-5/cards-exits-86-87.md": "a20c318d1d822d17", "courses/social-studies-grade-3/u04-5/cards-redo-day89.md": "d2bd39d43d0c8066", "courses/social-studies-grade-3/u04-5/key-day87-review.md": "bc151c72f32753fb", "courses/social-studies-grade-3/u04-5/key-day88.md": "fca3b55ba8469a0c", "courses/social-studies-grade-3/u04-5/key-day89.md": "a0617a3023f7360b", "courses/social-studies-grade-3/u04-5/key-exits-86-87.md": "e918b37bdcc360af", "courses/social-studies-grade-3/u04-5/opener.md": "833a8d1dcf677ede", "courses/social-studies-grade-3/u04-5/packet-day88.md": "5a68b83150db6106", "courses/social-studies-grade-3/u04-5/written-moves-day89.md": "78caee503a5530ab", "docs/courses/social-studies-grade-3/u04-5.md": "b1da3fa6be17cc6a"}} -->
