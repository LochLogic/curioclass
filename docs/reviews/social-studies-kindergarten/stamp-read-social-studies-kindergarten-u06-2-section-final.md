STATUS: PASS
Line: section social-studies-kindergarten 6.2 (trusted final read)

Read cold: the section plan docs/courses/social-studies-kindergarten/u06-2.md in full and its pieces (opener, needs and wants cards, one-space cards and stickers, goods and services cards and money chain, the Jobs Book stall and ride read-aloud, exit cards 54 to 56, their key, repair cards 54 to 56). Read against s06.md, days.csv rows 54 to 56, items.csv s06-X54a to s06-X56c and s06-E8 to s06-E12 and s06-E16 to s06-E18, DEFAULTS.md, UNIT-PLAN.md and the social studies lens. The pieces match items.csv and the content is sound: needs depend on context, a want is never wrong, trades are voluntary, there is no family means question, and money comes from work "and in other ways". As found, the plan failed on three counts:
- Its field 3 copies of the E54 and E56 exits did not match items.csv, and the E56 answer left out money saved or given, which the key credits.
- Field 4 gave repair minutes that contradict the plan's own day rows.
- Field 4 put a K repair on day 57's opening, which section 6.3 does not hold.
All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u06-2.md:32-33 | FIRM | copy of data | E54's cards read "a bed under a roof; the same bed with a ribbon". items.csv s06-X54a has "a bed in a small room with a door and a warm cover; a ribbon bow by itself". The plan's version also puts the bed inside the ribbon card. | Copied the s06-X54a cards and answer ("the bed in the room"). |
| docs/courses/social-studies-kindergarten/u06-2.md:41-42 | FIRM | copy of data | E56 row two has "a dog on a leash held by a child", with the wrong answer "because the child holds the leash". s06-X56a and s06-X56b have "a dentist checking a child's teeth". | Copied the dentist picture and the items.csv wrong answer ("the dentist, because the dentist holds a tool"). |
| docs/courses/social-studies-kindergarten/u06-2.md:43 | FIRM | copy of data; key | E56's spoken stem names "a pretend girl", and its answer ("from work someone did") does not credit money saved or given. s06-X56c and key-exits-54-56.md use "a pretend grown-up" and credit saved or given money. | Copied the s06-X56c stem and the full answer. |
| docs/courses/social-studies-kindergarten/u06-2.md:50-52 | FIRM | self-contradiction | Field 4 gives C/J "3 minutes" and D "4 minutes" when many missed. Day 55's row gives 4 when many missed, and day 56's row gives 3. | Set C/J to 4 minutes and D to 3 minutes. |
| docs/courses/social-studies-kindergarten/u06-2.md:53 | FIRM | contradiction | The K repair is set at "Opening of 57, 4 minutes". 6.3's day 57 opening holds only F, G and R57, and 6.3 repairs K at the opening of 59. | Changed it to: no slot on 57; the store rules on 58 restate that a no ends a swap, and 6.3's opening of 59 repairs K. |
| docs/courses/social-studies-kindergarten/u06-2.md:72-100 | SOFT | minutes vs unit plan | The days run 5/5/7/3, 4/5/8/3 and 4/6/7/4 against s06.md field 5's 2/5/11/2. Each still totals 20. | See For the layer above. |
| docs/courses/social-studies-kindergarten/u06-2.md:72,82,92 | SOFT | checker | plan.py shape-note: days 54 to 56 have no "Shared shape" note. This is a baseline line. | Add one line to each day. |
| courses/social-studies-kindergarten/u06-2/cards-day55-one-space-and-stickers.md:43 | SOFT | clarity | Every child gets both stickers, and the piece never says where the sticker not chosen goes before the trade round. That makes the trade's purpose unclear. | Say the sticker not chosen goes back to the box before the trade round. |
| courses/social-studies-kindergarten/u06-2/cards-repair-54-56.md:62 | SOFT | key | The retry cards (a woolly scarf in winter, a straw mat on warm sand) have no key, and the straw mat reads as either a need or a want. | Give the retry cards a key, or replace the mat with a clear want. |
| docs/courses/social-studies-kindergarten/u06-2.md:76 | SOFT | source naming | Day 54 calls the needs cards "Work Around Us". That book's piece holds only day 52's pictures, and the cards are a separate piece. | Name the needs and wants cards. |

Counts: 5 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above:
- s06.md field 5, exit day 55, says "a bird poster and a boat poster". items.csv s06-X55a and this section use bird and fish, because the toy boat is taught on day 55. Change s06.md to fish.
- s06.md field 5, exit day 54, says "a ribbon decorating it". s06-X54a has the ribbon by itself. Align s06.md to items.csv.
- s06.md field 5 gives two minutes to each exit on days 52 to 57. The sections need 3 to 4 for a mark by every child plus six spoken asks.
For the layers below:
- d054 to d056: the plan's repair minutes now read C/J 4 and D 3 when many missed, and there is no K slot on 57. Check that the days agree.

Checked:
- Fields against UNIT-PLAN.md.
- Days, kinds, goals, codes and owned items 3, 4 and 6.
- Exits, keys and plan copies word for word against items.csv.
- Rule 4: exits never reuse the kite, boat, apple, shirt, beans or ride, or the day 60 cases.
- Each key credits every right answer, including saved or given money.
- Sensitivity: no family means, needs are not rewards, trade is voluntary, and the ramp is shown respectfully.
- Minutes: 20 per day.
- Reading load: none.
Not checked: day files.

The read found 5 FIRM. Fixed and re-checked:
1. u06-2.md E54 matched to s06-X54a.
2. E56 row two matched to s06-X56a and s06-X56b.
3. The E56 spoken stem and answer matched to s06-X56c.
4. The field 4 C/J and D minutes matched to the day rows.
5. The field 4 K repair moved off day 57.
Checks: unitplan.py PASS for u06-2.md. plan.py shows only the baseline shape-note lines. gate.py: 0 failing, no new failing line, no "changed upstream". Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:6.2": {"courses/social-studies-kindergarten/u06-2/cards-day54-needs-and-wants.md": "4a6da556cff00600", "courses/social-studies-kindergarten/u06-2/cards-day55-one-space-and-stickers.md": "49e1a68c449451d3", "courses/social-studies-kindergarten/u06-2/cards-day56-goods-services-chain.md": "972166c7a0351966", "courses/social-studies-kindergarten/u06-2/cards-exit-54-56.md": "6af89483b877bbff", "courses/social-studies-kindergarten/u06-2/cards-repair-54-56.md": "8a8bf3aecedef93d", "courses/social-studies-kindergarten/u06-2/key-exits-54-56.md": "9742afa597643978", "courses/social-studies-kindergarten/u06-2/opener.md": "7f91dec2f93e79e0", "courses/social-studies-kindergarten/u06-2/readaloud-jobs-book-stall-and-ride.md": "6fa6f0a8a33d7d7a", "docs/courses/social-studies-kindergarten/u06-2.md": "40998011b481f7dc"}} -->
