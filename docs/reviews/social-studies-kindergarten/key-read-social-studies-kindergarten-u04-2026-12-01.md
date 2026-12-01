# Key read: social studies kindergarten, unit 4 (2026-12-01)

Run: social-studies-kindergarten-u04-20261201-1. Full first read of 30 items (day 34 to 38 and day 40 exits, day 39 end items). Reader: a new Claude agent that had not seen this unit before.

Result: fail. 30 items answered; 26 solved cold, 4 exposed (s04-E2, s04-E2c, s04-E2d, s04-E2b), 0 unsolved. Nine blocking faults across 12 items (passed to close as --bad: s04-E2c, s04-E2d, s04-E1, s04-E1b, s04-X35a, s04-X35b, s04-X40e, s04-X37b, s04-E3, s04-E4, s04-E3b, s04-X40b).

## Exposure

- s04-E2, s04-E2c, s04-E2d, s04-E2b: `view` of courses/social-studies-kindergarten/u04-2/response-rows.md (linked to the E items) showed line 23, which gives each art display card's time in words: "drawing pictures yesterday afternoon, hanging the pictures today, a class visit last week, taking the pictures down next month". That is the answer to all four items, and E2b's answer word for word. A child works these out from where each card sits on the strip, not from words, so I count them as exposed. I still answered them.

Project files I opened before reveal: docs/pipeline/briefs/key-read.md; the run's packet.md and answers.csv; through `view`: u04-1/cards-exit-34-36.md, u04-2/cards-exit-37-38.md, u04-2/cards-day40.md, u04-2/d039.md, u04-2/pairs-page.md, u04-2/response-rows.md, and the student sides of d034, d035, d036, d037, d038 and d040. Helper: _scratch/l87/tmp/social-studies-kindergarten-read-u4-r1/fill.py.

## Invented records (the pages do not give a class's own record)

- s04-E3, s04-E3b, s04-E3c, s04-E4: I made up a child who chose Going to School. For s04-X40d and s04-X40e, the photograph not chosen is then Canned Goods. The key covers both choices, so a teacher can mark right and wrong against either record.
- s04-E4: I made up a claim about the sidewalk and crossing. The key's steps let a teacher score it.
- s04-E1b: the key assumes the arrangement is correct. See B4.

## Blocking faults

B1. s04-E2c, s04-E2d (data and page). Both marks are the same kind of token: "put a token on last week's event, put a second token on next month's event". A child who thinks the class visit is next month and taking the pictures down is last week puts tokens on the same two cards, so the teacher marks a wrong answer right.
- Change response-rows.md line 23 to: "Marks: circle what happens today, put a token on last week's event, put a star on next month's event."
- Change the s04-E2d stem (items.csv line 122) to: "Mark: put a star on next month's event."
- Change the s04-E2d key to: "A star on taking the pictures down."

B2. s04-E1 (page). Each set has "a strip with dot spaces for first, next and last" (response-rows.md line 14), but Making a Path has four cards (line 19). The child cannot place four cards on three spaces or mark them with first, next and last, so the task is unclear.
- Change line 19 to: "Four cards and its own strip of four spaces; the child marks one to four dots, or places label cards first, next, next, last."

B3. s04-E1 (unit plan and page). In School Library, "they return the books" can come before "they choose books": a kindergarten class often returns last week's books and then chooses new ones. The key accepts only arrive, choose, return, so a teacher would mark a sound order wrong.
- Change response-rows.md line 16 and the s04-E1 stem (items.csv line 118) to: "a class arrives at the library; they choose books; they carry the books back to the classroom."
- Change the key to "arrives, chooses books, carries them back".

B4. s04-E1b (data). The key answer is fixed: "They dug the trench" (also response-rows.md line 27). The wrong answer H, "People use the finished path", is right on the child's own arrangement if E1 put that card before the stars. So an E1 ordering error is scored twice.
- Change the s04-E1b answer (items.csv line 119) to: "Names the card just before the starred card in the child's own arrangement; in a correct arrangement that is digging the trench. An error in the order is scored in s04-E1 only."
- Change wrong answer H to: "Names a card after the starred card in the child's own arrangement."

B5. s04-X35a, s04-X35b (page; unsure, so blocking). cards-exit-34-36.md line 10 says the teacher "reads every label and prompt aloud". Line 19 describes the cards as "a climbing rope hung long ago", "a gym class last week" and "a new floor mat coming next week". If those labels are read, the answer is given away. The day 39 cards rule this out ("no time words"); these do not.
- Add to line 19: "Read only the event names aloud (a climbing rope, a gym class, a new floor mat), never their time words."

B6. s04-X40e (data). The key answer, "It helps us learn about that place and that day only, not about everyone", has no learning in it, so a teacher following it would credit a bare limit. Its second step, "bounds the claim to that place and day", scores something the question does not ask.
- Change the answer (items.csv line 117) to: "Says what the clue shows then: Canned Goods, food was stored on shelves there; Going to School, these children walked to school with lunch pails. Does not say everyone did it."
- Change step 2 to: "does not say it shows everyone".

B7. s04-X37b and s04-E3 (data). The steps "bounded to these children, this bus, this day" (X37b, items.csv line 108) and "keeps it to that photograph" (E3, line 124) require the child to state a limit the question does not ask for. A sound answer such as "Children rode a bus to school long ago" could be marked not yet. The limit is asked in s04-E3c.
- Change both steps to: "does not say all children or everyone did it".

B8. s04-E4 (data). The step "one thing that stayed" scores again what s04-E3b already scores ("a continuing purpose"), so one miss costs the child twice.
- Change the E4 step (items.csv line 127) to: "one thing that stayed, recorded here but scored in s04-E3b".
- Or drop "what stayed" from s04-E3b and score it only in E4.

B9. s04-X40b (page). The key requires "on the next month part of the strip". cards-day40.md line 31 never says the strip has a next-month part, so the teacher cannot score the second step.
- Change line 31 to: "a dated record of a school music show next month on a calendar strip marked last month, this month and next month, with today's marker."

## Small faults

- s04-E2b (page and data): the prompt says "drawing session", but the event read aloud is "drawing pictures". Change response-rows.md line 23 and items.csv line 123 to: "When did the class draw the pictures? Use a time word."
- s04-E2 (page): response-rows.md line 10 says "the teacher reads the strip's labels aloud", but the E2 stem says "reads only the event names". Change line 10 to: "the teacher reads only the event names aloud."
- s04-E2 (data): the key answer holds a teacher note that does not belong to this item ("The day 36 log, revised on day 38, is the earlier evidence..."). Change it to: "Circles hanging the pictures, on today's marker."
- s04-E3 and s04-X40d (data): the key and sample name "the jars and cans" and "the jars", but pairs-page.md line 14 says not to name jars or cans unless the child can see them. Change both to: "the stored food on the shelves".
- Ledger (rule 4): beans are used here (day 36 exit, cooking) and again in unit 6 (Mina grows beans). The stories are different and only the object repeats, so this is small and belongs to unit 6.

## Matches

The key and my cold answer agree on every other item: X34a to X36c, X37a, X37c, X38a to X38c, X40a, X40c, X40d, E1 (in substance), E2 to E2b (exposed), E3b, E3c and E4. For X37c, my answer gave both the dated record and how the bus and clothes look. The key credits the record and rejects looks alone, which is fair for the day goal.

## Checks after reveal

- Rule 4: I searched the ledger (`ledger.py show social-studies --before social-studies-kindergarten`) for caterpillar, beans, gym, school bus, wood stove, chair, mitten, library, nest, trench, art display, Lange, Vachon, Pie Town, music show and blocks. I found no reused case, picture or story, only the beans object noted above.
- Sources: sources.csv has rows 37D (Lange), 39B (Lee) and 39C (Vachon). I opened no source page. I only judged what the photographs show (the bus, the stored food, the lunch pails); a browser check of the three Library of Congress prints is still needed, mainly whether jars can be seen in 39B.
- Held cases: a grep of the course folder finds Dead Ox, Norris, Vachon, art display, Lost Mitten, chair cart and music show only on their own check pages and on d039 and d040. No earlier day prints them.

## Not checked and rules

- I did not view the teaching pages (sheets, read-alouds, then-and-now chart) or check the day goals beyond what reveal showed.
- My own errors: none found.
- Rules broken: none. I ran no git, record, settle or accept, and edited no course, data or plan file.
