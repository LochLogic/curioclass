# Key read: social-studies-grade-2 unit 2, named items (Claude, read 2, 2026-12-08)

- Run: social-studies-grade-2-u02-20261208-2
- Items: 10 (s02-X18c, s02-X20c, s02-X24d, s02-X26, s02-X29b, s02-E1, s02-E4, s02-E26, s02-E27, s02-E28)
- Solved cold: 10. Unsolved: none. Exposed: none.
- Kind of read: named items (recheck), not a full read, so step 6 (ledger reuse, source rows, held passages) was not done.

## Exposure

None. Before reveal I opened only: the job file /tmp/ss-sec/g2-key2-u2.md, packet.md, answers.csv, and these pages
through `keyread.py view` (with --for): u02-1/d018.md, u02-1/d020.md, u02-1/cards-exits-17-20.md,
u02-1/cards-globe-prompts.md, u02-1/cards-feature-pack.md, u02-1/cards-ocean.md, u02-1/cards-atlas.md,
u02-1/cards-world-outlines.md, u02-3/cards-exits-24-25.md, u02-3/d024.md, u02-4/cards-exits-26-27.md, u02-4/d026.md,
u02-4/d029.md, u02-4/blank-self-check-strip.md, u02-4/cards-fresh-tasks-day-29.md, u02-4/blank-response-page.md,
u02-4/d028.md, u02-4/cards-claim-detail-source.md. The session also loaded the repository CLAUDE.md automatically
(two lines pointing to AGENTS.md and docs/HANDOFF.md); I did not open either before reveal. AGENTS.md was read after
reveal. No pictures (PNGs) were named by the packet or views.

## Comparison

All ten answers match the keys. Notes per item:

- s02-X18c: north. Matches. Taught by the atlas South America label. No fault.
- s02-X20c: matches (homes, food, rain). The key also credits ships carrying goods people need and ocean air; my
  answer was narrower on ships (my error, not the key's). The key's breadth is fair: people are living things.
- s02-X24d: physical. Matches. No fault.
- s02-X26: fish home. Matches.
- s02-X29b: matches in kind (made-up sample: "Sample for checking keys only. Not class data."). Fault below.
- s02-E1: AA to GG, Egypt unused. Matches.
- s02-E4: Pacific 1 and 6, Atlantic 2, Indian 3, Arctic 4, Southern 5. Matches.
- s02-E26: a card-shown reason (made-up sample). Matches.
- s02-E27: Coast and Ridge. Matches. Fault below.
- s02-E28: Curio Class. Matches.

## Faults

### Blocking

1. s02-X29b (stage: data, the item's steps). The steps score two things: "names a part | says what is now the same
   or different". The spoken ask only asks "Which part of your day 28 answer did you fix or check today on your
   strip?" A child who names a part and stops loses the second step for something not asked. Suggested change: either
   drop the second step, or change the spoken ask (cards-fresh-tasks-day-29.md and the item stem) to "Which part of
   your day 28 answer did you fix or check today, and what did you find?"
2. s02-E27 (stage: page, u02-4/packet-assessment.md item 6, and the s02-E28 stem). E27 asks the child to write the
   name of the source after "The". The very next line read aloud, E28, says "write who made the Coast and Ridge card",
   which names the source while the child may still be filling the E27 blank. Suggested change: read E28 as "In the
   frame, after made by, write who made that card." (and the same words in the s02-E28 stem).

### Small

1. s02-X26 (stage: data). The item record's stem describes the panels as "a fish home" and "a ship at a harbor",
   which is the answer's own words; the child only hears the ask, so no score is touched. The exit can also be passed
   by pointing and does not reach the day goal (a claim that names its source), which the spoken asks do. Suggested
   change: describe the panels in the stem as "a reef with fish and a crab" and "a ship at a harbor".
2. s02-E1, s02-E4, s02-E27, s02-E28 (stage: data). `path` is "spoken" though each is written on paper. Suggested
   change: set path to paper (E26 is said, then written; leave as the plan intends).
3. s02-X29b (stage: page, d029.md and blank-self-check-strip.md). The day 29 page says "on your self-check strip, fix
   or check one part of your day 28 answer", but the fix itself is made on the day 28 page; "on your strip" in the ask
   could read as the strip being where the fix is. Suggested change: "Fix or check one part of your day 28 page. Write
   which part on your strip."

## Own errors, unsolved, not checked, rules

- Own error: on s02-X20c I would have refused credit for ships carrying goods; the key's wider credit is right.
- Unsolved: none. s02-X29b and s02-E26 were solved with made-up samples labeled as above.
- Not checked: step 6 (named-item read); the frame blank after "shows" (not one of my items) and whether it double
  scores the E26 reason; whether the Coast and Ridge card prints its own title (the packet only gives it as a heading).
- Rules: the brief says fill answers.csv with Python's csv module; the job file and lead said the Edit tool, which I
  used. No rule broken that I know of.
