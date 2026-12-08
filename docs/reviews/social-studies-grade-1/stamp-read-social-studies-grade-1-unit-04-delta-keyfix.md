STATUS: PASS
RIPPLE: none

The diff names the teaching section for each part (s04-E1 to E7 in 4.1, E8 to E16b in 4.2, E17 and E18 in 4.3). I checked these against items.csv and they hold. The diff also splits item 1's last ask (s04-E3/E3b) and removes "People help pay through taxes" from the town card, so the taxes answer is no longer printed on the card. The printed day 40 card now shows a "Town taxes" coin jar, so item 3's "How are these paid for?" still has evidence. The diff renews the exits for days 32, 33, 35, 37 and 39 to match items.csv and u04-1 to u04-3, and drops the Council count, now resting on sources.csv 37B. Nothing below reprints "24". No hard fault.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/s04.md:48, 56 | SOFT | The packet card says "workers collect rubbish", while item 3's key and error now say "trash" (as the printed card does). Same meaning, mixed wording. | Change "rubbish" to "trash" in the packet card. |
| docs/courses/social-studies-grade-1/s04.md:46, table Owner column | SOFT | The paragraph now says items are taught across 4.1 to 4.3, but the Owner column still reads 4.3 on every row. That fits "runs the sitting", but a reader could take it as ownership. | Rename the column to "Runs" or say that it names the section running the sitting. |
| docs/courses/social-studies-grade-1/s04.md:85 | SOFT | The goal map for day 37 says "says who decides", but the exit's spoken part now asks for one thing about the mayor's work. | Change to "says one thing about the mayor's work that could help voters decide". |

For the lower layers
- courses/social-studies-grade-1/u04-3/packet-day40.md:26: the printed town card has no drinking water, which the unit card lists as a good. It also shows the taxes coin jar, which the unit packet does not describe. Item 3 still works from the bridge.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-1:4": {"docs/courses/social-studies-grade-1/s04.md": "e10be94de1dec2d5"}} -->
