# Key read: social-studies-grade-3, unit 7 (cold, full read)

Reader: Claude (cloud), 2026-12-08. I did not write, read, review or fix any part of this unit before this read.

- Run: social-studies-grade-3-u07-20261208-1
- Items: 59 (ids = all). Directions file: none. Open points given: none.
- Solved cold: 56. Unsolved: 3 (s07-Q5, s07-Q5b, s07-Q5d). Exposed: none.
- Class data and folder records (E158, E158b, P153d, Q5c, R1 to R8c) were solved with made-up samples, each labeled
  "Sample for checking keys only. Not class data." in answers.csv.

## Exposure

None. No answer was seen before reveal.

Files opened before reveal: the job file /tmp/ss-sec/g3-key-u7.md (which holds the brief), packet.md, answers.csv, and
these pages through `keyread.py view` (each linked with `--for` to every item that uses it): u07-1/d141, d142,
cards-day142, d143, cards-day143, d144, cards-day144, d145, cards-day145; u07-2/d146, cards-day146, cards-day147, d148,
strip-day148; u07-3/d149, sheet-day149, d150, notes-day150, d151, template-day151, d152, card-day152;
u07-4/cards-day153, d154, d155, d156, d157, sheets-days154-157; u07-5/d158, sheets-day158.

After reveal I opened: reveal.md, AGENTS.md, courses/social-studies-grade-3/u07-5/packet-day159.md, d158.md, d159.md
(first 60 lines), d160.md, and data/plans/social-studies-grade-3/sources.csv (lines 1 to 70 and 150 to 191).

## Blocking faults

1. **s07-Q2 (page, packet-day159.md): the child's packet gives the answer away.** d159 prints packet-day159 for every
   child ("Per child: ... the assessment packet, map A, cards B to E (packet-day159)"). The Map A paragraph of that
   file says Buell's map "shows Massachusetts and present Maine together", which is the Q2 key. The same file also
   carries teacher lines (source notes, "source to check", the Packet E look-for "a mill hiring weavers").
   Change: split packet-day159 into a child print (map A title and date, the note on A, cards B to D, the printed
   Packet E record) and a teacher page holding the map description, sources and the Packet E look-for.
   Also on Q2: sources.csv U7B says nobody has inspected what Buell's 1784 sheet shows ("rests on U7M, not on a
   description of the sheet"). Q2 is solvable only if the printed crop really shows Maine as part of Massachusetts.
   Browser check: open the Library of Congress sheet, record in U7B what the crop shows and how Maine is labeled.
2. **s07-Q5c (and the whole Q5 set; day page d159.md): the teacher script calls Packet E made up.** d159 says "Say
   that card D and packet E are made up" and "Read packet E once ... it is made up." packet-day159 says Packet E "is
   never made up: a claim about our community rests on real evidence." Children told the evidence is invented are
   asked to build a real claim from it. Change: in d159, "Say that card D is made up" and "Read packet E once; it is a
   real record from our town." (Q5, Q5b and Q5d are the same fault but sit in `--open`, as I left them unsolved.)
3. **s07-R2 (data, key): the steps and the sample disagree.** The steps are "the nation named | a fact from the
   page". The right sample, "The page says its people are still here.", names no nation, and the stem only asks what
   the page says about its people. A teacher could take a step from a right answer. Change: drop "the nation named"
   from the steps, or add "Name the nation." to the stem and make the sample name it.
4. **s07-E160c (data, key): the key needs two kinds of record.** The steps are "route evidence | library evidence".
   One linking record (library visitors saying they came by bus) is the best evidence, but under these steps it
   earns only one. Change: answer "evidence that people rode the route to reach the library, such as route and
   library records or visitors saying they came by bus"; steps "evidence that links riding to library visits".
5. **s07-E160b (data, key): the key scores a word the item does not ask for.** The stem already says "may have
   helped". A child who writes "people could get off right at the library, so the walk was short" answers it, but the
   "may or could" step can still take a step from a right answer if the child leaves out the word. (I was unsure,
   so I count it as blocking.) Change: drop the "may or could" step and keep the overclaim ("made everyone go") as
   the wrong answer, or make the stem ask "Use may or could."

## Small faults (logged, not in --bad)

- **Two printed forms of the day 159 asks (page).** packet-day159 repeats Q1 to Q5 in other words than the answer
  sheet: Q1b "one of your groups" against "a group you named", Q2 and Q3 without "Map card A" or "Cards B and C".
  Change: remove the Q lines from the packet, or copy the item stems word for word.
- **s07-R8c "Action record" (page or data).** sheets-days154-157 gives the name "action record" to the day 156 frame
  (made, user, expected, limit). That frame has no "seen" or "still unknown" column, and the split is on the day 157
  three-column sheet. d158 calls days 155 to 157 together the action record. Change: R8c stem "Day 157 sheet, revised"
  or rename the frames.
- **s07-E153b (data):** the wrong answer "I could stand in the shade by myself" is impossible because the card says
  no shade is near the stop. Change: "I could wear a hat" (one person, not a group).
- **s07-E158b (data):** wrong answer I ("The claim still names two sources and no details") describes an unchanged
  claim, not a change the child wrote. Change: "I copied the note" (matches the sample and the d158 Tomorrow note).
- **s07-Q5 (data):** the step "people beyond founders" scores a position. A claim of founders and workers passes and
  "only the founders" fails, which fits the unit's misconception A. Log it only.
- **s07-Q2 (unit plan):** the same case (Massachusetts once took in Maine) is taught on day 143 with Carleton's 1798
  sheet, so Q2 can be answered from memory without reading map A. Change: no fix needed if the plan accepts recall.
  Otherwise ask a map-reading detail of Buell's sheet.
- **Day 159 goal against the check (unit plan or section plan):** the goal lists "an interview excerpt and a
  photograph", "two questions about a person" and "a prediction for each". The check has no photograph item, one
  question (Q3) and one prediction (Q4c). Change: adjust the goal or add the asks.
- **E144 (page):** the card is called "Cask Lake Note", but the note never mentions a lake. Only the child's claim
  does. It is still solvable. Change: add "Cask is by a lake."
- **Reuse inside the unit (UNIT-PLAN rule 4, page):** a 1912 bakery appears twice (Mill Street Card on d147 and
  Ada Lin on E150), and Tomas Reyes is a baker on d149. Libraries appear on d146, E149 and E160. A ferry appears on
  the d148 strip and on d158. A bus stop appears in E153 and E160. These are objects and settings, not whole cases.
  Change: vary one of each pair, starting with the 1912 bakery, where both the date and the object repeat.
- **Tool (keyread.py pack):** packet.md showed packet-day159 without its "Packet E" section and said "0 pages held
  back". It did not list the missing section anywhere. The lead could not see that the reader would be missing E.

## Matches

All other items matched their keys: E141 to E157, E158, E158b, E160, Q1, Q1b, Q1c, Q2b, Q3, Q4, Q4b, Q4c, R1, R2b,
R2c, R3, R3b, R4, R4b, R5, R5b, R6, R7, R8, R8b, R8c, P153d. Each one asks for what full credit needs, and the listed
wrong answers cannot earn credit.

## Step 6 (full read)

- Ledger: `ledger.py show social-studies --before social-studies-grade-3 --term "tram"` printed "the
  social-studies ledger is empty so far". I could not check reuse across courses. Reuse inside the unit is listed
  above.
- Sources: I read the sources.csv rows only; I opened no web page.
  - U7V (Springfield, Q2b), U7M (Maine part of Massachusetts until 1820), U7Q and U7R (day 145 cards), U7F and U7H
    (card B) and U7W and U7U (day 153) support the facts printed.
  - U7F, U7H, U7W and U7U record only "page opened" with a short summary, so I judged those facts and did not check
    them.
  - Card C rests on U7S, an unedited machine transcript marked "facts to check against the audio". Browser or audio
    check.
  - Map A (U7B) is a browser check (blocking fault 1).
  - The day 143 Carleton item page (U7C) refused a read and is a browser check.
  - U7N (nation page) holds no fact on purpose.
- Held material: card B, card C, map A and Packet E appear on no teaching day I viewed. Day 143 does teach the Q2
  fact (small fault above).

## My own errors, unsolved items, what I did not check, rules

- Unsolved: s07-Q5, s07-Q5b, s07-Q5d. Packet E was not in packet.md, and the job gave no sample record.
- s07-Q5c was solved with a sample interview. The class interview and the nation page are teacher-supplied.
- I did not see map A, the class interview, the nation page or the rubric look-fors. Folder items were solved from
  samples only.
- I did not open key files, items.csv or wrongs.csv; the key text is from reveal.md only.
- I did not read the rest of d159 (past line 60), the unit plans or the day 147 student page's teacher half.
- No rule broken that I know of.
