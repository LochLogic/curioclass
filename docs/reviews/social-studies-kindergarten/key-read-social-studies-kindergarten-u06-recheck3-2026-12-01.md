# Key read recheck 3: social studies kindergarten unit 6, item s06-E13

Date: 2026-12-01. Reader: a new Claude reader that had not worked on this unit before. Brief: docs/pipeline/briefs/key-read.md, Part 1 and Part 2.

- Run: social-studies-kindergarten-u06-20261201-4
- Items: 1 (s06-E13). Solved cold: 1. Unsolved: 0.
- Result: fail, 1 blocking fault (s06-E13).

## Exposure

None. No answer was seen before reveal.

Files opened before reveal: docs/pipeline/briefs/key-read.md; the run's packet.md and answers.csv; through `keyread.py view`, the student parts of courses/social-studies-kindergarten/u06-3/d060.md and d058.md (`--for s06-E13`), and d057.md and cards-exit-57-58.md (`--for none`). The helper folder _scratch/l87/tmp/social-studies-kindergarten-read-u6-r4/ was created and not used.

After reveal: reveal.md, AGENTS.md (first part), and the teacher page of courses/social-studies-kindergarten/u06-3/d060.md, to settle how the prompt is read and whether the teacher answers the child's question.

## My cold answer and the key

Cold: any real question, in question form, about one of the three scenes counts (for example "Will the other child swap the dinosaur?" or "What did the person pay with?"); a statement such as "He paid" does not.

Key: "A relevant question, such as: What did the person pay? or Will the other child say yes?" Steps: asks a real question about one scene, including what might happen next; asking and answering are recorded apart. Wrong x: "That is a notebook." (a description, not a question).

Match. The key accepts every right answer I found and turns away the statement I named.

Set check (s06-E13 with s06-E14 and s06-E15, the same scenes):
- Leak worries from my cold notes are settled by d060. E15 (buyer and seller) is marked by all children before E13 is heard, and the teacher is told to "Offer no example or reason; say only 'Tell me more' or 'Show me'", so the teacher does not answer the child's question. So E13 does not give away E14 or E15.
- Nothing is scored twice: E13 scores asking, E14 scores answering, and the key says they are recorded apart.
- Day goal ("asks or answers one question about buying, selling or trading") and MA.K.T4.2 fit the item.
- reveal.md held back no pages.

## Faults

### Blocking 1: s06-E13, the day page shortens the spoken prompt (page stage)

- File: courses/social-studies-kindergarten/u06-3/d060.md, line 32.
- What is wrong: the card (pages-day60-assessment.md, s06-E13) says "Ask me one question about one scene." The day page, which the teacher reads from, quotes the prompt as only "Ask me one question". The key scores "a real question about one scene". A child who hears only "Ask me one question" and asks something fair but not about a scene ("Can we play the store again?") answers the prompt they were given and is still marked not yet seen. That could change a score, and two printed forms of one prompt are in use. I am not fully sure the teacher reads from line 32 rather than the card, so by the brief's rule it is blocking.
- Change: in line 32, replace `Hear: "Ask me one question" ([[s06-E13]])` with `Hear: "Ask me one question about one scene" ([[s06-E13]])`.

### Small 1: the at-home route never hears a child ask a question (unit plan or page stage)

- File: courses/social-studies-kindergarten/u06-3/d060.md, the "At home" section (the three **Say.** lines).
- What is wrong: the home route skips the five blocks and asks only buyer and seller, needs, and why people work. A child on that route is never asked to pose a question, so the asking part of the day goal is not seen. Small because it is an alternate route and does not change how the key scores the item in class; listed so the lead can decide.
- Change: add after the notebook line: `**Say.** "Ask me one question about the notebook scene." Expect: a real question, such as "How much did it cost?"`

## My own errors, what I did not check, rules

- No errors of mine: my cold answer matched the key.
- Not checked: the key page key-day60-assessment.md itself (reveal.md gave the key), sources and the ledger (recheck only, not a full read), and the rest of the unit.
- No rule broken. No command was denied. No course, data or plan file was edited.
