STATUS: PASS
Line: section social-studies-grade-3 7.5 (trusted final read)

Read cold, in full: the section plan docs/courses/social-studies-grade-3/u07-5.md and its 6 pieces (opener, sheets-day158, cards-exits-158-160, key-exits-158-160, packet-day159, key-day159), against s07.md as changed by the layer-above pass, days.csv rows 158 to 160 (with check_min), the s07 item rows, and sources.csv U7B, U7F, U7H, U7M, U7S and U7V. As found, the section failed on eight FIRMs, all fixable inside it. The plan still sent Massachusetts classes to a non-Boston edition. Map A's note still described Boston's harbor trade, though Q2b now asks why Springfield grew. The plan merged E158 and E158b into one two-part ask. The Bus Card's dates contradicted the unit plan and let a right answer to E160c go uncredited. Card D's case was not the unit plan's Q4 case. Cards B and C had no source labels. The day 160 groups ran over their 15 minutes. All are fixed; the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-5.md:14 | FIRM | contradicts layer above | "A Massachusetts class takes a non-Boston edition of B and C"; s07 field 5 B and C now says every class takes the Boston edition until the regional editions exist | Done: "Until the regional editions exist, every class takes the Boston edition of B and C, reserved from teaching." |
| packet-day159.md:16; key-day159.md:12; u07-5.md:133 | FIRM | stimulus cannot support its item; contradicts layer above | The note on A described Boston's harbor trade and forced sugar labor, but s07-Q2b asks "Why did Springfield grow where it did?" and s07 A names a Springfield note (U7V). The key's card note credited the forced-labor detail for Q2b, and the plan's still-to-make list said "trade note" | Done: the note now reads, in our words with U7V cited, that Springfield is on the Connecticut River, small streams could turn mill wheels, the United States chose it for an armory in 1794, and skilled workers came for the jobs. The key card note names the two steps (place, work); the plan says "Springfield growth note, U7V" |
| u07-5.md:29, 78 | FIRM | copy of data not word for word; two asks in one | E158 was quoted as one two-part question; items.csv has E158 ("Name one rubric criterion you worked on when you changed your work.") and E158b ("Write the change you made.") | Done: plan quotes both items with their keys and wrongs; day 158 exit reads "E158 and E158b" |
| cards-exits-158-160.md:20; u07-5.md:30 | FIRM | contradicts layer above; a right answer the key misses | The card had the library (1930) before the route (1940). s07's day 160 task has a route from 1930 to 1960 with a library opening beside its stop in 1940. With the library first, "the route cannot be a cause; the library came first" is a fair answer to E160c that the key does not credit | Done: card and plan now say the route runs 1930 to 1960 and the library opened beside one of its stops in 1940, its band running 1940 to 1990. E160's key (1940 to 1960) holds |
| packet-day159.md:40 | FIRM | contradicts layer above | Card D said only "Some photographs have no label"; the unit plan's and the plan's Q4 case is "Our school history display leaves out workers" | Done: "A made-up school keeps a history display of old photographs. It leaves out workers: the photographs of workers have no labels." (The keys for Q4 to Q4c fit as they stand) |
| packet-day159.md:22-28 | FIRM | unsourced card; contradicts layer above | s07 says the withheld packet's source labels "retain maker, date, audience and purpose", but cards B and C had none. C lacked the speaker and the recording date it needs to separate recorded from remembered time | Done: B labeled from the NPS pages (U7F, U7H); C labeled "Eva Bisceglia, a recorded interview, 1997 ... (U7S; facts to check against the audio)" |
| u07-5.md:99 | FIRM | cannot run in its minutes | Four groups × (3.5 min + 0.5 min move) = 16 minutes in a 15-minute part | Done: "about three minutes with a half minute to move (four groups, 14 minutes)" |
| packet-day159.md:22 | SOFT | thin card | Card B lacks the charter and John Peters (free grocer) cards that s07 B lists, so free workers appear only through Hayden | Make them with the Boston edition |
| u07-5.md:86 | SOFT | adds a requirement | The plan's Q1 line says "one of them workers"; s07-Q1 and its key accept any two supported groups | Drop "one of them workers" |
| u07-5.md:91; packet-day159.md:62 | SOFT | inconsistent wording | The unscored reflection says "do differently" in the plan and "still want to know" in the packet | Pick one |
| sheets-day158.md:14-16 | SOFT | sheet thinner than plan | The retry sheet leaves out the vote step that R8b scores and the fresh book-name question; the teacher runs both from the plan | Add "Vote after everyone has spoken." and the question |
| key-exits-158-160.md:12, 20 | SOFT | key wording | "For E158b, a so line is one such added line" is unclear; E158's wrong "I left it as it was" (E) does not fit a "name a criterion" ask | Clarify the note; refile the wrong (wrongs.csv, above) |
| cards-exits-158-160.md:10; packet-day159.md:10 | SOFT | label wording | Pieces print "made up, for practice"; s07 says "invented for practice" (course-wide, already on the layer-above Later list) | Settle course-wide |

Counts: 7 FIRM, 6 SOFT.

Items whose printed task or key changed: s07-E160, s07-E160b and s07-E160c (Bus Card stimulus dates); s07-Q4, s07-Q4b and s07-Q4c (card D case); s07-Q2b (the note on A it reads from). s07-Q1, Q1b, Q1c and Q3 got source label lines on cards B and C, with no content change. No stem or key text changed.
For the layer above:
- s07.md goal map row 158 says "Names a criterion and writes their own change to a new made-up line", but row 158's prompt and items E158 and E158b ask about the child's own revised work. Change the exit shape to "Names a criterion and the change made in their own revised work".
- wrongs.csv s07-E158: "I left it as it was" (E) does not answer a "name a criterion" ask. Refile it as error x, "no criterion named", or move it to E158b.
For the layers below:
- d159.md and its teacher notes: the note on A is now Springfield's growth (U7V), not Boston's harbor; card D now says the display leaves out workers; cards B and C carry source labels. Check d159 for Boston, card C and Q5c, as the layer-above pass listed.
- d160.md: the Bus Card dates are now a route from 1930 to 1960 and a library from 1940 beside its stop.
- Day 120's s05-S1 to S8 are not printed on d120 yet (gate printday and lesson FAIL-NEW lines; not this section's fault).

Checked:
- Plan fields against UNIT-PLAN.md; days, kinds and minutes against days.csv check_min (159: 2+9+6+3+4+8+8 = 40; 158: 5+15+10+8+2 = 40; 160: 5+15+10+10 = 40, groups now 14 of 15).
- Day 158 observation: five groups × 2 min = 10; 6 children × 20 s = 2 min.
- Every built key against the item rows; packet stimuli against the items they serve; card facts against U7F, U7H, U7S, U7V and U7M.
- Sensitivity: enslaved people written as forced; no status or family questions; Native nation in the present tense; group scores never given to a child.
Not checked: day files.

The read found 7 FIRM. Fixed and re-checked:
1. u07-5.md:14: the edition sentence now matches s07.
2. packet-day159.md: the note on A is rewritten for Springfield from U7V; the key-day159.md card note (outside the built block) and u07-5.md:133 match.
3. u07-5.md:29 and 78: E158 and E158b are quoted separately, word for word.
4. Bus Card dates in cards-exits-158-160.md and u07-5.md:30 now match s07.
5. Card D in packet-day159.md now gives the unit plan's case.
6. Source labels added to cards B and C.
7. u07-5.md:99: day 160 groups are three minutes each plus moves, 14 minutes.
Checks: unitplan.py check: PASS for u07-5.md. plan.py check: only shape-note FAIL lines for days 158 and 160, which are in the stored baseline and unchanged by this read. printday.py and keypages.py check: no FAIL naming this section. gate.py: no new failing line from this section and no "changed upstream" line. The only FAIL-NEW lines are the known day 120 s05-S1 to S8 lines, so the gate exits 1. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:7.5": {"courses/social-studies-grade-3/u07-5/cards-exits-158-160.md": "4d4e4308899c56a1", "courses/social-studies-grade-3/u07-5/key-day159.md": "47f3b096bebf5218", "courses/social-studies-grade-3/u07-5/key-exits-158-160.md": "9f9389ad08c1faa0", "courses/social-studies-grade-3/u07-5/opener.md": "0db3a2e2c73db08a", "courses/social-studies-grade-3/u07-5/packet-day159.md": "f34089aed0082098", "courses/social-studies-grade-3/u07-5/sheets-day158.md": "c3586aaabdede4b3", "docs/courses/social-studies-grade-3/u07-5.md": "63b2536016a1b2f9"}} -->
