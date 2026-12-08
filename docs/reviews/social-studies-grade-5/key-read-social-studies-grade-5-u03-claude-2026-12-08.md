# Key read: social-studies-grade-5, unit 3 (Claude, 2026-12-08)

Run: social-studies-grade-5-u03-20261208-1. Full read (ids = all, no directions file, no open points).
Items: 43. Solved cold: 43. Unsolved: 0. Exposed: 0.

Reader: a new cloud Claude worker that had not written, read, reviewed or fixed any part of this unit.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: the job file, packet.md and its pictures, answers.csv, and these pages through
`keyread.py view`: u03-1/ohio-exit.svg (X28), u03-1/d028.md (X28), u03-1/nation-notes.md (X28, Q3a),
u03-1/question-board.md (X27a, X27b, Q9a, Q9b), u03-1/cause-chain.md (X29a, X29b, Q3b), u03-2/d031.md (X31),
u03-2/power-notes.md (X31, Q4a, Q4b), u03-2/policy-cards.md (X30a, X30b, Q3c), u03-2/action-cards.md (X32a, X32b,
Q5), u03-3/d033.md (X33), u03-3/fresh-slips.md, u03-3/component-records.md, u03-3/evidence-display.md,
u03-3/portrayal-notes.md, u03-4/d036.md (X36), u03-4/siege-exit.svg (X37a, X37b), u03-4/fresh-slips.md,
u03-4/resistance-strips.md (X36, Q5), u03-4/action-inventory.md (X38a, X38b, Q6a, Q6b, X39b, Q7b),
u03-4/route-record.md (X37a, X37b, Q5), u03-5/locator-exit.svg (X39a), u03-5/navigation-notes.md (X39a),
u03-5/locator-end.svg (Q7a), u03-5/d040.md (X40), u03-5/d041.md (X41).

After reveal I opened AGENTS.md, u03-3/d033.md (full), u03-3/exit-masters.md, u03-4/exit-masters.md and the
d030.md teacher page, each to settle a point below.

## Comparison

Every answer agrees with its key. No mismatch is the key's error or mine. Notes on close calls:

- X28: the key adds "location alone cannot establish allegiance", but its steps are only rivalry plus Native agency,
  so my answer scores. Agrees.
- X29b: the key names "Native resistance", which no student page gives, but its step accepts "protection" (land
  abuses, security), which the page does give. Agrees.
- Q1: the key wants audience and purpose clues for each source. My notes gave them in looser words. Agrees.
- Q9b: my idea ("the right thing") is not the key's sample idea, but the accept clause covers it. Agrees (see small
  fault 6).

## Faults

### Blocking

1. **s03-X30a, the answer is given away (data/page, from the section plan).** The day 30 student page prints the named policy
   cards on Side 1 (Tea Act, 1773: special selling terms; duty retained; Sugar Act, 1764: customs revenue and
   enforcement; and so on). The Exit box on Side 2 of the same sheet prints notices A to E with the same years and
   almost the same descriptions. The teacher page says to uncover the Exit box, but nothing tells the class to fold
   away or collect Side 1. So naming each Act is just matching the year, by looking. The item's practice column says
   "independent first encounter", and policy-cards.md itself says "Do not turn this into unnamed-notice matching".
   Suggested change: in d030's Exit ticket step, add "Collect or fold away Side 1 before uncovering the Exit box", or
   move the named cards onto policy-cards.md and collect it first. Another possible fix: drop the year from each
   notice so the child has to decode the description.

### Small

1. **Half slips without item marks (page, section run).** u03-3/exit-masters.md and u03-4/exit-masters.md print the
   half slips for X33, X34a/b, X35a/b, X36, X37a/b and X38a/b, but carry no `[[id]]` marks. The packet therefore listed
   no printed page for X33, X34b, X35b, X36, X37b and X38b, and keyread cannot link those slips: a later change to them would send no
   item back. Children do get the printed stems, so this is not blocking. Also, both files have `piece: opener` in
   their front matter. Suggested change: add an `## Items` block with the marks, as u03-5/exit-masters.md has, and fix
   the piece kind.
2. **One item printed twice (page).** The half slips for days 27, 29, 30 and 32 in u03-1 and u03-2 exit-masters print
   the "a" item as well as the "b" item, but the day page already prints the "a" item in its Exit box. d030's teacher page
   says "s03-X30b alone on a half slip". The same is true of days 34, 35, 37 and 38. A child may answer the "a" item twice.
   Suggested change: put only the "b" stem on each half slip, or say once which form is used.
3. **Printed forms that differ (page).** X39b: d039 says Adams "seeks colonial unity" and Wheatley "asks for
   deliverance"; the exit card leaves out unity and says "demands". X40 and X41: on the exit-masters cards, each
   source's attribution runs into the previous line ("...until repeal. Hillsborough to governors, April 1768."), and
   the cards drop the apostrophes ("Massachusetts opposition letter", "kingdoms commercial", "soldiers linen").
   Suggested change: copy the d0xx Side 2 wording onto the cards exactly, with one source on each line.
4. **X39a and Q7a: the locating task is only matching (unit plan).** The printed reference names each site with its
   street, and the panels are labeled by street. This is already covered by the unit's not-yet-seen rule: the key
   keeps the authentic 1770s map part as not yet seen, pending a browser check. Logged only. Suggested change: when
   map access opens, use a real map in which the child finds the streets.
5. **X28 wording (page).** The stem says "the Native allies' independent aims", but the exit card warns that "Nation
   names are not allegiance labels". Suggested stem: "Explain the mapped conflict and Native nations' own aims."
   Also, the key's evidence list cites delawarenation-nsn.gov (the Delaware Nation), but the card and the credits
   attribute the content to the Delaware Tribe of Indians (delawaretribe.org). Those are two different nations.
   Suggested change: cite delawaretribe.org in the key's source row.
6. **Q9b key sample (data).** The sample idea "authority" is not a word in the printed question ("When is breaking a
   law the right thing to do?"). The accept clause saves scoring, but a teacher could expect "authority". Suggested
   change: use "the right thing" or "breaking a law" as the sample idea.
7. **Q7b wording (page).** In "P's figure's influence", a grade 5 child may read "figure" as the picture rather than
   Revere. Either reading leads to an answer the key accepts. Suggested stem: "Explain how Revere's print could
   influence viewers."

## Step 6 checks

- Rule 4 (reuse): `ledger.py show social-studies --before social-studies-grade-5` for Charleston, Parker, Barker,
  Franklin, Hillsborough, basket, Wheatley, Revere, Boston Massacre and Attucks. "basket" appears in kindergarten and
  grade 2 as different stories, and the readiness price case is generic. Wheatley in grade 3 is a different fact
  (arrival and enslavement, one line). Grade 3's Revere House row is about schooling 1635 to 1645. I found no reused
  case, picture, story or numbers.
- Sources: I opened no source web pages. Every historical fact (Ohio claims, 1763 debts and the Proclamation, the
  Act dates, the Penn charter, the Boston 1768 vote, the Virginia 1764 petition, the Charleston 1769 agreement, the Port
  Act, Franklin's 1766 testimony and the repeal, the Suffolk Resolves, the 1775 to 1776 battles, the Parker and
  Barker accounts, Wheatley's 1774 letter) I only judged against the credits printed on the pages. Browser check: the
  authentic 1770s Boston map part of X39a and Q7a, as the keys say.
- Held material: no day page that I saw prints a held passage, picture or case before its check. The exit sources
  appear only in covered Exit boxes or on exit cards.

## Not checked, and rules

- I did not open data/plans, items.csv, wrongs.csv, key-u3.md or the unit plan beyond what reveal.md showed. I did
  not check day-goal timing or minutes.
- I did not open map-access.md (it was not offered to `view`).
- Linked teaching pages (nation-notes, cause-chain, power-notes and others) to end items as background. They are not
  printed sheets for those items.
- Rules: the job file says to open files with the Read tool. I used `keyread.py view` (allowed) and one `ledger.py
  show` loop that filtered its output with grep and head. That step broke no blind rule, since it came after reveal,
  but it went beyond "the ledger.py show filter" alone.
