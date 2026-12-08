STATUS: PASS
Line: section social-studies-kindergarten 6.3 (trusted final read)

Read cold: the section plan docs/courses/social-studies-kindergarten/u06-3.md in full and its pieces: opener, exit cards 57 to 59, repair cards 57 to 59, day 59 source cards, day 60 assessment pages and key, day 61 fresh tries, the price tag, token and envelope sheet, the station sheets and Our Store Record, the store map and key, and the course-check cards and key for days 62 to 64. Read against s06.md (fields 4 to 9 and the day list), days.csv rows 57 to 61, items.csv s06-X57a to s06-X61m, s06-E1 to s06-E20b and s06-K57-1 to s06-P59-1, DEFAULTS.md, UNIT-PLAN.md and the social studies lens.

As found the section failed:
- **Roster.** The plan heard ten children a day on 58, 59 and 60 for items 1, 4 and 7. On 60 each child's 90-second turn was also meant to hold the short reasons for items 2, 3, 5 and 6. That turn cannot run, twenty children were never heard on items 2 to 6, and item 4 was asked on 58, before its withheld day 60 cards. This contradicts s06.md field 5.
- **E58 answer.** The spoken answer demanded the limit, which the s06-X58b key scores elsewhere, so a right answer would be marked wrong.
- **Data copies.** E57, E59 and the L card did not match items.csv.
- **Day 59 reasons.** The day 59 pieces and field 4 handed children a finished claim and reason on the day the unit plan withdraws supplied reasons and scores item 7's revisions.

All are fixed. The store, tokens and keys are otherwise sound: equal tokens, voluntary trade, saving allowed and never better, prices of 1 to 5 counted by touch, and no real money or food.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u06-3.md:14, 29, 84-118, 142; opener.md:16; u06-1/record.md:13 | FIRM | cannot run; contradicts layer above; coverage gap | **Day 60 turns cannot run.** Each 90-second turn would hold items 1, 4 and 7 (E1 to E3, E11, E12 and E19 to E20b, each as a first try, a next step and a revised try) plus E5, E6, E9, E10, E13 to E15 and E18. That is about 17 asks, roughly 5 seconds each. **Coverage gap.** The twenty children rostered on 58 and 59 are never heard on the spoken parts of items 2 to 6, and day 61 hears at most eight. s06.md field 5 requires every child of about 30 to be heard on every part. **Item 4 too early.** Item 4 was asked on 58, before its fresh day 60 cards. | **Rounds realigned to s06.md field 5.** Round one: fifteen children on 58 (15 x 60 s = 15 min) and fifteen on 59 (15 x 48 s = 12 min), items 1 and 7. Round two: eighteen on 60 (18 x 50 s = 15 min) and twelve on 61 (12 x 50 s = 10 min), the short spoken parts of items 2 to 6. **Day 58** now runs 2 reopen, 3 organize and 15 store, with the E58 marks made as children leave. **Day 59** now runs 2 tokens, 2 reopen, 12 hearing and 4 close. **Elsewhere:** field 1, field 3's record line, days 60 and 61, field 10, opener.md and record.md are updated to match. |
| docs/courses/social-studies-kindergarten/u06-3.md:50-52; cards-repair-57-59.md:12,16 | FIRM | follows from the fix above | Shortening the reopens on 58 and 59 to the unit plan's 2 minutes left field 4 and the repair piece at 3 minutes. | Set the E, K and D/K repairs to 2 minutes in field 4 and in the repair piece. |
| docs/courses/social-studies-kindergarten/u06-3.md:39 | FIRM | key marks a right answer wrong | The E58 spoken answer requires "names the limit ... and a reason". s06-X58b's key says a reason for the choice or for saving is enough, because the limit is scored in X58a. | Copied the s06-X58b stem ("or why did you save?") and its answer. |
| docs/courses/social-studies-kindergarten/u06-3.md:31, 41 | FIRM | copy of data | E57's card was "a person cleaning shoes", where s06-X57a has "a girl paying a shop worker who cleans her shoes". E59's stem was a Davi question, where s06-X59a is the ferry card, and the plan's own day 59 row also uses the ferry card. | Copied the s06-X57a card and the s06-X59a card, stem and answer. |
| docs/courses/social-studies-kindergarten/u06-3.md:54 | FIRM | copy of data | The L card in field 4 is "Ms. Ade washes windows". s06-X61l and cards-day61-fresh-tries.md use Mr. Bello lifting boxes. | Copied the s06-X61l scene. |
| courses/social-studies-kindergarten/u06-3/pages-day59-source-cards.md:72-74; u06-3.md:53 | FIRM | gives the answer away; contradicts layer above | On day 59 the piece has the teacher model a full claim ("...because the Jobs Book shows Davi driving riders"), and Pip's correction supplies another. Field 4 H's right example on 59 does the same. s06.md field 3 ("Remove ... supplied reasons on 59") and plan field 5 withdraw supplied reasons on 59, and item 7's revised claims are scored from that day's turns. | The piece now has no teacher model on 59. Pip is answered with the question "What does a picture show?" and the children give the reason. Field 4's H row is reworded the same way. |
| docs/courses/social-studies-kindergarten/u06-3.md:74,84,94,113 | SOFT | checker | plan.py shape-note: days 57, 58, 59 and 61 have no "Shared shape" note. This is a baseline line. | Add one line to each day. |
| courses/social-studies-kindergarten/u06-3/sheet-store-map-and-key.md:65 | SOFT | plan agreement | Day 59 has children draw a symbol into the blank key. The plan's day 59 has no such part. | Drop the line, or say it is optional. |
| courses/social-studies-kindergarten/u06-3/opener.md:20 | SOFT | wording | "saving is a good answer" can read as better. The plan says saving is "never better". | Say "saving is also a fine answer". |
| docs/courses/social-studies-kindergarten/u06-3.md:62 | SOFT | carried | The unit plan says to revise the day 26 map after the shelf check. The section builds a new store map and uses the day 26 map only as a model. | Name the decision in one line. |
| courses/social-studies-kindergarten/u06-3/cards-day61-fresh-tries.md:13 | SOFT | key | s06-X61b's caption includes "She can read stories aloud", which a child may offer as knowledge. The look-fors do not say how to score it. | Add "a skill named alone is shown with help". |
| courses/social-studies-kindergarten/u06-3/cards-day62-63.md:12 | SOFT | source to check | The swing photograph is given as Russell Lee, San Augustine, 1938. Lee's San Augustine series is commonly dated 1939. The piece already requires a catalog check. | Confirm the year at the catalog record (course-check read). |

Counts: 6 FIRM, 6 SOFT.

Items whose printed task or key changed: none (only the plan's copies were aligned to items.csv; no piece's item stem or key was changed)
For the layer above:
- **Spoken group on 58 and 59.** items.csv s06-X58b and s06-X59a say "the day's ten". s06.md field 5 has a rotating six for exits and a fifteen-a-day roster on 58 and 59. The plan now hears the ten inside ten of the day's fifteen round-one turns. Set the items to "ten of the day's round-one children", or set s06.md to match the items.
- **Round-one turn length.** s06.md field 5 gives 60 seconds on 58 and 48 seconds on 59. Each turn holds three asks for item 1 and three for item 7, a first try, a next step and a revised try, plus E58 or E59 for ten children. That is very tight. Consider moving item 7's E20 and E20b into round two, or lengthening the turns on the 30-minute route.
- **Unit item 2 caption.** s06.md has "These bakers make pies to sell". s06-E4 has "These people work in a bakery". Align them.
For the layers below:
- d058 to d061 still run the ten-a-day roster and 3-minute reopens on 58 and 59.
- d060 hears roster items 1 and 7 inside its blocks.
- Realign them to the plan's two rounds: 58 is 2/3/15, 59 is 2/2/12/4, 60 hears eighteen at 50 s on items 2 to 6, 61 hears twelve at 50 s.

Checked:
- Fields against UNIT-PLAN.md.
- Days, kinds, goals, codes and owned items 5 and 7.
- Exits, day 60 pages and their key, and the day 61 fresh tries word for word against items.csv.
- The day 60 photo, withheld and sourced as "source to check".
- Rule 4 separation of the day 60 and exit cases.
- Each key credits every right answer.
- Store safety: paper tokens only, no food or real money, equal starting tokens, trade by agreement, saving never better.
- Sensitivity: the L scene is invented and adult-read, with no family questions.
- Roster arithmetic against s06.md field 5.
- Reading load: none.
Not checked: day files; the course-check items sc2-* themselves (days 62 to 64 belong to the course check).

The read found 6 FIRM. Fixed and re-checked:
1. The roster was realigned to the unit plan's two rounds, with matching day minutes, in u06-3.md, opener.md and u06-1/record.md.
2. The repair minutes were set to 2 in field 4 and cards-repair-57-59.md.
3. The E58 spoken answer was matched to the s06-X58b key.
4. E57 and E59 were matched to s06-X57a and s06-X59a.
5. The L card was matched to s06-X61l.
6. Supplied reasons were removed from day 59 in pages-day59-source-cards.md and field 4 H.
Checks: unitplan.py PASS for u06-3.md. plan.py shows only the baseline shape-note lines and the items.csv one-ask lines. gate.py: 0 failing, no new failing line, no "changed upstream". Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:6.3": {"courses/social-studies-kindergarten/u06-3/cards-day61-fresh-tries.md": "73298108bf0bb89e", "courses/social-studies-kindergarten/u06-3/cards-day62-63.md": "89c96924a595ad07", "courses/social-studies-kindergarten/u06-3/cards-day64-fresh-tries.md": "740125d60c627172", "courses/social-studies-kindergarten/u06-3/cards-exit-57-58.md": "f2e4eeba76acc239", "courses/social-studies-kindergarten/u06-3/cards-repair-57-59.md": "420b9901a1caaca8", "courses/social-studies-kindergarten/u06-3/key-cards-62-63.md": "b28ae44d42d4457a", "courses/social-studies-kindergarten/u06-3/key-day60-assessment.md": "da5c3a0c3b701a56", "courses/social-studies-kindergarten/u06-3/opener.md": "0eb6f14c9bb771d2", "courses/social-studies-kindergarten/u06-3/pages-day59-source-cards.md": "c8a440b3f3f250e6", "courses/social-studies-kindergarten/u06-3/pages-day60-assessment.md": "fa5db1d6a2c4696f", "courses/social-studies-kindergarten/u06-3/sheet-price-tags-tokens-envelopes.md": "35a2be4fa1bdcea5", "courses/social-studies-kindergarten/u06-3/sheet-station-sheets-and-store-record.md": "89024f92ad9543ee", "courses/social-studies-kindergarten/u06-3/sheet-store-map-and-key.md": "716464831036f0da", "docs/courses/social-studies-kindergarten/u06-3.md": "914601a1547aa3dd"}} -->
