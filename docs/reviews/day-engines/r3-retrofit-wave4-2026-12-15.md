# Retrofit reads wave 4 (2026-12-15)

Covered: ELA K u3, ELA 1 u1, ELA 3 u1, math K u3-4, science 1 u2, science 2-5 u2, SS 2-3 u2, SS 4 u2-3, and the course-level check days of science K and SS K.
150 reports: 147 PASS, 3 FAIL (ELA 3 section 1.6 and days 26-29, 35-39: item data P26-1/3/4, K27-2, P27-2 and A43 need a data pass). About 40 FIRM fixed; no printed key changed except a teacher-keys copy of s02-X19 (science 5) brought in line with items.csv.
Science 1 unit 3 was read before its retrofit reached main; that read was dropped and the unit goes in the next wave.
Patterns: stale days.csv labels (opens, check_min) and unit plan U6 tables from before the engines; one-adult hearing loads on check days; ELA item data disagreeing with texts.

Open items below are for the lead (data) and the layers above; nothing here was changed.

## days-english-language-arts-grade-3-01-1: Data fixes for the lead

s01-K1-1 key (see section report).
- skills-sequence.csv day 4 transfer_words rainy.

## days-english-language-arts-grade-3-01-2: Data fixes for the lead

s01-P7-1 answer says "wraps"; the text says "slips the first book into a bag".
- s01-P7-4: key gives the verb sense of pack; the story uses the noun (SOFT).

## days-english-language-arts-grade-3-01-3: Data fixes for the lead

skills-sequence.csv days 11, 13, 15 to 20 use dislike, a day 30 word-record word.

## days-english-language-arts-grade-3-01-3: For the layer above

s01.md reserves the word list but the CSV teaches dislike and misplace; reconcile.

## days-english-language-arts-grade-3-01-4: Data fixes for the lead

s01-K18-3 text_ref quotes a "replenished" sentence not in the text.
- s01-P18-3 key for remote differs from the dictionary page ("far from other places").
- skills-sequence days 14, 15 teach unpack; day 19 reserves unpacked (SOFT).

## days-english-language-arts-grade-3-01-4: For the layer above

dislike in the CSV (see 1.3).

## days-english-language-arts-grade-3-01-5: Data fixes for the lead

d020 model still differs from texts/g3-u1-mod1; print mod1 and adjust K20-1, or update mod1.
- s01-K20-3, K20-4 text_ref "solar panels on the roofs" not in the article.
- skills-sequence day 22 SK22 exit and day 23 use misplace, a day 30 word.

## days-english-language-arts-grade-3-01-5: For the layer above

reserve list vs CSV (see 1.3).

## days-english-language-arts-grade-3-01-6: Data fixes for the lead

s01-P26-1 key: "He tried every way he could think of to learn the alphabet. In a few weeks he knew most of the letters." and "Booker found a way to have lessons in the evening, after work."
- s01-P26-3 key: "In Virginia, the law kept enslaved children like Booker from getting an education." and "In April 1865, Booker heard someone read the Emancipation Proclamation at the farm."
- s01-P26-4 stem: "Mark the sentence that says how far Booker got at the schoolhouse." key "He got as far as the schoolhouse door."
- s01-K27-2, P27-2: text owner adds "Booker did not give up." before the evening-lessons sentence, or change stems to "Booker was determined to get an education."
- s01-A33 key: "explains undo (reverse the twist) and full of".
- SOFT: K26-1 stem sentence, K26-3 key ("She found an old spelling book for him."), P26-2 key.
- skills-sequence day 26 together hopeful; transfer_words careful (g3-u1-01) days 26, 30.

## days-english-language-arts-grade-3-01-6: For the layer above

A33 in data contradicts s01.md; text g3-u1-07 changed after items were keyed.

## days-english-language-arts-grade-3-01-7: Data fixes for the lead

s01-P30-5 key quotes "It means ..." and "Both children got there ..."; g3-u1-mod2 says "This one means ..." and "Both children finish a hard trip ..." (SOFT).
- s01-A33 key (see 1.6).
- skills-sequence day 34 together readable.

## days-english-language-arts-grade-3-01-8: Data fixes for the lead

s01-A43 stem: "Using the words, the picture and the graph, tell what the presentation shows about borrowing books." key: "Covers facing out help readers find and borrow books; the spoken detail and the pictured shelf support it, and the bars rise from four to eight books borrowed."
- s01-X39c: 42 words end mid-sentence ("keeps rain"); make it 44 words.

## days-english-language-arts-grade-3-01-8: For the layer above

X39c is an unaided read on a worked passage (DEFAULTS want unread).

## days-english-language-arts-kindergarten-03-1: For the layer above

see the 3.1 section report (U3 day 83 row; day 82 probe density).

## days-english-language-arts-kindergarten-03-2: For the layer above

see the 3.2 section report.

## days-english-language-arts-kindergarten-03-3: For the layer above

see the 3.3 section report (U3 rows 91 to 93; rotation density; the run checker).

## days-english-language-arts-kindergarten-03-4: For the layer above

see the 3.4 section report.

## days-english-language-arts-kindergarten-03-5: For the layer above

see the 3.5 section report.

## days-english-language-arts-kindergarten-03-6: For the layer above

see the 3.6 section report.

## days-english-language-arts-kindergarten-03-7: For the layer above

see the 3.7 section report (F1 words).

## days-english-language-arts-kindergarten-03-8: For the layer above

see the 3.7 report (F1 words).

## days-english-language-arts-kindergarten-03-9: For the layer above

see the 3.9 section report.

## days-math-kindergarten-03-1: For the layer above

1. docs/courses/math-kindergarten/s03.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 45: "3 (Hook); 5 (Warm-up: oral count); ... 15 (Centers); 2 (Tidy); 8 (Exit ticket)"; days 50 to 56 list an 8-minute exit, the days now give 4). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s03.md:107: "if more than a third miss ... use its repair in the next teaching day's model and first work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

## days-math-kindergarten-03-2: For the layer above

1. docs/courses/math-kindergarten/s03.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 45: "3 (Hook); 5 (Warm-up: oral count); ... 15 (Centers); 2 (Tidy); 8 (Exit ticket)"; days 50 to 56 list an 8-minute exit, the days now give 4). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s03.md:107: "if more than a third miss ... use its repair in the next teaching day's model and first work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."
3. Observation load (days.csv notes, s03 field 5 "Collect once"): F1 15 + F2 16 teacher minutes on days 50 to 56, 27 to 31 on days 58 to 62. That fills every On your own minute, so the engine's small group from the last exit gets no On your own time on those days; the days meet it in the Warm-up repair instead. Owner call: accept Warm-up as the small-group slot on observation days, or move some F1/F2 cells to days 45, 46 or 57.

## days-math-kindergarten-03-3: For the layer above

1. docs/courses/math-kindergarten/s03.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 45: "3 (Hook); 5 (Warm-up: oral count); ... 15 (Centers); 2 (Tidy); 8 (Exit ticket)"; days 50 to 56 list an 8-minute exit, the days now give 4). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s03.md:107: "if more than a third miss ... use its repair in the next teaching day's model and first work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."
3. Observation load (days.csv notes, s03 field 5 "Collect once"): F1 15 + F2 16 teacher minutes on days 50 to 56, 27 to 31 on days 58 to 62. That fills every On your own minute, so the engine's small group from the last exit gets no On your own time on those days; the days meet it in the Warm-up repair instead. Owner call: accept Warm-up as the small-group slot on observation days, or move some F1/F2 cells to days 45, 46 or 57.

## days-math-kindergarten-03-4: For the layer above

1. docs/courses/math-kindergarten/s03.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 45: "3 (Hook); 5 (Warm-up: oral count); ... 15 (Centers); 2 (Tidy); 8 (Exit ticket)"; days 50 to 56 list an 8-minute exit, the days now give 4). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s03.md:107: "if more than a third miss ... use its repair in the next teaching day's model and first work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."
3. Observation load (days.csv notes, s03 field 5 "Collect once"): F1 15 + F2 16 teacher minutes on days 50 to 56, 27 to 31 on days 58 to 62. That fills every On your own minute, so the engine's small group from the last exit gets no On your own time on those days; the days meet it in the Warm-up repair instead. Owner call: accept Warm-up as the small-group slot on observation days, or move some F1/F2 cells to days 45, 46 or 57.

## days-math-kindergarten-03-5: For the layer above

1. docs/courses/math-kindergarten/s03.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 45: "3 (Hook); 5 (Warm-up: oral count); ... 15 (Centers); 2 (Tidy); 8 (Exit ticket)"; days 50 to 56 list an 8-minute exit, the days now give 4). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s03.md:107: "if more than a third miss ... use its repair in the next teaching day's model and first work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."
3. Observation load (days.csv notes, s03 field 5 "Collect once"): F1 15 + F2 16 teacher minutes on days 50 to 56, 27 to 31 on days 58 to 62. That fills every On your own minute, so the engine's small group from the last exit gets no On your own time on those days; the days meet it in the Warm-up repair instead. Owner call: accept Warm-up as the small-group slot on observation days, or move some F1/F2 cells to days 45, 46 or 57.

## days-math-kindergarten-04-1: Data fixes for the lead

days.csv rows 64 to 82, column check_min: the pre-engine part list ("Warm-up: Oral count 5; Return and repair 10; ...; Exit ticket 8"; days 80 to 82 "Exit ticket 8") no longer matches the days (days 80 to 82 exit 5 minutes inside the engine parts). ENGINES says how a day runs is the section plan's call; the lead may clear or regenerate check_min for days 64 to 82. No other data fix.

## days-math-kindergarten-04-1: For the layer above

1. docs/courses/math-kindergarten/s04.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 65: "5 (Oral count); 10 (Return and repair); 10 (Pictures and whole); 15 (Connected work); 12 (Centers and tidy); 8 (Exit ticket)"). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s04.md:101: "if more than a third miss ... use its repair in the next teaching day's first ten model and work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

## days-math-kindergarten-04-2: Data fixes for the lead

days.csv rows 64 to 82, column check_min: the pre-engine part list ("Warm-up: Oral count 5; Return and repair 10; ...; Exit ticket 8"; days 80 to 82 "Exit ticket 8") no longer matches the days (days 80 to 82 exit 5 minutes inside the engine parts). ENGINES says how a day runs is the section plan's call; the lead may clear or regenerate check_min for days 64 to 82. No other data fix.

## days-math-kindergarten-04-2: For the layer above

1. docs/courses/math-kindergarten/s04.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 65: "5 (Oral count); 10 (Return and repair); 10 (Pictures and whole); 15 (Connected work); 12 (Centers and tidy); 8 (Exit ticket)"). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s04.md:101: "if more than a third miss ... use its repair in the next teaching day's first ten model and work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

## days-math-kindergarten-04-3: Data fixes for the lead

days.csv rows 64 to 82, column check_min: the pre-engine part list ("Warm-up: Oral count 5; Return and repair 10; ...; Exit ticket 8"; days 80 to 82 "Exit ticket 8") no longer matches the days (days 80 to 82 exit 5 minutes inside the engine parts). ENGINES says how a day runs is the section plan's call; the lead may clear or regenerate check_min for days 64 to 82. No other data fix.

## days-math-kindergarten-04-3: For the layer above

1. docs/courses/math-kindergarten/s04.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 65: "5 (Oral count); 10 (Return and repair); 10 (Pictures and whole); 15 (Connected work); 12 (Centers and tidy); 8 (Exit ticket)"). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s04.md:101: "if more than a third miss ... use its repair in the next teaching day's first ten model and work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

## days-math-kindergarten-04-4: Data fixes for the lead

days.csv rows 64 to 82, column check_min: the pre-engine part list ("Warm-up: Oral count 5; Return and repair 10; ...; Exit ticket 8"; days 80 to 82 "Exit ticket 8") no longer matches the days (days 80 to 82 exit 5 minutes inside the engine parts). ENGINES says how a day runs is the section plan's call; the lead may clear or regenerate check_min for days 64 to 82. No other data fix.

## days-math-kindergarten-04-4: For the layer above

1. docs/courses/math-kindergarten/s04.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 65: "5 (Oral count); 10 (Return and repair); 10 (Pictures and whole); 15 (Connected work); 12 (Centers and tidy); 8 (Exit ticket)"). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s04.md:101: "if more than a third miss ... use its repair in the next teaching day's first ten model and work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

## days-math-kindergarten-04-5: Data fixes for the lead

days.csv rows 64 to 82, column check_min: the pre-engine part list ("Warm-up: Oral count 5; Return and repair 10; ...; Exit ticket 8"; days 80 to 82 "Exit ticket 8") no longer matches the days (days 80 to 82 exit 5 minutes inside the engine parts). ENGINES says how a day runs is the section plan's call; the lead may clear or regenerate check_min for days 64 to 82. No other data fix.

## days-math-kindergarten-04-5: For the layer above

1. docs/courses/math-kindergarten/s04.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 65: "5 (Oral count); 10 (Return and repair); 10 (Pictures and whole); 15 (Connected work); 12 (Centers and tidy); 8 (Exit ticket)"). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s04.md:101: "if more than a third miss ... use its repair in the next teaching day's first ten model and work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

## days-science-grade-1-02-2: For the layer above

s02 field 5 day 21 turn arithmetic (36 s a child, no changeover); scope-and-sequence line 11 day 20 minutes against days.csv check_min (details in the section report).

## days-science-grade-3-02-1: For the layer above

DEFAULTS.md:6 "On your own at least 9 min" vs the engine's 5 a day and 20% per run (see section report); d017 and d018 have 6.

## days-science-grade-4-02-4: For the layer above

s02.md U3, the paragraph after the E35 row ("Print the following verified excerpts ... quoted word for word ... (any shortening is marked)"), and field 5 day 37 ("Print two fresh excerpt cards"): sections 2.4 and 2.5 print attributed original summaries of the named selections instead (u02-4.md:219 says so openly). Owner call: either change the unit plan to "print an attributed summary of the named selection in grade 4 sentences, with title, section, URL and the public-domain line, checked against that selection and adding no claim it does not make" (DEFAULTS caps student sentences at 15 words and pages at 350), or keep word-for-word and send exit-sources-31 to -34 and assessment-sources-37 back for verbatim excerpts with marked cuts. Content of every summary matches its named section as far as this read can tell without opening the pages.

## days-science-grade-4-02-5: For the layer above

s02.md field 5, day 37 ("Print two fresh excerpt cards") and U3 ("quoted word for word"): assessment-sources-37.md prints attributed original summaries, not excerpts. Owner call as in the section 2.4 report: allow attributed grade 4 summaries checked against the named selection, or send the card back for verbatim excerpts with marked cuts.

## days-science-kindergarten-C1: Data fixes for the lead

days.csv day 31 supplies and safety list large soft balls, light box, string, masking tape and goggles with rolling and eye-protection controls that the day (pictures only) does not use: either trim them to "picture cards (no-kit); repair cards; crayons" with safety "none", or keep them and the lead asks for a physical retry in groups B and C. Otherwise none.

## days-science-kindergarten-C1: For the layer above

scope-and-sequence line 140 and days.csv 29/30 give the 25 waiting children one task for about 26 minutes; consider naming two short tasks in sequence (sort, then draw), as day 29 already does, for every check day. Otherwise none.

## days-science-kindergarten-C2: Data fixes for the lead

1. days.csv day 62, `shows`: "resources that make it suitable = c2-M1 c2-M2 c2-M3" becomes "resources that make it suitable = c2-M1 c2-M2 c2-M3 c2-Mw" (c2-Mw is a day 62 end item in items.csv and wrongs.csv, the K-ESS3-1 spoken why the day prompts at line 34 and record-year-end counts). 2. days.csv day 64 supplies and safety: trim to "picture cards (no-kit); repair cards; drawing paper; crayons; class picture records" with safety "none", unless the lead wants a live warming retry for K-PS3-1 gaps.

## days-science-kindergarten-C2: For the layer above

scope-and-sequence line 144 and days.csv 62/63 give the waiting children one drawing for about 26 minutes; consider naming a second short task (for example, sort familiar needs pictures, as unit 4 did). Otherwise none.

## days-social-studies-grade-4-02-5: Data fixes for the lead

days.csv day 35 check_min (see section report).

## days-social-studies-grade-4-03-1: Data fixes for the lead

days.csv day 42 check_min (see section report).

## days-social-studies-kindergarten-C1: Data fixes for the lead

days.csv day 33 `shows`: sc1-X33g (items.csv, day 33, exit 7) is used by the day but not listed. The cell also maps "position words" to sc1-X33c and sc1-X33c2, which are the map-or-globe items. Suggested: "position words = sc1-X33a sc1-X33a2 sc1-X33b sc1-X33g; map or globe = sc1-X33c sc1-X33c2; the because = sc1-X33d sc1-X33d2 sc1-X33e sc1-X33f; ending with a brief fresh task = all of these".
- handbacks.csv rows 31->33 and 32->33 for the fresh try: "sc1-X33a to sc1-X33f" should read "sc1-X33a to sc1-X33g".

## days-social-studies-kindergarten-C1: For the layer above

days.csv day 31 goal: "(one-to-one or small groups, talk and point)" cannot run with one adult. 30 children x about 2 min = about 60 min against a 25-minute day (ENGINES "One adult"). The day runs it whole class, with half heard privately each check day. Suggested wording: "(each child alone behind a folder, pointing and building a picture answer; half the class heard privately on each check day)".

## days-social-studies-kindergarten-C2: For the layer above

days.csv day 63 goal and scope-and-sequence say needs, wants, goods and services come "from long ago (unit 4's photographs)". But items sc2-E11 and sc2-E13 use invented drawings "in a long-ago style", not unit 4's photographs. Either change the goal to "long-ago cards in the style of unit 4's photographs", or replace the E11 and E13 cards with unit 4 photographs.

## sec-english-language-arts-grade-1-01-1: For the layer above

Unit plan s01.md field 4, day 1 row: replace the card "A cup holds pens. The cup sits on a mat." (picture: a cup with pens on a mat; "name C and c") with "A jar holds pencils. The jar sits on a mat." (picture: a jar of pencils on a mat; name a letter from s, a, m, t), because cup is reserved for the day 27 observation (s01-A19, Card F, section 1.6 limits).

## sec-english-language-arts-grade-1-01-2: For the layer above

Unit plan s01.md U3, rows 5 and 6: replace the hammer-and-peg card and the ladle speaker card with the cards items.csv holds for s01-X5 ("Wipe, wipe, wipe, little sponge. Wipe the table clean.") and s01-X6 (Pip's mop card), or say "items.csv holds the stem" as the other rows do.

## sec-english-language-arts-grade-1-01-3: For the layer above

courses/english-language-arts-grade-1/texts/g1-u1-01.md, teacher note: "Kofi also speaks inside quotation marks (pages 2, 7, 11 and 12)" is wrong. Page 2 and page 12 quote only Gran; Kofi speaks on page 4 ("Hands are not enough," I say), page 7 and page 11. Change to "(pages 4, 7 and 11)". No day relies on the wrong list.

## sec-english-language-arts-grade-1-01-5: For the layer above

1) Unit plan s01.md field 4, day 21 row 1: change "Show a labeled picture of one cup and two cups. Ask what the ending of cups tells us about cup." to cat and cats, because cup is reserved for the day 27 observation (s01-A19, Card F). (2) Unit plan U6 and field 5 hearing budget (cohorts on 23 to 26, observations on 27 to 31): with 30 teacher minutes on hearings, the `foundations` rule "the lowest readers every day" cannot hold on days 24, 25 and 27 to 32. Either allow 15 hearing minutes plus a 15-minute lowest-reader group, or name the exception in ENGINES.md.

## sec-english-language-arts-grade-1-01-6: Data fixes for the lead

s01-X27-2 dictates "dips" (verb -s); the unit's limits assess plural -s only (field 2: "Assess only taught ... plural -s"). Suggest answer "pans", stem "Wash the ____________." (and the same check for s01-X31-2 "digs" and s01-X33-2 "hums" in section 1.7). SOFT; not changed.

## sec-english-language-arts-grade-1-01-7: Data fixes for the lead

s01-X31-2 "digs" and s01-X33-2 "hums" are verb -s, not the plural -s the unit assesses; suggest "rugs" (stem "We sit on the ____________.") and "nuts" (stem "The squirrel hides ____________."). SOFT.

## sec-english-language-arts-grade-1-01-7: For the layer above

1) Unit plan s01.md field 5, Card V: the last sentence reads "Her little scoop is bigger than the tiny scoop beside it", which gives away s01-A37; items.csv and the piece say "Her little scoop sits beside the tiny scoop." Make the unit plan match items.csv. (2) Field 5, days 29 and 30 L.1.5 rows: hear each child out of earshot of the rest of the group (for example the other four draft at their seats until called), or accept that later children have heard the asks. (3) U3 card table rows 23 to 33 (balls not beads on 23; the rack, ruler, tube, folder and rain-tub cards) differ from items.csv; point the rows to items.csv as rows 1 to 4 do.

## sec-english-language-arts-grade-3-01-1: Data fixes for the lead

s01-K1-1: stem and key cite a reason page 2 never gives; make it "Why does Lia set her book by the door the night before?" key "So she is ready to borrow something new; she says the boat does not stay long."
- skills-sequence.csv day 4 transfer_words: rainy is not in g3-u1-01.
- texts/g3-fl01 still carries "so she will remember the day" (text owner, SOFT).

## sec-english-language-arts-grade-3-01-2: Data fixes for the lead

s01-P7-1 answer says "wraps"; the text says "slips the first book into a bag".
- s01-P7-4: key gives the verb sense of pack; the story uses the noun (SOFT).

## sec-english-language-arts-grade-3-01-3: Data fixes for the lead

skills-sequence.csv days 11, 13, 15 to 20 use dislike, a day 30 word-record word.

## sec-english-language-arts-grade-3-01-3: For the layer above

s01.md reserves the word list but the CSV teaches dislike and misplace; reconcile.

## sec-english-language-arts-grade-3-01-4: Data fixes for the lead

s01-K18-3 text_ref quotes a "replenished" sentence not in the text.
- s01-P18-3 key for remote differs from the dictionary page ("far from other places").
- skills-sequence days 14, 15 teach unpack; day 19 reserves unpacked (SOFT).

## sec-english-language-arts-grade-3-01-4: For the layer above

dislike in the CSV (see 1.3).

## sec-english-language-arts-grade-3-01-5: Data fixes for the lead

d020 model still differs from texts/g3-u1-mod1; print mod1 and adjust K20-1, or update mod1.
- s01-K20-3, K20-4 text_ref "solar panels on the roofs" not in the article.
- skills-sequence day 22 SK22 exit and day 23 use misplace, a day 30 word.

## sec-english-language-arts-grade-3-01-5: For the layer above

reserve list vs CSV (see 1.3).

## sec-english-language-arts-grade-3-01-6: Data fixes for the lead

s01-P26-1 key: "He tried every way he could think of to learn the alphabet. In a few weeks he knew most of the letters." and "Booker found a way to have lessons in the evening, after work."
- s01-P26-3 key: "In Virginia, the law kept enslaved children like Booker from getting an education." and "In April 1865, Booker heard someone read the Emancipation Proclamation at the farm."
- s01-P26-4 stem: "Mark the sentence that says how far Booker got at the schoolhouse." key "He got as far as the schoolhouse door."
- s01-K27-2, P27-2: text owner adds "Booker did not give up." before the evening-lessons sentence, or change stems to "Booker was determined to get an education."
- s01-A33 key: "explains undo (reverse the twist) and full of".
- SOFT: K26-1 stem sentence, K26-3 key ("She found an old spelling book for him."), P26-2 key.
- skills-sequence day 26 together hopeful; transfer_words careful (g3-u1-01) days 26, 30.

## sec-english-language-arts-grade-3-01-6: For the layer above

A33 in data contradicts s01.md; text g3-u1-07 changed after items were keyed.

## sec-english-language-arts-grade-3-01-7: Data fixes for the lead

s01-P30-5 key quotes "It means ..." and "Both children got there ..."; g3-u1-mod2 says "This one means ..." and "Both children finish a hard trip ..." (SOFT).
- s01-A33 key (see 1.6).
- skills-sequence day 34 together readable.

## sec-english-language-arts-grade-3-01-8: Data fixes for the lead

s01-A43 stem: "Using the words, the picture and the graph, tell what the presentation shows about borrowing books." key: "Covers facing out help readers find and borrow books; the spoken detail and the pictured shelf support it, and the bars rise from four to eight books borrowed."
- s01-X39c: 42 words end mid-sentence ("keeps rain"); make it 44 words.

## sec-english-language-arts-grade-3-01-8: For the layer above

X39c is an unaided read on a worked passage (DEFAULTS want unread).

## sec-english-language-arts-kindergarten-03-1: For the layer above

s03.md U3, day 83 row: the exit text is "A tree uses water and air to make food with light" but items.csv s03-X83a/b (and this plan) use the invented whale card "A whale breathes air. So it swims up to the top of the water." Change the U3 row to match items.csv (the data and pages agree).
- s03.md field 5 and U6: on day 82 the unit plan schedules P2 (A to G, ten children), P3 (b to h, all thirty) and P4a (six children) on one date; at the plan's own rates that is 25.7 one-to-one minutes inside the 30-minute foundations rotation, leaving the engine's teacher groups (2 or 3, at least 10 minutes each) almost no teaching time. Spread P3 reading over two dates or cut the per-date P2 roster.

## sec-english-language-arts-kindergarten-03-2: For the layer above

s03.md U3, day 85 row: exit text "A tree needs light. A toy truck moves / A tree uses light to make food" but items.csv s03-X85a/b and the plan use the invented frog card ("A frog's skin dries out in hot, dry air ... moves into the shade"). Align U3 to items.csv.
- s03.md field 5 and the foundations sequence: day 85 carries the cycle 12 repair (10 min), P4b (6 children) and P1 (5 children at 2 min): 29 one-to-one or repair minutes in a 30-minute rotation. Move P1's first five children to another listed date or thin the P4b roster.

## sec-english-language-arts-kindergarten-03-3: For the layer above

s03.md U3 rows 91, 92 and 93 differ from items.csv and this plan: 91 (squirrel in a hollow vs items' owl card), 92 (rabbit nibbles twigs vs items' "A rabbit can eat tree leaves"), 93 (tree roots take in water vs items' birch card). Align U3 to items.csv.
- Rotation density (days 89, 90, 94): P2, P3 and P4 on one date, or a 17-minute cycle check plus P4, fill the foundations rotation. Spread the per-date rosters.

## sec-english-language-arts-kindergarten-03-4: Data fixes for the lead

optional, a data/plans/ela-texts.csv row for the C2 cards if the lead keeps the plan's sentence.

## sec-english-language-arts-kindergarten-03-4: For the layer above

s03.md U3 day 96 row ("A bird rests in tree branches / The branches hold its nest") differs from items.csv s03-X96a/b (sloth card). Align U3.
- Rotation density on day 95 (cycle check plus P4c fills all 30 minutes).

## sec-english-language-arts-kindergarten-03-5: For the layer above

s03.md U3 rows 100 and 101 differ from items.csv: 100 (squirrel seeds and nuts vs items' chickadee card), 101 (deer twigs vs items' moose card). Align U3.

## sec-english-language-arts-kindergarten-03-6: For the layer above

s03.md field 5 P4 row keys manipulation as "change the first sound of lob to /m/ (mob)"; items.csv s03-P4e and this plan use "Say fin. Change /f/ to /p/" (pin). Align the unit plan to items.csv.
- Rotation density on 102, 103, 105 and 106.

## sec-english-language-arts-kindergarten-03-7: For the layer above

s03.md field 5 F1 says dictate "bet" and "lug" and compare "pep and pop"; items.csv s03-F110 to F116 and this plan use "bed" and "sun" and "pen and pin". Align the unit plan to items.csv.

## sec-english-language-arts-kindergarten-03-8: For the layer above

F1 words differ from s03 field 5 (listed in the 3.7 report).

## sec-english-language-arts-kindergarten-03-9: For the layer above

s03.md U3 day 118 row ("Rich card: A tree has seeds ... Reader: Sam has a bag ...") differs from items.csv s03-X118a/b (mangrove card) and s03-X118F (set 18 strip 5). Align U3.

## sec-math-kindergarten-03-1: For the layer above

1. docs/courses/math-kindergarten/s03.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 45: "3 (Hook); 5 (Warm-up: oral count); ... 15 (Centers); 2 (Tidy); 8 (Exit ticket)"; days 50 to 56 list an 8-minute exit, the days now give 4). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s03.md:107: "if more than a third miss ... use its repair in the next teaching day's model and first work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

## sec-math-kindergarten-03-2: For the layer above

1. docs/courses/math-kindergarten/s03.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 45: "3 (Hook); 5 (Warm-up: oral count); ... 15 (Centers); 2 (Tidy); 8 (Exit ticket)"; days 50 to 56 list an 8-minute exit, the days now give 4). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s03.md:107: "if more than a third miss ... use its repair in the next teaching day's model and first work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."
3. Observation load (days.csv notes, s03 field 5 "Collect once"): F1 15 + F2 16 teacher minutes on days 50 to 56, 27 to 31 on days 58 to 62. That fills every On your own minute, so the engine's small group from the last exit gets no On your own time on those days; the days meet it in the Warm-up repair instead. Owner call: accept Warm-up as the small-group slot on observation days, or move some F1/F2 cells to days 45, 46 or 57.

## sec-math-kindergarten-03-3: For the layer above

1. docs/courses/math-kindergarten/s03.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 45: "3 (Hook); 5 (Warm-up: oral count); ... 15 (Centers); 2 (Tidy); 8 (Exit ticket)"; days 50 to 56 list an 8-minute exit, the days now give 4). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s03.md:107: "if more than a third miss ... use its repair in the next teaching day's model and first work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."
3. Observation load (days.csv notes, s03 field 5 "Collect once"): F1 15 + F2 16 teacher minutes on days 50 to 56, 27 to 31 on days 58 to 62. That fills every On your own minute, so the engine's small group from the last exit gets no On your own time on those days; the days meet it in the Warm-up repair instead. Owner call: accept Warm-up as the small-group slot on observation days, or move some F1/F2 cells to days 45, 46 or 57.

## sec-math-kindergarten-03-4: For the layer above

1. docs/courses/math-kindergarten/s03.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 45: "3 (Hook); 5 (Warm-up: oral count); ... 15 (Centers); 2 (Tidy); 8 (Exit ticket)"; days 50 to 56 list an 8-minute exit, the days now give 4). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s03.md:107: "if more than a third miss ... use its repair in the next teaching day's model and first work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."
3. Observation load (days.csv notes, s03 field 5 "Collect once"): F1 15 + F2 16 teacher minutes on days 50 to 56, 27 to 31 on days 58 to 62. That fills every On your own minute, so the engine's small group from the last exit gets no On your own time on those days; the days meet it in the Warm-up repair instead. Owner call: accept Warm-up as the small-group slot on observation days, or move some F1/F2 cells to days 45, 46 or 57.

## sec-math-kindergarten-03-5: For the layer above

1. docs/courses/math-kindergarten/s03.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 45: "3 (Hook); 5 (Warm-up: oral count); ... 15 (Centers); 2 (Tidy); 8 (Exit ticket)"; days 50 to 56 list an 8-minute exit, the days now give 4). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s03.md:107: "if more than a third miss ... use its repair in the next teaching day's model and first work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."
3. Observation load (days.csv notes, s03 field 5 "Collect once"): F1 15 + F2 16 teacher minutes on days 50 to 56, 27 to 31 on days 58 to 62. That fills every On your own minute, so the engine's small group from the last exit gets no On your own time on those days; the days meet it in the Warm-up repair instead. Owner call: accept Warm-up as the small-group slot on observation days, or move some F1/F2 cells to days 45, 46 or 57.

## sec-math-kindergarten-04-1: Data fixes for the lead

days.csv rows 64 to 82, column check_min: the pre-engine part list ("Warm-up: Oral count 5; Return and repair 10; ...; Exit ticket 8"; days 80 to 82 "Exit ticket 8") no longer matches the days (days 80 to 82 exit 5 minutes inside the engine parts). ENGINES says how a day runs is the section plan's call; the lead may clear or regenerate check_min for days 64 to 82. No other data fix.

## sec-math-kindergarten-04-1: For the layer above

1. docs/courses/math-kindergarten/s04.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 65: "5 (Oral count); 10 (Return and repair); 10 (Pictures and whole); 15 (Connected work); 12 (Centers and tidy); 8 (Exit ticket)"). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s04.md:101: "if more than a third miss ... use its repair in the next teaching day's first ten model and work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

## sec-math-kindergarten-04-2: Data fixes for the lead

days.csv rows 64 to 82, column check_min: the pre-engine part list ("Warm-up: Oral count 5; Return and repair 10; ...; Exit ticket 8"; days 80 to 82 "Exit ticket 8") no longer matches the days (days 80 to 82 exit 5 minutes inside the engine parts). ENGINES says how a day runs is the section plan's call; the lead may clear or regenerate check_min for days 64 to 82. No other data fix.

## sec-math-kindergarten-04-2: For the layer above

1. docs/courses/math-kindergarten/s04.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 65: "5 (Oral count); 10 (Return and repair); 10 (Pictures and whole); 15 (Connected work); 12 (Centers and tidy); 8 (Exit ticket)"). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s04.md:101: "if more than a third miss ... use its repair in the next teaching day's first ten model and work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

## sec-math-kindergarten-04-3: Data fixes for the lead

days.csv rows 64 to 82, column check_min: the pre-engine part list ("Warm-up: Oral count 5; Return and repair 10; ...; Exit ticket 8"; days 80 to 82 "Exit ticket 8") no longer matches the days (days 80 to 82 exit 5 minutes inside the engine parts). ENGINES says how a day runs is the section plan's call; the lead may clear or regenerate check_min for days 64 to 82. No other data fix.

## sec-math-kindergarten-04-3: For the layer above

1. docs/courses/math-kindergarten/s04.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 65: "5 (Oral count); 10 (Return and repair); 10 (Pictures and whole); 15 (Connected work); 12 (Centers and tidy); 8 (Exit ticket)"). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s04.md:101: "if more than a third miss ... use its repair in the next teaching day's first ten model and work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

## sec-math-kindergarten-04-4: Data fixes for the lead

days.csv rows 64 to 82, column check_min: the pre-engine part list ("Warm-up: Oral count 5; Return and repair 10; ...; Exit ticket 8"; days 80 to 82 "Exit ticket 8") no longer matches the days (days 80 to 82 exit 5 minutes inside the engine parts). ENGINES says how a day runs is the section plan's call; the lead may clear or regenerate check_min for days 64 to 82. No other data fix.

## sec-math-kindergarten-04-4: For the layer above

1. docs/courses/math-kindergarten/s04.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 65: "5 (Oral count); 10 (Return and repair); 10 (Pictures and whole); 15 (Connected work); 12 (Centers and tidy); 8 (Exit ticket)"). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s04.md:101: "if more than a third miss ... use its repair in the next teaching day's first ten model and work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

## sec-math-kindergarten-04-5: Data fixes for the lead

days.csv rows 64 to 82, column check_min: the pre-engine part list ("Warm-up: Oral count 5; Return and repair 10; ...; Exit ticket 8"; days 80 to 82 "Exit ticket 8") no longer matches the days (days 80 to 82 exit 5 minutes inside the engine parts). ENGINES says how a day runs is the section plan's call; the lead may clear or regenerate check_min for days 64 to 82. No other data fix.

## sec-math-kindergarten-04-5: For the layer above

1. docs/courses/math-kindergarten/s04.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 65: "5 (Oral count); 10 (Return and repair); 10 (Pictures and whole); 15 (Connected work); 12 (Centers and tidy); 8 (Exit ticket)"). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s04.md:101: "if more than a third miss ... use its repair in the next teaching day's first ten model and work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

## sec-science-grade-1-02-2: For the layer above

docs/courses/science-grade-1/s02.md field 5, "Schedule for 30 children": "about 36 seconds" a child leaves no changeover in six 3-minute turns (5 x 36 = 180 s). Change to "30 seconds a child and 30 seconds to change groups", as s03 field 5 and the scope and sequence observation rule do. SOFT evidence, not a fault in the section.
- docs/courses/science-grade-1/scope-and-sequence.md line 11: "day 20 has 3 minutes to launch, 24 minutes to sketch, build and record ... and 3 minutes to clean up", while days.csv day 20 check_min is "Launch 2; Evidence account and design 14; Sketch, make, check 12; Collect and clean up 2". Align the scope line to days.csv.

## sec-science-grade-2-02-1: For the layer above

s02.md field 10, row "12": replace the Kilauea lava-flow pick with the Mount St. Helens before and after pair, USGS EROS Center (sources.csv U4, U5, with U16 as the teacher reference), and say the landslide pair is an invented drawing. Or record that the section keeps the frame's Kilauea and Mud Creek picks still to find. Evidence: fast-cards-day12.md lines 6 and 17 and sources.csv lines 42 and 43 already use Mount St. Helens. The scope row for unit 2 still names Kilauea.

## sec-science-grade-2-02-2: Data fixes for the lead

days.csv row day 16, column `exit`: replace "a dry tray and a damp tray with the same slope and cup, point to yes or no for whether the start matters" with "two trays of damp sand with the same slope, a small cup on one and a big cup on the other, point to yes or no for whether the different cups matter". Keep the rest of the cell ("then a ruler strip with the edge at 0 and 4, write how far the edge moved back (invented for practice)"). This matches items.csv s02-X16 and s02.md's goal map, row 16 ("Points yes or no on equal cups").

## sec-science-grade-2-02-3: For the layer above

s02.md field 8, the sentence "Wind: wall 4 and 6, windbreak 1 and 3." Replace it with "Wind: bare 9 and 8, windbreak 3 and 4, wall 2 and 6; wind widths: windbreak 3, wall 5." Evidence: wind-trial-cards-day21.md lines 15 to 21 and d021/d022 use this set. With field 8's numbers the windbreak wins both runs and is narrower (no width is given in field 8), so day 21 could not "state each design strengths and weaknesses" (days.csv row 21) from the record.

## sec-science-grade-3-02-1: Data fixes for the lead

handbacks.csv: `17,18,s02-X17,Warm-up,0,,trace the arrow start if needed during the gap review` -> `17,18,s02-X17,On your own,2,,trace the arrow start from the object pulled in the small group` (optional; matches d017 Tomorrow and d018 On your own).

## sec-science-grade-3-02-1: For the layer above

DEFAULTS.md:6 (docs/courses/science-grade-3/DEFAULTS.md) says investigation days need "On your own at least 9 min". ENGINES.md and engines.csv (dayshape.py shape) set 5 min a day (10%) and 20% across the run. Days 17 and 18 (6 min) and 27 (7 min) meet the engine and their runs (d017-d022: 56 of 270 min; d025-d030: 79 of 270) but not the DEFAULTS wording. Exact change: "On your own at least 5 min a day and 20% across the run (about 9 a day on average)".

## sec-science-grade-4-02-4: For the layer above

s02.md U3, the paragraph after the E35 row ("Print the following verified excerpts ... quoted word for word ... (any shortening is marked)"), and field 5 day 37 ("Print two fresh excerpt cards"): sections 2.4 and 2.5 print attributed original summaries of the named selections instead (u02-4.md:219 says so openly). Owner call: either change the unit plan to "print an attributed summary of the named selection in grade 4 sentences, with title, section, URL and the public-domain line, checked against that selection and adding no claim it does not make" (DEFAULTS caps student sentences at 15 words and pages at 350), or keep word-for-word and send exit-sources-31 to -34 and assessment-sources-37 back for verbatim excerpts with marked cuts. Content of every summary matches its named section as far as this read can tell without opening the pages.

## sec-science-grade-4-02-5: For the layer above

s02.md field 5, day 37 ("Print two fresh excerpt cards") and U3 ("quoted word for word"): assessment-sources-37.md prints attributed original summaries, not excerpts. Owner call as in the section 2.4 report: allow attributed grade 4 summaries checked against the named selection, or send the card back for verbatim excerpts with marked cuts.

## sec-science-grade-5-02-4: For the layer above

s02.md field 5 formative table row 33 ("voles eat clover seeds; an introduced leaf-eating grasshopper has no predator there") and goal map row 33 ("Predicts effects on clover and voles of an introduced grasshopper with no predator") describe a different case from items.csv s02-X33 ("Meadow mice eat sedge seeds. A newly introduced owl eats mice..."). The plan, exit-33.md and d033.md print items.csv. Change s02 rows 33 to the items.csv case (or the lead changes the item). The same drift is in rows 30 (park photo against gutter screen) and 36 (squirrel against dormouse); see sections 2.3 and 2.5.

## sec-science-grade-5-02-5: For the layer above

s02.md field 5 row 36 (squirrel eats nuts) and goal map row 36 against items.csv s02-X36 (dormouse eats hazelnuts). The plan and days print items.csv; align s02 to the item.

## sec-science-grade-5-02-6: Data fixes for the lead

items.csv s02-P41-D stem: "C2 labels air and water as matter; T1 labels sunlight as energy." becomes "C1 and C2 label air and water as matter; T1 labels sunlight as energy." Then regenerate repair-sources.md.

## sec-social-studies-grade-2-02-2: Data fixes for the lead

wrongs.csv row 187, `s02-X23d,A farmer might buy a rain coat.,,,F,ties the work to the wrong condition`: the error should be `x` (no letter). A rain coat for a dry place is a wrong condition, not "a place chooses every job" (error F). Note: "no letter, ties the need to much rain, not little rain".

## sec-social-studies-grade-2-02-4: For the layer above

s02.md field 5 and days.csv row 28 check_min set item 5 to 4 minutes for nine asks (E17 to E24 and E29, all read aloud), about 27 seconds an ask for seven-year-olds. Consider "Item 5 5; Item 1 6" (the same 30 minutes). Evidence: packet-assessment.md item 5 lists nine prompts. SOFT only.

## sec-social-studies-grade-3-02-2: Data fixes for the lead

items.csv s02-P31a stem: "Clean water is free to use. Name one thing it costs to provide." -> "Water from the school fountain is free to drink. Name one thing it costs to provide." (SOFT; answer unchanged.)

## sec-social-studies-grade-3-02-6: Data fixes for the lead

items.csv s02-R9, s02-R9b, s02-R9c, s02-R10, s02-R10b, s02-R10c: code D1.1.3-5 -> the grade 1 choices and saving codes the unit 3 plan names for its readiness check (SOFT; the unit 3 plan owns the exact codes).

## sec-social-studies-grade-4-02-2: Data fixes for the lead

items.csv s02-P23-R, s02-P24-R, s02-P25-R, s02-P26-R: optional rewrite so the answer is not a copy from the stem (SOFT).

## sec-social-studies-grade-4-02-3: For the layer above

s02 field 5 and days.csv 28/29 notes: the two 25-minute finding rosters (30 x 45 s + 2.5 min) allow 5 s per desk move and give the other 29 children 25 minutes of self-checking on two consecutive days. Evidence: the arithmetic above; ours, untested. Suggest hearing the first findings during day 28 only and, on day 29, hearing only the children whose finding was flagged, giving the freed minutes to revision.

## sec-social-studies-grade-4-02-5: Data fixes for the lead

items.csv s02-E5a: add 'Why do the three countries trade?' to the stem (SOFT, key read). days.csv day 35 check_min: match the retrofit parts or clear it (SOFT).

## sec-social-studies-grade-4-03-1: Data fixes for the lead

days.csv day 42 check_min: match the retrofit parts or clear it (SOFT).

## sec-social-studies-grade-4-03-5: Data fixes for the lead

days.csv day 56 check_min: match the retrofit parts or clear it (SOFT).

