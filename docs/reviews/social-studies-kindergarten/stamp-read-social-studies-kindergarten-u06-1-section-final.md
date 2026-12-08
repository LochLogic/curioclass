STATUS: PASS
Line: section social-studies-kindergarten 6.1 (trusted final read)

Read cold: the section plan docs/courses/social-studies-kindergarten/u06-1.md in full and its pieces (opener, family note, record sheet, Work Around Us read-aloud, seven work cards, Jobs Book pages for Davi, Mina and the helpers, know-do-use icons, farm strip and its key, exit cards 52 to 53, repair cards 52 to 53), against s06.md, days.csv rows 52 to 53, items.csv s06-X52a to s06-X53e and s06-E1 to s06-E7, DEFAULTS.md, UNIT-PLAN.md and the social studies lens. As found the section failed: the plan's copy of the E53 exit did not match items.csv; field 3 left out the exit item s06-X53e; the plan, the next section and the repair piece gave different minutes for the B repair; the read-aloud defined "inside" as indoors and the A/I repair grid followed that reading, so the I repair showed no paid work in a home (MA.K.T4.1 is about inside and outside the home); and the record sheet described a roster of ten a day that contradicts the unit plan's field 5 rounds. All six are fixed. The content is otherwise sound: the cases are invented and say so, no child is asked about home or family, the keys credit every right answer, and the parts total 20 minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u06-1.md:35 | FIRM | copy of data | The E53 read-aloud says "She holds up a stop sign" and describes the knows picture as "a head with cars stopped and a child crossing". items.csv s06-X53a has "She has a stop sign" and "a head with a clock and a stopped car inside it". | Changed both phrases to the items.csv words. |
| docs/courses/social-studies-kindergarten/u06-1.md:24-38 | FIRM | checks incomplete | days.csv day 53 shows "work then and now = s06-X53e", but field 3 does not list that exit item and the record has no column for it. Day 53 names it only in passing. | Added a last Mark bullet to E53 with the X53e strip, its answer and the wrong answer, and added an "E53 changed" column to the field 3 record line and to record.md. |
| docs/courses/social-studies-kindergarten/u06-1.md:46 | FIRM | contradiction | The B repair is set at "Opening of 54, 5 minutes", but day 54 in 6.2 gives it 4 minutes when many missed and cards-repair-52-53.md also says 4. | Changed it to "4 minutes". |
| courses/social-studies-kindergarten/u06-1/readaloud-work-around-us.md:30 | FIRM | wrong content | The read-aloud defines "inside: in a room or a home. outside: not in a room or a home". That treats a nurse at a clinic as inside, which contradicts plan field 1 ("Inside is a home; outside is anywhere else (a clinic...)") and the standard's "inside and outside the home". | Changed it to "inside: in a home. outside: anywhere that is not a home, such as a clinic, a farm or a road." |
| courses/social-studies-kindergarten/u06-1/cards-repair-52-53.md:59 | FIRM | wrong content | The A/I grid's rows are inside and outside meaning indoors. Its "paid, inside" card is a teacher at a school, so the repair for I ("work in a home is never paid") shows no paid work in a home. | Labeled the rows "inside a home or outside a home". The cards are now: paid to fix a broken chair in a pretend home (paid, inside a home); teaching a song at a pretend school (paid, outside a home); sewing a button on their own coat at home (not paid, inside a home). The fourth box is still for a child to suggest. |
| courses/social-studies-kindergarten/u06-1/record.md:13 | FIRM | contradicts layer above | "Days 58 to 60 hear a roster of ten children by turns", which contradicts s06.md field 5: round one hears fifteen on 58 and fifteen on 59 for items 1 and 7, and round two hears eighteen on 60 and twelve on 61 for items 2 to 6. | Replaced it with the two rounds as the unit plan sets them, fixed on the sheet before day 58. |
| docs/courses/social-studies-kindergarten/u06-1.md:64-83 | SOFT | minutes vs unit plan | The part minutes differ from s06.md field 5: day 52 runs 2/5/10/3 against the unit plan's 2/5/11/2, and day 53 runs 4/5/6/2/3 against 2/5/8/3/2. Each day still totals 20 and fits the work. | Leave as is, or align the plan if the unit plan holds (see For the layer above). |
| docs/courses/social-studies-kindergarten/u06-1.md:64,74 | SOFT | checker | plan.py shape-note: days 52 and 53 have no "Shared shape" note. This is a baseline line. | Add a one-line "Shared shape (note, not timed)" to each day. |
| courses/social-studies-kindergarten/u06-1/opener.md:36 | SOFT | supplies | The supply list includes tokens, which 6.1 never uses. | Remove "tokens". |
| courses/social-studies-kindergarten/u06-1/family.md:25-29 | SOFT | family note | The note does not mention paid and unpaid work as the s06.md field 9 note does, and it lacks the DEFAULTS line that a spare copy of any card is at school. | Add both, in English and Spanish. |
| courses/social-studies-kindergarten/u06-1/pairs-farm-strip.md:52 | SOFT | picture | It says "the same plants in both", but the left picture shows seeds being planted. | Say "the same rows". |

Counts: 6 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above:
- s06.md field 5, exit day 53, reads "a new two-picture strip of washing then and now". items.csv s06-X53e, and this section, use a flower-bed digging strip. Washing is the R53 review chart, so the items.csv case is the one that keeps rule 4. Change s06.md to "a new two-picture strip of digging a flower bed then and now".
- Several s06.md item texts differ from items.csv:
  - Item 1's scenes: the unit plan has "washes bedding" where s06-E1 has "plants seeds in a window box".
  - Item 2's caption: the unit plan has "These bakers make pies to sell" where s06-E4 has "These people work in a bakery".
  - Item 6: the unit plan has a stool where s06-E16 has a wooden spoon.
  Set s06.md to the items.csv text, or the reverse.
- s06.md field 5 gives two minutes to each exit on days 52 to 57. Every section gives 3 to 4, because a mark by every child plus six spoken asks at 15 to 30 seconds runs past 2 minutes. Raise the unit plan's exit minutes to 3.
- items.csv s06-E3, s06-X61a, s06-X61i and s06-X61l fail plan.py one-ask (two question marks each).
For the layers below:
- d052, if it reads the inside and outside definitions: use the new wording (in a home, anywhere that is not a home).
- d053: the A/I repair grid is now labeled inside a home or outside a home, with new cards.

Checked:
- The plan's fields against UNIT-PLAN.md.
- Days, kinds, goals, codes and owned items 1 and 2 against s06.md and days.csv.
- R52 and R53 retrieval.
- Exit cards and keys word for word against items.csv.
- Rule 4 separation (exit cases never taught, bakery photo withheld).
- Know-do-use teaching, with the driver as the model and the farmer as the supported try.
- Safety and sensitivity: no home or family disclosure, invented people said aloud, helper visit optional.
- Minutes: 20 per day, the six heard at about 40 and 25 seconds.
- Reading load and the family note.
Not checked: day files.

The read found 6 FIRM. Fixed and re-checked:
1. u06-1.md E53 copy matched to s06-X53a.
2. X53e added to u06-1.md field 3, with an "E53 changed" column in the plan and in record.md.
3. The B repair set to 4 minutes.
4. readaloud-work-around-us.md inside and outside definitions now mean the home.
5. cards-repair-52-53.md grid relabeled, with new cards.
6. record.md rounds aligned to s06.md field 5.
Checks: unitplan.py PASS for u06-1.md. plan.py shows only the baseline shape-note lines for days 52 and 53. gate.py: 0 failing, no new failing line, no "changed upstream". Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:6.1": {"courses/social-studies-kindergarten/u06-1/cards-day52-work-cards.md": "9138d1e0737277ec", "courses/social-studies-kindergarten/u06-1/cards-exit-52-53.md": "4eebb158a9212e93", "courses/social-studies-kindergarten/u06-1/cards-know-do-use-icons.md": "4bf690c0f5eae243", "courses/social-studies-kindergarten/u06-1/cards-repair-52-53.md": "ff3ac47a7c98447e", "courses/social-studies-kindergarten/u06-1/family.md": "ac7d89695ab54b2d", "courses/social-studies-kindergarten/u06-1/key-pairs-farm-strip.md": "267fde4434eab3cb", "courses/social-studies-kindergarten/u06-1/opener.md": "b768d7f0d18a8402", "courses/social-studies-kindergarten/u06-1/pages-jobs-book-davi-mina.md": "2734d0bc1bef3594", "courses/social-studies-kindergarten/u06-1/pairs-farm-strip.md": "d947a5aa7ac402f1", "courses/social-studies-kindergarten/u06-1/readaloud-work-around-us.md": "ad3993d44d00da42", "courses/social-studies-kindergarten/u06-1/record.md": "80c67e67360ebdfd", "docs/courses/social-studies-kindergarten/u06-1.md": "e84e82584882263f"}} -->
