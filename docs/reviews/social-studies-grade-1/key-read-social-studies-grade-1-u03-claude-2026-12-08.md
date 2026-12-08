# Key read: social-studies-grade-1, unit 3 (Claude, 2026-12-08)

- Run: social-studies-grade-1-u03-20261208-1
- Kind: full read (ids = all), no directions file, no open points given.
- Items: 25. Solved cold: 23. Unsolved: 2 (s03-X29b, s03-E7b). Exposed: none.
- Reader: I did not write, read, review or fix any part of this unit before this run.

## Exposure

None. Before reveal I opened only my job file, packet.md, answers.csv and pages through `keyread.py view`:
d020.md, d021.md, d022.md, d023.md, d024.md, d025.md, d026.md, d027.md, d028.md, d029.md, d030.md, d031.md
(student pages only, as view shows them), packet-day30.md and cards-exit-31.md. View refused cards-exits-20-21.md,
cards-exits-22-26.md and cards-exits-27-29.md ("may print an answer"); I solved those items from the packet stems.

## Result against the keys

All 23 solved answers match their keys. Points I raised while solving and how the key settles them:

- s03-E5: I noted the summary dates only the opening and says "also" for the street work. The key already accepts
  the other two pictures in either order. No fault.
- s03-E3: I noted more than one quality fits all three leaders. The key accepts any quality each action supports. No fault.
- s03-X26: I worried a child might split safety and kindness. The stem names the one quality, care, so join or apart is
  clear. No fault.
- s03-X20: the stem says Mina sorts "beside the team". The card picture shows her at the same table, handing a box to
  a helper, so she is plainly in the team. Small (see below).

## Faults

### Blocking

1. **s03-X31a, s03-X31b, s03-X31c: two printed forms of one item.** d031.md "At home", the exit line, prints
   [[s03-X31a]] [[s03-X31b]] [[s03-X31c]] on a different story (a story-time leader, a crowded rug, two circles)
   from the classroom card (the pond walk, cards-exit-31.md). The X31a key and steps ("places heard, changed, checked
   in that order") cannot score the home form, so a home child's ordering has no key. X31c's key patches the home
   form in a sentence ("At home, an action from the rug story"); X31b's key fits both by luck. The brief's check is one
   printed form per item.
   Suggested change: at home, use the pond-walk card (drawn on scraps) with the same three asks, and drop the rug
   story and the "At home" sentence from the X31c key; or give the home exit its own item ids with their own keys.
   Stage: page (d031.md) and data (the X31c key).

### Small

2. **s03-E7: wrong-answer rows belong to s03-E7b.** E7 (ask a question) lists two M rows that describe a failed
   answer ("I like blue", "says the partner's question again and gives no answer"); E7b (answer it) has none. A teacher
   scoring E7 still has the right steps, so no score changes. Suggested change: move both M rows to E7b; give E7 a
   wrong such as a liking question (error E). Stage: data.
3. **s03-X24: wrong answer E ("What color was the stair?") belongs to s03-X24b**, the spoken question item. X24 is a
   two-choice circle. Suggested change: move the row to X24b. Stage: data.
4. **s03-X21 and s03-X21b: two wordings of the same picture.** X21's stem says the neighbors "lift the hands back on"
   (plural), X21b's says "put the broken clock hand back in place", the card shows one hand lifted. Suggested change:
   X21 stem "lift the clock hand back up". Stage: data.
5. **s03-X20: stem wording.** "sorts game pieces into three boxes beside the team of helpers" can be read as Mina
   standing outside the team, the very error A the item tests. The card picture is clear. Suggested change: "Mina
   sorts game pieces into three boxes with the team of helpers". Stage: data.
6. **s03-X31b/X31c: one spoken ask for two items.** d031.md and cards-exit-31.md ask "Name a quality this leader shows
   and one action that shows it" in one breath; the two are scored apart, which works, but a child who gives only the
   action may lose X31b for not hearing it as a separate ask. Suggested change: ask the two in turn. Stage: page.
7. **s03-X31b sample "A good leader is Rosa."** No leader in the pond walk is named; harmless as a wrong sample of error Q,
   but a name from the case would read better. Stage: data.
8. **s03-X31a, s03-X27: "so" on a check step.** The pond walk's third picture is a check, not a result; the key's
   "so everyone could use it" is fine, but children may struggle to put "so" on "checked". No score change. Stage: page.

## Held-back pages

Reveal held back cards-exits-20-21.md (X21), cards-exits-22-26.md (X24) and cards-exits-27-29.md (X28, X29). Children
hold these cards, but what the tool caught is only the correct choice printed among the choices of a circle item, as
the design needs. The spoken follow-ups (X21b, X28b) are asked with the cards covered, as the cards say. No fault.

## Full-read checks

- Rule 4 reuse: `ledger.py show social-studies --before social-studies-grade-1 --term "lighthouse"` says the
  social-studies ledger before this course is empty, so there is nothing earlier to reuse. Inside the course, "puppet"
  appears earlier only as a puppet-show crew (u01-3 d010, u01-2 belonging-sort card) and a calendar event (u02-2 d019),
  not the puppet-club case. No reused case, picture or story found; no number-only reuse noted.
- Sources: the Addams facts rest on sources.csv row 30A (National Park Service, checked 2026-11-19), whose note
  supports 1889, Hull House, Chicago, Starr, help to immigrants, cleaner streets and safe play spaces, and the "worked
  to make" wording. I judged from the row's note; I did not open the source page. The bus-monitor and puppet-club cases
  are made up and labeled so.
- Held texts: no unit 3 page other than d030.md and packet-day30.md names Addams or Hull House, and no earlier page
  prints the bus-monitor or puppet-club case.

## Unsolved

- s03-X29b: scores the child's own dictated piece; no piece was given, so a closing that goes back to it would be
  invented.
- s03-E7b: answers the partner's question; no question was given.

## Not checked, and rules

- I did not view the pictures as images (none are drawn; cards are described in text) and did not open the NPS page.
- I did not read teacher pages other than d031.md after reveal, nor the unit plans.
- Rules: I wrote answers.csv with the Edit tool as my job file says, instead of a Python csv script as the brief says.
  After reveal I used grep on a few named course and data files to check reuse and sources. No other rule broken.
