STATUS: FAIL

# Delta read, social-studies-grade-2 unit 5, round 1, 2026-12-08

Material: /tmp/ss-sec/g2ctx-u5.md. Section (a), pages waiting for a delta read: none listed. Section (b): nine pages changed in the fix round; each was read whole, with its items' rows in data/plans/social-studies-grade-2/items.csv. Reach checks also opened u05-3/d063.md, u05-3/d067.md, u05-4/d068.md and u05-1/record.md. No settle was run, because section (a) names no page.

## u05-2/key-exits-60-62.md

Change: the X62 wrong "arrow Syria to Luxembourg only" is now error I (it was "no letter").
Items checked: s05-X60, X60b, X61, X61b, X62, X62b.
Verdict: PASS. Day 63's Return and repair (d063.md:23) already repairs error I for s05-X62, so the new label has a route.

## u05-3/cards-exits-63-67.md

Change: the day 65 Mark is split into Mark 1 (circle) and Mark 2 (A on the timeline).
Items checked: s05-X63, X63b, X64, X64b, X64c, X65, X65b, X65c, X66, X66b, X67, X67b, X67c.
Verdict: FAIL (minor).
- Fault 1, reaches s05-X65 and s05-X65c. cards-exits-63-67.md:10 still says "One judged paper row on each quarter page", but day 65 now has two judged paper items. A teacher may judge only one row. record.md:13 also gives one tick per exit day. Suggested change: "One judged paper row on each quarter page (day 65 has two: Mark 1 and Mark 2)". Also say on the record sheet that day 65 gets two ticks.

## u05-3/d065.md

Change: the exit ticket lines (43, 57) now name s05-X65 and s05-X65c.
Items checked: s05-X65, X65b, X65c, P65-1 to P65-6 (named on the page).
Verdict: FAIL.
- Fault 2, reaches s05-X65 and s05-X65c. d065.md:17 says "Use Anna's reunion line only, never her food memory". The exit card is the Cookie Card, which is her food memory and now carries two judged items. A teacher who follows line 17 would withhold or alter the exit card. Suggested change: "Use Anna's reunion line only in the lesson; her food memory appears only on the exit card (Cookie Card)."
- Note: the wall strip's "Anna arrives, 1920" (line 35) stays visible during the exit ticket. The card itself prints "Anna came to America in 1920", so this adds no new giveaway. Not a fault.

## u05-3/d066.md

Change: line 23 now hands back s05-X65c with s05-X65.
Items checked: s05-X65, X65c, P65-6, P66-1 to P66-8, X66, X66b.
Verdict: FAIL (see Fault 3).

## u05-3/key-exits-63-67.md

Change: X65 is split into X65 (cookies) and the new X65c (A at 1920). X67's crowded-ships wrong is relabeled from error L to error K.
Items checked: all day 63 to 67 items (rows 571 to 583 of items.csv); key text matches the rows.
Verdict: FAIL.
- Fault 3, reaches s05-X65c. key-exits-63-67.md:51 labels the 1991 wrong "error x". No error x exists in the unit's letters (record.md:13 groups A to P), and neither d065.md:69 (Tomorrow) nor d066.md:23 routes this miss. A teacher cannot repair a child who put the A at 1991. Suggested change: give the wrongs.csv row a defined letter, or the "no letter" form. Then add a route at d066.md:23, for example "A at 1991 on s05-X65c: retell the two dates, arrived and told."
- Fault 4, reaches s05-X67. After the relabel, the crowded-ships miss is error K. d068.md:23 routes only error E (s05-X67c) and error L (s05-X67b), and d067.md:69 names only E and L, so the X67 miss now has no route. Suggested change: add to d068.md:23 "Error K (s05-X67) goes to the small group."

## u05-4/blank-answer-strip.md

Change: the "Only Antin A says" row now reads "they sailed on a ship / they waited three years".
Items checked: s05-E2, E6, E7, E8, E9, E21, E22, E23, E24, plus E3, E10, E18 for reach.
Verdict: FAIL.
- Fault 5, reaches s05-E6, plus s05-E3, E10 and E18 in part. The answer strip is on each desk from item 1 on. Its row 21 now prints "they sailed on a ship" before item 2 asks how the family crossed (ship, plane or foot), which gives away E6. "they waited three years" also points to the line E3 and E10 ask children to box and underline, and to E18's keyed reason. Suggested change: mark E22 on the child's own Antin A card instead (underline the detail Antin B leaves out), or print the E22 row on a slip handed out at item 7. Keep the items.csv row, key and packet in step.

## u05-4/blank-response-page.md

Change: the "1." to "5." numbering is removed from the five marked lines.
Items checked: s05-E1, E6, E11, E18, E19.
Verdict: PASS. The bold Item headings (1, 2, 4, 6) match the packet's item numbers, and no page refers to the removed line numbers.

## u05-4/key-assessment.md and u05-4/packet-assessment.md

Changes: the E10 stem is now "Underline the line of Antin A that shows Father sent for the family" (key :53, packet :75). The E22 options are now ship / three years (key :92 to 94, packet :79).
Items checked: s05-E1 to E26 (items.csv rows 591 to 616); key and packet text match the rows.
Verdict: FAIL.
- Fault 6, reaches s05-E9, plus s05-E3 and E12 in part. packet-assessment.md:75 reads the new E10 stem aloud right after E9 ("joining Father, or seeing new sights"). Naming Father as the one who sent for the family cues E9's answer while the strip circle can still be changed. It also restates E3's boxed line (who asked the family to come) and the reason box of E12, which follows it. Suggested change, in items.csv row s05-E10, then the key and packet: "Underline the line of Antin A that shows the reason you circled."
- Fault 5 (above) also reaches packet-assessment.md:79 and key-assessment.md:92.
