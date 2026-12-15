# Retrofit first units: math K and ELA K units 1-2 final reads (2026-12-15)

58 reports, all STATUS: PASS; 104 FIRM found and fixed in section plans, pieces and days; no printed item or key changed.
Common faults: openers and pieces still naming removed parts (old rotations, 8-minute exits, Guided pairing), Warm-ups without every-child retrieval (ELA), station work that needed the teacher who sat with a group (ELA), one-adult arithmetic on assessment and course-check days.

Open items below are for the lead (data) and the layers above; nothing here was changed.

## days-english-language-arts-kindergarten-01-3: Data fixes for the lead

items.csv s01-X11f: check "practice" should be "exit" (it is day 11's foundations exit).

## days-english-language-arts-kindergarten-01-4: Data fixes for the lead

items.csv s01-X15f: check "practice" should be "exit". days.csv day 18 check_min "pages 4 to 6" should be "pages 4 to 7" (or the reverse in the plan).

## days-english-language-arts-kindergarten-01-5: Data fixes for the lead

items.csv s01-X25cv2, code RL.K.6 → RI.K.6 (SOFT).

## days-english-language-arts-kindergarten-01-5: For the layer above

see the sec report (five-minute exits in s01 U3 and U6; days.csv "10 minutes of response" wording; the day 21 practice shape).

## days-english-language-arts-kindergarten-01-6: Data fixes for the lead

items.csv s01-X26f check practice → exit (SOFT; listed in the sec report).

## days-english-language-arts-kindergarten-01-6: For the layer above

see the sec report (no teacher group on battery days; days.csv response wording).

## days-english-language-arts-kindergarten-01-7: Data fixes for the lead

items.csv s01-X31f and s01-X33f check practice → exit (SOFT).

## days-english-language-arts-kindergarten-01-7: For the layer above

see the sec report (error AI; the Folio B make-up wording in days.csv and s01).

## days-english-language-arts-kindergarten-02-3: For the layer above

the six-heard spoken exits.

## days-english-language-arts-kindergarten-02-4: Data fixes for the lead

s02-X48 "harbour" to "harbor".

## days-english-language-arts-kindergarten-02-4: For the layer above

the six-heard spoken exits.

## days-english-language-arts-kindergarten-02-5: For the layer above

the six-heard spoken exits, and the days.csv "begins with 10 minutes" (day 52 note) against day 53's first-rotation response.

## days-math-kindergarten-01-1: Data fixes for the lead

days.csv, all columns other readers do not own; one list for days 1 to 17):
- `check_min`, rows 1 to 17, name the removed parts (Hook, Counting words, Explore and notice, Guided pairing, Familiar centers, Observation centers, Share and tidy...). Replace them with the parts as written. Day 1: "Warm-up 8; Teach 8; Together 10; On your own 18; Partners 8; Exit ticket 8". Days 2 to 11 and 14: "Warm-up 10; Teach 6; Together 7; Together 3; On your own 18; Partners 8; Exit ticket 8". Days 12 and 13: "Warm-up 10; Teach 6; Together 7; Together 3; Partners 8; On your own 18; Exit ticket 8". Days 15 to 17: "Warm-up 5; Teach 6; Together 7; Together 2; On your own 30; Partners 5; Exit ticket 5". Row 18 is unchanged.
- `opens` and `opens_min`, rows 1 to 17, name removed parts. Set `opens` to "Warm-up; Teach". Set `opens_min` to 16 on days 1 to 14 and 11 on days 15 to 17. This assumes the column means the parts before Together; the lead should confirm.
- `safety`, rows 1 to 18, ties washing to removed parts: "during exploration and Guided pairing" on rows 1 to 5, "in the last eight pair minutes and first fifteen center minutes" on rows 6 to 14, and "over 23 center minutes" on rows 15 to 18. Replace each washing sentence with "Sets stay personal; partners never exchange them. Use individual paper throughout; a child who handles another set washes with soap and dries before touching fresh pieces."

## days-math-kindergarten-01-1: For the layer above

s01.md:161-183 (U6) claims "These schedules match the written days" but its Timed parts are the pre-retrofit ones for days 1 to 17. Replace each cell with the check_min strings above, in "N (Part)" form.

## days-math-kindergarten-01-2: Data fixes for the lead

see days-math-kindergarten-01-1.md (`check_min`, `opens`, `opens_min`, `safety` for rows 6 to 9).

## days-math-kindergarten-01-2: For the layer above

s01 U6 rows 6 to 9 (see days-math-kindergarten-01-1.md).

## days-math-kindergarten-01-3: Data fixes for the lead

see days-math-kindergarten-01-1.md (rows 10 and 11).

## days-math-kindergarten-01-3: For the layer above

s01 U6 rows 10 and 11.

## days-math-kindergarten-01-4: Data fixes for the lead

see days-math-kindergarten-01-1.md (rows 12 to 15; day 15's `check_min` becomes "Warm-up 5; Teach 6; Together 7; Together 2; On your own 30; Partners 5; Exit ticket 5").

## days-math-kindergarten-01-4: For the layer above

s01 U6 rows 12 to 15.

## days-math-kindergarten-01-5: Data fixes for the lead

see days-math-kindergarten-01-1.md (rows 16 and 17 `check_min`, `opens`, `opens_min`; rows 16 to 18 `safety`).

## days-math-kindergarten-01-5: For the layer above

s01 U6 rows 16 and 17.

## sec-english-language-arts-kindergarten-01-3: Data fixes for the lead

items.csv s01-X11f: check "practice" should be "exit", because d011 uses it as the foundations exit ticket.

## sec-english-language-arts-kindergarten-01-4: Data fixes for the lead

items.csv s01-X15f: check "practice" should be "exit" (it is day 15's foundations exit). days.csv day 18 check_min "Reread Push, Pull, Roll, pages 4 to 6 10" does not match the plan's and the day's part "pages 4 to 7". Align one to the other.

## sec-english-language-arts-kindergarten-01-5: Data fixes for the lead

s01-X25cv2 has code RL.K.6, but its credit lines are on the information book Attributes of Toys, and the plan says "RI.K.6 with RL.K.6 connection". Set the code to RI.K.6 (SOFT).

## sec-english-language-arts-kindergarten-01-5: For the layer above

s01.md U3 (line 356, "Every teaching exit below takes five minutes") and U6 (line 398, "use the final five topic minutes for U3"): with every child marking and six private 45-second hearings, an exit needs 2 + 4.5 + 0.5 = 7 minutes (10 on day 25 with three marks). Change both to "seven minutes (ten on day 25)".
- days.csv day 20 note (and days 26 and 32): "next foundations block begins with 10 minutes of response". ENGINES caps a warm-up repair at 5 minutes and sends longer repairs to the small group. Change it to "the next foundations block gives 10 minutes of response and a fresh retry in its teacher-table groups".
- s01.md goal map, day 21 practice shape ("Matches page cards for pages 5 to 7 to their sentences in pairs") conflicts with u01-5's E21 Shape ("No choice of picture from a line ... in practice"). The unit plan should name one practice.

## sec-english-language-arts-kindergarten-01-6: Data fixes for the lead

items.csv s01-X26f check practice → exit (SOFT).

## sec-english-language-arts-kindergarten-01-6: For the layer above

s01.md field 5 (days 28 to 31 battery in foundations) and ENGINES foundations: the engine's daily teacher group by last exit cannot run on the four battery days or the day 32 checks. ENGINES should name a unit's check window as an exception, or s01 should say how the lowest readers are seen in that week.
- days.csv day 26 note ("next foundations block begins with 10 minutes of response"): as in 1.5, write it as response in the teacher-table groups.

## sec-english-language-arts-kindergarten-01-7: Data fixes for the lead

items.csv s01-X31f and s01-X33f check practice → exit; they are the day 31 and 33 foundations exits (SOFT).

## sec-english-language-arts-kindergarten-01-7: For the layer above

s01.md field 6 and errors.csv stretch 1: add AI ("a part of a time period given as its opposite", used for the day 32 opposite of day), or the section drops it.
- s01.md line 166 and the days.csv day 33 and 34 notes ("use 20 seconds of each child's teacher-table turn for one missing Folio B response"): the plan's 90-second pair exchanges and 30 to 45-second single turns are what the T items need. Say "the missing Folio B turns in a 25-minute foundations rotation".

## sec-english-language-arts-kindergarten-02-1: Data fixes for the lead

items.csv s02-X37v2, code RL.K.4 to RI.K.4. The item is on Warmer and Cooler page 4, an information page, and u02-1.md:32 says "This information page cannot establish RL.K.4."

## sec-english-language-arts-kindergarten-02-1: For the layer above

1) Systemic (all K topic exits): the spoken items are answered by every child to a partner while the teacher hears six; the paper mark is only a memory aid. ENGINES says a K1 text exit is "a move every child shows, not the rotating six". Every child does answer, so not FIRM here; listed for the layer above.. Arithmetic: 30 children x 30 s = 15 min, which is over a 5-minute exit. Rule whether all 30 answering a partner, six heard and a paper cue meets I4, or add a scored paper component to each spoken item. (2) s02.md U6 row 38 calls for "a fresh 02 story strip". 02's first reading must stay whole on day 49, and the section uses The Magic Bow page 2 instead. Reword the row to "a familiar story page".

## sec-english-language-arts-kindergarten-02-10: Data fixes for the lead

items.csv c1-X79a: the samples "Says d, i, p. | Says di and p." do not fit the card (wig). Make them "Says w, i, g. | Says wi and g." items.csv c1-X79d: the first sample "Says on a nest." is not the key (A bone). Make it "Says a bone." (The answer cells are right, so no key marks a right answer wrong.)

## sec-english-language-arts-kindergarten-02-10: For the layer above

Days 77, 78 and 79 (days.csv unit blank, kind Check course and Respond) are filed under u02-10/ but no section plan names their parts, minutes or engine. The day pages are judged only against days.csv. The lead should decide whether a course-check plan block, perhaps a short section like u02-11 or a block in u02-10.md, should hold them so that "Layers align up" can be checked.

## sec-english-language-arts-kindergarten-02-2: For the layer above

1) The spoken K exits are heard from six only (see 2.1). (2) The days.csv day 39 note says "next foundations block begins with 10 minutes of response and a fresh retry". Day 40 can't begin with it and keep foundations Teach plus Together at 18 minutes or more (5 + 10 + 12 = 27 of 60 leaves Together at 12). The plan puts the response in the teacher's first rotation turn instead. Reword the note to "includes 10 minutes of response and a fresh retry (the teacher's first rotation turn)".

## sec-english-language-arts-kindergarten-02-3: For the layer above

the six-heard spoken exits (see 2.1).

## sec-english-language-arts-kindergarten-02-4: Data fixes for the lead

items.csv s02-X48, in stem, answer and samples: "harbour" to "harbor" (US spelling rule).

## sec-english-language-arts-kindergarten-02-4: For the layer above

the six-heard spoken exits (see 2.1).

## sec-english-language-arts-kindergarten-02-5: For the layer above

1) The six-heard spoken exits (see 2.1). (2) The days.csv day 52 note says "next foundations block begins with 10 minutes of response"; the plan puts it in the first rotation turn of day 53 (see 2.2).

## sec-english-language-arts-kindergarten-02-8: For the layer above

The T1 design in s02 field 5 ("fifteen children per day in three groups of five, four minutes each, then three minutes for the larger group") gives about 48 seconds a child for seven separately recorded components (RL.K.1, RI.K.1, RI.K.2, SL.K.1a, SL.K.1b, SL.K.2, SL.K.3). Arithmetic: 3 groups x 4 min = 12 min for 15 children, so 48 s each, against seven asks, each needing a question and an answer. Most cells will stay open until days 77 and 78. Owner call: give T1 a second pass (for example inside the day 69 oral revision) or cut the component count per day.

## sec-english-language-arts-kindergarten-02-9: Data fixes for the lead

items.csv s02-X71b: stem "A map, a pen." becomes "A flute, a pen." and "(map, then pen)" becomes "(flute, then pen)"; answer "Maps; pens." becomes "Flutes; pens."; samples "Maps, pens. | Map, pen." become "Flutes, pens. | Flute, pen." This matches the s02 Goal map for day 71 and keeps the P1 word map out of other tasks. Then the plan's E71 line and the d071 and cards-exits-70-73 copies follow the row.

## sec-math-kindergarten-01-1: Data fixes for the lead

days.csv rows 1 to 5 `safety` still schedules washing "during exploration and Guided pairing"; see the days report for the exact row text, and `check_min`/`opens`/`opens_min` name the removed parts.

## sec-math-kindergarten-01-1: For the layer above

s01.md:144 U3 row 5 reads "Mark the tray that helps you keep track of every leaf."; items.csv s01-X5, exit-5.md, key-s01.md and this plan read "Mark the tray that keeps every leaf in full view for counting." Change the U3 copy to the items.csv stem. s01.md:161-183 U6 says "These schedules match the written days" but lists the pre-retrofit parts for days 1 to 17; replace each Timed parts cell with the retimed parts (listed in days-math-kindergarten-01-1.md).

## sec-math-kindergarten-01-2: Data fixes for the lead

days.csv rows 6 to 9 `safety`, `check_min`, `opens`, `opens_min`; see days-math-kindergarten-01-1.md.

## sec-math-kindergarten-01-3: Data fixes for the lead

days.csv rows 10 and 11 (see days-math-kindergarten-01-1.md).

## sec-math-kindergarten-01-4: Data fixes for the lead

days.csv rows 12 to 15 (see days-math-kindergarten-01-1.md). Optional: the s01-X14 `answer` reads "identifying eight as how many corks are in the whole collection" while s01 field 2 and this plan keep the last-word meaning a descriptive note. key-s01.md's Shown line does not require it, so the printed key is right. To match, the CSV answer could read "One through eight, one dot per distinct cork; any sign that eight names the whole collection is noted, not required."

## sec-math-kindergarten-01-5: Data fixes for the lead

days.csv rows 16 to 18 `safety` ("stagger washing over 23 center minutes"); rows 16 and 17 `check_min`, `opens`, `opens_min` (see days-math-kindergarten-01-1.md).

## sec-math-kindergarten-02-1: Data fixes for the lead

items.csv s02-L20 `steps`: "Return in day 21 Return and repair." becomes "Return in day 21 Warm-up feedback." (then regenerate courses/math-kindergarten/u02-1/teacher-key.md).

## sec-math-kindergarten-02-1: For the layer above

days.csv notes for days 19 and 20 still list the pre-engine "Timed parts" (day 19: "8 Hook; 5 Oral count; 5 Retrieval; 7 Connect quantities; 5 Connected work; 20 Counting centers; 2 Tidy; 8 Exit ticket"), and s02.md U6 repeats them; the section plan now runs Warm-up 10, Teach 8, Together 9, On your own 20, Partners 5, Exit ticket 8 (day 20: 5, 5, 8, 7, 5, 15, 5, 8, 2). ENGINES.md: "Nothing goes in days.csv ... how a day runs is the section plan's call." Drop the "Timed parts: ..." sentence from the days.csv notes and replace the s02 U6 "Timed parts" column with "see the section plan". s02 U3 prints a shortened X20 stem ("Show how you know ...") without the setup sentence items.csv carries ("The bears move far apart over here."); align U3 to the row.

## sec-math-kindergarten-02-2: Data fixes for the lead

items.csv s02-Ge23 `steps`: "Return with E23 in day 24 Return and repair." becomes "Return with E23 in day 24 Warm-up feedback."

## sec-math-kindergarten-02-2: For the layer above

days.csv notes for days 21 to 24 list the pre-engine "Timed parts" (5 Oral count and retrieval; 5 Return and repair; 8 Model and connect or Rehearsal; 12 Connected work; 20 Counting centers; 2 Tidy; 8 Exit ticket), and s02 U6 repeats them; the section plan runs Warm-up 5 + 5, Teach 8, Together 7 (day 23: Together 15), On your own 5 + 15, Partners 5, Exit ticket 8, Clean-up 2. Drop the days.csv "Timed parts" sentence and point s02 U6 at the section plan (ENGINES.md, "Nothing goes in days.csv").

## sec-math-kindergarten-02-3: For the layer above

days.csv notes for days 25 to 29 list the pre-engine "Timed parts" and s02 U6 repeats them; the section plan runs Warm-up 5 + 5, Teach 8 and Together 10 (day 25) or 7, or Together 15 (days 27, 29), On your own 16 or 20, Partners 5 or 6, Exit ticket 8, Clean-up 2. Drop the days.csv "Timed parts" sentence and point s02 U6 at the section plan. s02 U3 prints X26 as "Ring the group with more. Ring both if they are the same." where the row and the plan read "Ring the group with more, or both groups if they have the same number."; align U3 to the row.

## sec-math-kindergarten-02-4: Data fixes for the lead

items.csv s02-O31 `steps`: "Record the words of children 7 to 12 in Connected work and 13 to 30 in three more five-minute groups during centers." becomes "Record the words of children 7 to 12 in the first On your own part and 13 to 30 in three more five-minute groups in the second." (then regenerate courses/math-kindergarten/u02-4/teacher-key.md).

## sec-math-kindergarten-02-4: For the layer above

days.csv notes for days 30 to 33 list the pre-engine "Timed parts" and s02 U6 repeats them; the section plan runs Warm-up 5 + 5 (day 31: 5), Teach 8, Together 7 (day 33: 15), On your own 5 + 15 (day 31: 10 + 15; day 33: 5 + 11), Partners 5 (day 33: 9), Exit ticket 8, Clean-up 2. Drop the days.csv "Timed parts" sentence and point s02 U6 at the section plan.

## sec-math-kindergarten-02-5: Data fixes for the lead

days.csv day 36 `check_min` still lists the pre-engine parts ("Oral count and retrieval 5; Model and connect 8; Connected work 12; Counting conferences and centers 20; Record return and repair 5; Tidy 2; Exit ticket 8"); set it to "Warm-up 5; Teach 8; Together 7; On your own 5; On your own 5; On your own 20; Partners 5; Exit ticket 5". Days 34 to 36 `opens` name pre-engine parts ("Return and repair; Model and connect; Connected work", 25 / 25 / 20); proposed: day 34 "Teach; Together" 15, day 35 "Together" 15, day 36 "Teach; Together" 15 (lead to confirm the column's meaning).

## sec-math-kindergarten-02-5: For the layer above

s02.md U6 "Days" rows 34 to 36 and field 5 "Mid-unit schedule" ("Day 36 keeps five counting minutes, eight model minutes, twelve connected minutes, twenty conference minutes, five record minutes, two tidy minutes and eight exit minutes"; "revise in day 36's five-minute Record return and repair") describe pre-engine parts. Change U6 rows to: 34 "5 (Warm-up); 8 (Teach); 7 (Together); 10 (On your own); 20 (On your own: conferences and centers); 5 (Partners); 5 (Exit ticket)"; 35 "5 (Warm-up); 15 (Together); 10 (On your own); 20 (On your own: conferences and centers); 5 (Partners); 5 (Exit ticket)"; 36 "5 (Warm-up: count and revise); 8 (Teach); 7 (Together); 5 (On your own); 5 (On your own); 20 (On your own: conferences and centers); 5 (Partners); 5 (Exit ticket)", and in field 5 say the day 35 revision sits in day 36's 5-minute Warm-up. Evidence: ENGINES.md retrofit; u02-5.md Day blocks.

## sec-math-kindergarten-02-6: Data fixes for the lead

days.csv `check_min` for days 37 to 40 still lists the pre-engine parts. Set: day 37 "Warm-up 5; Teach 7; Together 8; On your own 10; On your own 20; On your own 3; Exit ticket 7"; day 38 "Warm-up 5; Together 15; On your own 10; On your own 20; Partners 5; Exit ticket 5"; day 39 the same as day 38; day 40 "Warm-up 5; Together 12; Together 3; On your own 5; On your own 33; Exit ticket 2". `opens` for days 37 to 40 names pre-engine parts; proposed: day 37 "Teach; Together" 15, days 38 to 40 "Together" 15 (lead to confirm the column's meaning).

## sec-math-kindergarten-02-6: For the layer above

s02.md U6 "Days" rows 37 to 40 still give pre-engine parts (for example day 40 "5 (Oral count and retrieval); 10 (Return and repair); 2 (Rehearsal); 33 (Final evidence and centers); 2 (Tidy); 8 (Exit ticket)"). Replace them with the day blocks of u02-6.md:271-347. Also, s02.md U3 row s02-X38 reads "Show which number is greater." where items.csv and exit-38.md read "Show how you know which number is greater.", and row s02-X40 lacks the items.csv lead-in "We go from fewest here to most here." Copy the items.csv stems into U3.

## sec-math-kindergarten-02-7: Data fixes for the lead

days.csv `check_min` for days 41 to 43 still lists the pre-engine parts. Set: day 41 "Warm-up 5; Teach 7; Together 8; On your own 10; On your own 5; On your own 20; Exit ticket 5"; day 42 "Warm-up 5; Together 15; On your own 4; On your own 5; On your own 25; Exit ticket 6"; day 43 "Warm-up 5; Together 15; On your own 10; On your own 5; On your own 20; Exit ticket 5". Day 44 is correct. `opens` for days 41 to 43 names pre-engine parts; proposed: day 41 "Teach; Together" 15, days 42 and 43 "Together" 15 (lead to confirm the column's meaning).

## sec-math-kindergarten-02-7: For the layer above

s02.md U6 "Days" rows 41 to 43 give pre-engine parts; replace them with the day blocks of u02-7.md:178-228. In s02.md field 5 "Final schedule", "day 41's five-minute Return and repair" is now day 41's Warm-up, "day 42's" slot is the On your own free interval, and "three minutes of day 43's Connected work" is now three free minutes of day 43's 20-minute On your own; reword those three slot names.

