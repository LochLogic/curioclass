# Key read: social-studies-grade-2 unit 6, named items (Claude, read 2, 2026-12-08)

- Run: social-studies-grade-2-u06-20261208-2
- Items: 12 (s06-X74b, s06-E5, s06-E6, s06-E8, s06-E9, s06-E10, s06-E11, s06-E12, s06-E13, s06-E14, s06-E15, s06-E20)
- Solved cold: 12. Unsolved: none. Exposed: none.
- Kind of read: named items (recheck). Of step 6, only the open point's rule 4 ledger check was done.

## Exposure

None. Before reveal I opened only: the job file /tmp/ss-sec/g2-key2-u6.md, packet.md, answers.csv, and through
`keyread.py view` (with --for): u06-3/packet-assessment.md, u06-1/cards-exits-72-75.md, u06-1/d074.md,
u06-1/cards-tellers-73-74.md, u06-1/d075.md, u06-1/blank-interview-sheet.md, u06-1/cards-fact-day-75.md,
u06-1/cards-culture-chart.md, u06-3/cards-exits-79-81.md (--for none), u06-2/cards-bag-or-person.md, u06-3/d079.md,
u06-3/cards-odel-day-79.md, u06-2/cards-town-day-78.md. No PNGs were named; the art is described in words.

Rule note: I read AGENTS.md during an earlier run (unit 2) in this same session, so it was open before this run's
reveal. It holds no unit 6 content. I did not write, read or fix any part of unit 6 before this run.

## Comparison

All twelve answers match the keys in kind. s06-E5 and s06-E6 were solved with a made-up sample labeled "Sample for
checking keys only. Not class data." Differences:

- s06-E10: for M I gave "her full name or the town's name", which the card's own caption says are not given. The
  key's list (feelings, neighbors' words, other family members) does not name these, though its step ("names one
  thing the chosen source does not give") would credit them. Small fault below.
- s06-E15: I gave "their home got a Canadian rug and a French name for the parlor" and noted M has no line where the
  town changed. The key gives "the mills gained a worker, or the town gained a family that spoke French". Ambiguous
  item: blocking fault below.

## Faults

### Blocking

1. s06-E15, with s06-E14 scored beside it (stage: page and data; Memory M and the two items' keys). Memory M has no
   line in which the place or its people change because of the family; every line is about the family changing or
   keeping things in its own home. The key's answers are inferences, and its sample "She worked in the town's cotton
   mills" is the same fact the s06-E14 key credits as a change in the newcomer ("she began work in the cotton
   mills"), so one line earns two items. A child may also give the rug or le salon (a change to the family's own
   house) and it is unclear whether that is "the place". Suggested change: either add to the retelling a line the
   source supports in which the family gives something to the town or neighbors, and key E15 on that line only; or
   reword E15 to "Say one thing the family brought to their new place" and key French / le salon / the rug. In either
   case drop mill work from one of the two keys.
2. s06-E5 and s06-E6 (stage: page, u06-1/blank-interview-sheet.md; section plan for what day 80 scores). Both score
   "the child's day 75 record", but the day 75 question and follow-up are spoken in the round. The sheet keeps one
   "My own question about the move" line and one "My follow-up question" line, used on days 73 and 74 too ("day 73
   questions; day 74 answers and a revised question"), and nothing records which topic was the child's. So the
   teacher cannot tell from the kept record what the child asked on day 75 or for which topic. Suggested change: add
   to the sheet "My topic (circle): where, how, why, when" and two lines "The question I asked on day 75" and "My day
   75 follow-up question", or a teacher tick column for the round. I did not check whether the day 75 work had written
   feedback and a chance to revise before day 80 (UNIT-PLAN field 5).

### Small

1. s06-E10 (data): add "her full name or the town's name" to the M answers, since the card prints that they are not
   given.
2. s06-E20 (page): the stem is two questions plus a naming task in one long sentence for grade 2. Suggested change:
   read it as three short asks: "Do people change the new place more, or does the place change them more?" "Say your
   claim." "Name M or P and one thing it shows."
3. Ledger (data): the day 80 row says Photograph P shows children "carrying groceries"; the child caption says "a
   sack", and the s06-E10 key credits "what was in the sack" as something P cannot tell. Suggested change: make the
   ledger row say "a sack" so the two agree.
4. Objects recur inside the unit, not whole cases: a rug in the day 77 exit (the cook's rug) and in Memory M; a library
   in the day 76 exit memory and in Memory M; the day 81 exit "weaving memory" echoes M's weaving after the check.
   No story or case is reused, so this is reported, not a fault for rule 4.

## Open point (rule 4, the replaced day 80 memory and photograph)

I read docs/courses/UNIT-PLAN.md rule 4 and ran `ledger.py show social-studies --before social-studies-grade-2`
with the terms mill, French, New Hampshire, Wolcott, rug, wove, sack, Canada, memory, library and snow. The new Memory
M (Mrs. L., Victoria Langlois, New Hampshire mill town, late 1930s) and Photograph P (Marion Post Wolcott, Berlin, New
Hampshire, about 1940) appear only in their own day 80 rows. No earlier unit or course uses them. Earlier mills (grade 2
u03-3 Mill Card, u07-2 Reedmark) are invented, different cases. Kindergarten used other photographers' 1939 government
photographs (Russell Lee), not this one. Only single objects recur (small fault 4). I found no reuse that breaks rule 4.

## Own errors, unsolved, not checked, rules

- Own errors: none that changed a match; my E10 and E15 answers differ from the key's wording as above.
- Unsolved: none.
- Not checked: source rows for Memory M, Photograph P and the Oneida card (step 6 is for full reads); whether the
  Oneida card's words match the nation's pages (browser check if needed); the frame items s06-E16, E17, E19 printed
  on d080.md; whether day 75 work got written feedback before day 80.
- Rules: answers.csv was filled with the Edit tool as the job file says, not Python's csv module. AGENTS.md was read
  before this run's reveal (see Exposure).
