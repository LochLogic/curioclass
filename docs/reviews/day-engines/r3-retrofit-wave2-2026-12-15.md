# Retrofit reads wave 2: science K u3-6, social studies K u3-6, social studies grade 1 u1 (2026-12-15)

48 reports: 46 PASS, 2 FAIL (science K 4.3 section and days 40-43: day 41 needs sitting gives 30 s for about 19 child answers after 246 spoken words; the fix is in the layers above: shorter s04-N1a/N2a stems or 3.5-minute sittings). 17 FIRM fixed elsewhere; no printed item or key changed.
Pattern: course-check days after the last section (science K 62-64, social studies K 62-64) were not retrofitted (no section plan covers them; the runner retrofits by unit). SS K d064 was rewritten by the reader; science K 62-64 still need it.

Open items below are for the lead (data) and the layers above; nothing here was changed.

## days-science-kindergarten-04-3: Data fixes for the lead

as in sec-science-kindergarten-04-3.md (items.csv s04-N1a and s04-N2a stems; wrongs.csv line 148).

## days-science-kindergarten-04-3: For the layer above

as in sec-science-kindergarten-04-3.md (s04.md field 5 and days.csv day 41: the 3-minute needs sitting).

## days-science-kindergarten-05-1: Data fixes for the lead

optional: days.csv `opens` for days 45, 47 and 48 name only the first activity. The days open with the warm-up repair the hand-back routes there (45: A, 2 min; 47: B, 2 min; 48: D, 2 min). Prefix "Return and repair: day N exit, letter, 2 minutes;" if the column should show it.

## days-science-kindergarten-05-2: Data fixes for the lead

optional: days.csv `opens` for days 49 and 50 name the problem or the comparison. The days open with the warm-up repair (49: A, 2 min; 50: D, 2 min).

## days-social-studies-kindergarten-05-1: For the layer above

see the 5.1 section report (rotating six in s05.md field 5).

## days-social-studies-kindergarten-06-1: For the layer above

see the 6.3 section report.

## days-social-studies-kindergarten-06-2: For the layer above

see the 6.3 section report.

## days-social-studies-kindergarten-06-3: For the layer above

see the 6.3 section report (rotating six in s06.md; no plan for days 62 to 64; six heard per check day).

## sec-science-kindergarten-04-3: Data fixes for the lead

data/plans/science-kindergarten/items.csv, s04-N1a stem: from the 61-word stem to "Invented for practice. This is a caretaker's log of two rounds. The water labels have fallen off. Put a water drop on every picture where something is taking in water." (30 words; the rounds are pictured on the panel and the mat). Then regenerate key-assessment-needs and cards-assessment-needs N1a.
- items.csv, s04-N2a stem: from the 57-word stem to "Invented for practice. These plants were in closed boxes, then unpacked into a sunny window. The watering stayed the same. Cards: the sun in the window; the watering can; the pots. Touch what was new for the plants after unpacking." (40 words). Neither change alters what the item tests: same panel, same ask, same key.
- wrongs.csv line 148: `s04-N2a,Touches the pots.,,,B,takes an unchanged thing as the change` becomes `s04-N2a,Touches the pots.,,,,takes an unchanged thing as the change; no letter, record not yet seen`.

## sec-science-kindergarten-04-3: For the layer above

s04.md field 5 (N1 to N4 at 0.75 minutes per group each) and days.csv day 41 (eighteen minutes for six groups at three minutes) leave about 30 s of response time for eight asks; arithmetic in the FIRM row. Owner's call, one of: (a) accept the stem cuts above and keep 3 minutes a group (responses then get about 55 to 60 s); or (b) give the sitting 21 minutes (3.5 minutes a group) by cutting day 41's opening from 12 to 9 minutes (fold the I and J warm-up comparison into the closing explanation), and change days.csv day 41's note "twelve minutes revise ... eighteen minutes for six groups at three minutes" to match.

## sec-science-kindergarten-05-1: Data fixes for the lead

optional: s05-P47-3 answer to list the three mixed cards once the piece names them.

## sec-science-kindergarten-05-2: For the layer above

SOFT. On day 52, 25 children draw one familiar slide picture alone for 20 of 24 minutes (on day 54, 15 minutes), with the teacher fully at one table (s05 field 5 "Observation routine"; days.csv rows 52 to 54 notes). That is a long stretch for five-year-olds. Consider naming a second independent task in the unit plan (for example, a picture sort of the class sun-and-shade records) after the drawing.

## sec-social-studies-grade-1-01-1: Data fixes for the lead

wrongs.csv rows 9 and 10 (s01-X2b, "The hallway." / "The wall."): note "a place name with no link to before" -> "a place name with no job or turn behind it".

## sec-social-studies-grade-1-01-2: Data fixes for the lead

wrongs.csv row 17 (s01-X5, "Because it is a rule.", I, "no reason tied to joining"): change item_id to s01-X5b.

## sec-social-studies-grade-1-01-3: For the layer above

s01.md field 5 ("about thirty seconds a child" while circulating in the fifteen practice minutes) and the section's arithmetic differ: the section marks each card in the nine table minutes at 16 s a child (30 x 16 s = 8 min + 1 min moving). Change field 5 to "about 16 seconds a child during the nine minutes of table practice". Evidence: u01-3.md:91, sheet-rule-duty-card.md:23.
- s01.md field 7 "twenty-five minutes for twenty-five" while the frame's class is about 30: "about thirty minutes for thirty".
- lesson.py NOTE on d009 ("end items can show B, C, D, F, G but the respond part names no group"): d010 does name groups A to I; the NOTE reads d009's At home "Respond" line. Information only.

## sec-social-studies-kindergarten-03-4: For the layer above

s03.md field 5, day 29: "ten for the closing claim, in which every child in turn, about twenty seconds each (thirty children take about ten minutes)" leaves no transition and assumes a claim, a named detail and a reason are heard and scribed in 20 s. Change to "about twenty seconds each, the teacher scribing key words (the source and its detail) and completing the line after class", or split the claim fifteen and fifteen across days 29 and 30 as s04 does for its claim.

## sec-social-studies-kindergarten-05-1: For the layer above

1) docs/courses/social-studies-kindergarten/s05.md:61 and its exit-table rows 42, 43 and 47 say the spoken exit "why" is heard from "a rotating group of six children a day"; ENGINES.md "Rules across engines" says a heard six never meets I4. The section plans already hear every child at seats (30 x 8 to 14 seconds). Change: "The spoken why is heard from every child at seats inside the exit minutes (about 30 x 10 seconds, ticks included); the record sheet shows each child." (2) The same line on s06.md:70 and its rows 54 and 55 ("Spoken, rotating group"), and "ten of the day's round-one children" for 58 and 59: same change; sections 6.2 and 6.3 hear all 30.

## sec-social-studies-kindergarten-06-1: For the layer above

see the 6.3 section report (rotating six in s06.md field 5; no plan block for days 62 to 64; six heard on the year-end check).

## sec-social-studies-kindergarten-06-2: For the layer above

see the 6.3 section report.

## sec-social-studies-kindergarten-06-3: For the layer above

1) docs/courses/social-studies-kindergarten/s05.md:61 (rows 42, 43, 47) and s06.md:70 (rows 54, 55, and "ten of the day's round-one children" on 58 and 59) say the spoken exit is heard from "a rotating group of six children a day"; ENGINES.md "Rules across engines" says a heard six never meets I4, and the section plans already hear all 30. Change both lines to: "The spoken why is heard from every child at seats inside the exit minutes (about 30 x 7 to 14 seconds, ticks included)." (2) No plan holds days 62 to 64: s06.md and u06-3.md stop at day 61 and there is no course-check page, so these Check and Respond days have no Day block to agree with. Add Day 62, 63 and 64 blocks (or a course-check page) naming parts and minutes; day 64 as respond (Return and sort 2, Groups 8, On your own 8, Exit ticket 7). (3) days.csv check_min for days 62 and 63, "Directions 2; Picture rows 9; Hearing 12; Close 2", fits only six children at 2 minutes each, so the spoken items sc2-E2, E5 to E7, E9, E10, E12, E14b, E15, E16b and E17 are heard from 12 of about 30 children over the two days and day 64 must catch up 18 children with one card each. Either hear every child once per day on one spoken item per code (30 x 24 seconds = 12 minutes) or add a third check day; scope-and-sequence.md "Course-level checks" says every check item asks about each part of each code.

