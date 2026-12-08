# Key read: social-studies-grade-1, unit 3, items s03-E1 to s03-E7b (Claude, read 4, 2026-12-08)

Run: social-studies-grade-1-u03-20261208-4. Kind: named items (recheck), 8 items: s03-E1, s03-E2, s03-E3, s03-E4,
s03-E5, s03-E6, s03-E7, s03-E7b. Directions file: none. Open points given: none.

Reader: Claude (cloud sub-agent). I had not written, read, reviewed or fixed any part of this unit before.

Solved cold: 7 of 8. s03-E5 is listed as exposed (below). No item left unsolved. s03-E7 and s03-E7b use a made-up
partner explanation and question, labeled in answers.csv "Sample for checking keys only. Not class data."

## Exposure

- **s03-E5.** The day 30 packet page (packet-day30.md, shown by `view`) says in its item 4 strip note that "the summary
  gives no order after the first step". That is the scoring rule of s03-E5 (the last two pictures in either order).
  I saw it before I solved s03-E5. My answer reached the same rule, but it was not cold, so s03-E5 is listed as
  exposed.
- No other answer was seen before reveal.

Project files opened before reveal: my job file; CLAUDE.md (loaded by the session on start, not opened by me);
packet.md and answers.csv of the run; and through `view`: courses/social-studies-grade-1/u03-3/packet-day30.md (for
all 8 items), u03-3/frame-claim-reason-closing.md (s03-E3, s03-E4), u03-3/cards-pair-questions.md (s03-E6, s03-E7,
s03-E7b), u03-2/cards-quality-and-strip.md and u03-2/chart-action-chart.md (s03-E3, s03-E4). No PNGs were named by the
packet or by `view`, so no pictures were opened. After reveal: reveal.md and AGENTS.md only.

## Item by item

- **s03-E1 (puppet leader).** Match. Key and my answer agree: the leader circled inside the club, and one action
  (sorts tasks, tells everyone they can help, listens, guides the choice).
- **s03-E2 (bus monitor job).** Match on the answer (guides children onto the bus, reminds them to wait their turn,
  helps them find seats). Fault below.
- **s03-E3 (one quality, an action of each).** Match. I chose working together; the key gives working with others
  and accepts any quality that each action supports.
- **s03-E4 (claim, reason, closing).** Match. The frame's "This matters because ___" closing is described on the
  frame as going back to the claim, so the stem and frame agree. Scored on its own steps, so an E3 error is not
  scored again.
- **s03-E5 (order the Addams pictures).** Match (exposed, above): opening first, the other two in either order, a fact
  from the summary.
- **s03-E6 (ask a question about Addams or the group).** My question matches the key. Fault below.
- **s03-E7 (ask about a partner's explanation).** Match: a strip card or another question the summary can answer.
- **s03-E7b (answer the partner's question).** Match: neighbors, including people who had moved from other countries;
  or Hull House.

Pages held back: reveal lists none, and none of the pages I saw print a key.

## Faults

### Blocking

1. **s03-E6, key step 3 (stage: data, the item's steps).** The step says "a day 30 strip card copied word for word
   counts only as shown with help". But the strip is handed out only after item 4 (s03-E6) is answered and
   collected (packet-day30.md and cards-pair-questions.md), so no child can copy it during s03-E6. A child who on
   their own asks "Who did the group help?" or "What did the group start?", both very natural questions (and close to
   the day 28 to 29 card "Who helped?"), would be marked down for a question they made themselves. This could change a
   score. Suggested change: delete step 3, or reword it to "A question copied from a card the child can see counts as
   shown with help. The day 30 strip is not out during this item, so a question that happens to match it counts in
   full."
2. **s03-E2, the other members' jobs (stage: data, the item's key).** In the bus case, "check the line" and "help
   children stay safe" are the other team members' jobs, not the monitor's. A child is likely to say "the monitor
   keeps kids safe" (the team is a safety team). The key neither credits nor rejects this, so two teachers could
   score it differently. Suggested change: add to the key: "Checks the line or helps children stay safe is the other
   members' job in the case. For that answer, ask once: What does the monitor do at the bus step? Then score the
   reply."

### Small

1. **s03-E1 sheet wording (stage: page, packet-day30.md).** The item 1 sheet prints "a circle for each person", and
   the mark is "circle the puppet leader". Either reading leaves the leader circled, so the evidence is the same, but
   the words could be clearer. Suggested change: "a small box under each person; mark the leader's box", or drop the
   printed circles.
2. **s03-E3 load for grade 1 (stage: section plan or page).** One quality, three actions and a drawing of each action
   is a long spoken task for a first grader, and it shares a sheet with s03-E4. Suggested change: let the child point
   to the three printed case pictures in place of drawing each action.
3. **s03-E7b teacher note (stage: data).** "Ask 3 to 4 children" does not say whether the other children are scored
   on s03-E7b or left "not yet seen". Suggested change: "Every pair answers; the teacher listens closely to 3 to 4
   children each round and records each child's words."
4. **Record sheet (stage: page, packet-day30.md).** It names "a 'heard' column for item 4" but not separate columns
   for s03-E7 (ask) and s03-E7b (answer). Suggested change: name the two columns "asked" and "answered".

## What I did not check, my errors, rules

- Not a full read, so step 6 (reuse in the ledger, source rows, held passages before the check) was not done.
- I did not open d030.md or any teacher page for the day, so teacher directions for day 30 were not checked against
  the keys.
- No pictures were named, so no drawing was checked against its text.
- My own error: in my first edit of answers.csv the s03-E2 row had an extra empty column; I fixed it before reveal
  and checked that every row parsed with three columns.
- Rules: the job told me to fill answers.csv with the Edit tool, not Python's csv module as the brief says; I followed
  the job. I used one short Python line to check that the file parsed, which saved nothing. I broke no other rule
  that I know of.
