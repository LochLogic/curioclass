# Key read, recheck 4: social studies kindergarten unit 6 (2026-12-01)

Reader: a fresh Claude agent that had not written, read, reviewed or fixed any part of this unit.

- Run: social-studies-kindergarten-u06-20261201-5
- Items: 1 (s06-E13). Solved cold: 1. Unsolved: 0.
- Brief followed: docs/pipeline/briefs/key-read.md, Parts 1 and 2. No directions file, no open points.

## Exposure

None.

Project files opened before reveal: docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv. No `view`
was run: the item is spoken and the packet's day 60 card holds all a child is given (three scenes read aloud and one
spoken prompt), so no other sheet was needed or linked. Helper folder made but not used:
_scratch/l87/tmp/social-studies-kindergarten-read-u6-r5/.

After reveal: reveal.md, AGENTS.md, and the s06-E13 rows of data/plans/social-studies-kindergarten/items.csv (line 205)
and wrongs.csv (line 273), found by a grep for the id only, to give line numbers for the small faults below.

## Result per item

### s06-E13: matches the key

My cold answer: an open task; full credit for one real question (said as a question) about one of the three scenes,
such as "Will the other child give the dinosaur for the marble?"; a statement or retell is not yet seen.

Key: "A relevant question, such as: What did the person pay? or Will the other child say yes?" Steps: "asks a real
question about one scene, including what might happen next". Wrong row: "That is a notebook." (a description, not a
question). My answer and the key agree on what earns credit and on the wrong answer.

Set checks:
- The prompt asks for everything scored (one question about one scene), and nothing more is scored for this item.
- Every right method earns credit: any real question about any of the three scenes counts, and all three scenes are
  about buying, selling or trading, so the day goal ("asks or answers one question about buying, selling or trading")
  is met by any on-scene question. The listed wrong (a description) cannot earn credit.
- Nothing is scored twice: answering is scored in s06-E14 and s06-E15, and the key says asking and answering are
  recorded apart.
- Scoring rests on what the child is asked to do, on the one-step scale (shown, shown with help, not yet seen), and
  the teacher records it.
- The words suit kindergarten when read aloud. One printed form (pages-day60-assessment.md) is used.
- reveal.md withheld no pages.
- Scene three ("has not answered") invites "Will the other child say yes?", which the key lists as a sample. It does
  not give away s06-E14, which asks for a consequence of a no, not a question.

## Faults

No blocking faults.

Small faults (wording; neither can change a score):

1. Small. data/plans/social-studies-kindergarten/items.csv line 205, steps column: the second step "asking and
   answering are recorded apart" is a recording rule, not something the child does for s06-E13. A teacher reading it
   as a scoring step might look for an answer in this item. Suggested steps text:
   "asks a real question about one scene, including what might happen next (record this question apart from the answers in s06-E14 and s06-E15)".
   Stage: data.
2. Small. data/plans/social-studies-kindergarten/wrongs.csv line 273, note: "no register letter" is unclear to a
   teacher who does not know the term. Suggested note:
   "a description, not a question; mark not yet seen and model a question".
   Unsure whether "register letter" is a defined course term; I did not search for it. Stage: data.

## What I did not check

- The text of standard MA.K.T4.2 (judged only from the day goal shown in reveal.md).
- Full-read checks (step 6) do not apply to a recheck.
- Other items on the day 60 card, beyond reading them as context.

My own errors: none found. Rules broken: none.
