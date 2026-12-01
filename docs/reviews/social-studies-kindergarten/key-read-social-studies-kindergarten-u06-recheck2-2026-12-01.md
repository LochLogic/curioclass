# Key read recheck 2: social studies kindergarten, unit 6 (2026-12-01)

Brief: docs/pipeline/briefs/key-read.md, Part 1 and Part 2. Recheck, not a full read, so step 6 was not done.

- Run: social-studies-kindergarten-u06-20261201-3
- Items: 21 (s06-E1 to s06-E20, s06-E20b), all day 60 end-of-unit assessment, spoken or marked
- Solved cold: 21. Exposed: 0. Unsolved: 0.
- Result: fail, one blocking fault (s06-E13).

## Exposure

None. No page showed a key before reveal. `view` held back no page.

Project files opened before reveal: docs/pipeline/briefs/key-read.md; the run's packet.md and answers.csv; through
`keyread.py view` with `--for`: u06-3/d060.md, u06-3/d058.md, u06-3/d059.md, u06-3/pages-day59-source-cards.md,
u06-1/readaloud-work-around-us.md, u06-3/sheet-station-sheets-and-store-record.md, u06-1/pages-jobs-book-davi-mina.md,
u06-2/readaloud-jobs-book-stall-and-ride.md, u06-2/cards-day56-goods-services-chain.md,
u06-2/cards-day54-needs-and-wants.md, u06-2/cards-day55-one-space-and-stickers.md. CLAUDE.md was loaded by the
session itself. answers.csv was filled by a script kept in the session scratchpad (outside the repository); the
helper folder under _scratch/l87/tmp/ was not needed.

After reveal: reveal.md, AGENTS.md, a grep of u06-3/d058.md, d059.md and d060.md for the E1 scenes, the s06-E rows of
data/plans/social-studies-kindergarten/items.csv and wrongs.csv (by grep on the ids), and a grep for "job chart" in
the three u06 folders.

## Invented record

s06-E19: the pages give no class wonder wall. I took it to hold the question "Why do people work?", as printed on
the day 59 student page. The key does not depend on the wall's contents, so a teacher can mark right and wrong
without it.

The photograph (s06-E4 to s06-E7, fsa.8b23599) I could not see and the pages give no description of it. I answered
from the caption and the pie question. My answers (pie crusts, pie pans, worktable, rolling pin) agree with the key.

## Comparison

All 21 cold answers agree with the keys in substance. Item by item: E1 to E3 match (E2: I also offered a school
helper's work, which the key's "a classroom action the child has seen" should accept). E4 to E7 match, judged from
the caption only. E8 to E12 match. E13: my sample question "Will the other child say yes to the swap?" matches the
key's own sample, but see the blocking fault. E14 to E20b match.

## Faults

### Blocking

1. **s06-E13, data/plans/social-studies-kindergarten/items.csv line 205 (steps column). Stage: data.**
   The step says "asks a question the scene can answer", but the key's answer and its right sample are "Will the
   other child say yes?", which scene three cannot answer (the other child "has not answered"). A teacher following
   the step would mark the key's own right sample wrong, and any child who asks about the open swap. Replace the
   steps cell
   `asks a question the scene can answer | asking and answering are recorded apart`
   with
   `asks a real question about one scene, including what might happen next | asking and answering are recorded apart`.

### Small

2. **s06-E1, data/plans/social-studies-kindergarten/wrongs.csv line 258. Stage: data.** The A row ("Only the gardener
   works because only that person gets money.") is also the A row for s06-E3, which asks exactly that question. A
   child with misconception A loses E1 and E3 for one error. E1 still fails such a child on its own step ("describes
   both actions"), so no right answer is marked wrong; small. Suggest replacing the E1 row text with
   `Describes only one person's work.` and the letter A with x, note: `prompt: What does the other person do?`.
3. **u06-3/d058.md line 27. Stage: page.** The day 58 teacher text reads the two withheld E1 scenes and in the same
   breath says "Review: work counts, paid or not (day 52)." That pairs E3's answer with E3's own scenes, though two
   days early and as a review of a taught rule, so I judge it small (taught, not said just before the item). Suggest
   moving the review away from the scenes: replace "Say: "Not all money comes from work." Review: work counts, paid
   or not (day 52)." with "Say: "Not all money comes from work."" and put the review at the start of the day,
   before the rules, with no scene named.
4. **s06-E2, wrongs.csv line 260. Stage: data.** The teacher move "point to the classroom job chart" refers to a
   chart no u06 page makes (grep found none). Replace with `point to a classroom job the child did this week and ask again`.
5. **s06-E19 and pages-day59-source-cards.md (claim frame). Stage: page.** Day 59 teaches "I think people work ___,
   because the ___ shows ___." but s06-E19 prompts "Say I think ___, because ___." Two printed forms of one frame.
   Suggest the E19 stem use the day 59 frame: `Say: I think people work ___, because the ___ shows ___.`
6. **s06-E7, items.csv line 199. Stage: data.** E7 asks for a tool (the "use" icon of the know, do, use set) but is
   coded MA.K.T4.1, part whole, while E5 and E6 are D2.Eco.3.K-2 knowledge and skills. Suggest code D2.Eco.3.K-2,
   part tools, if the scheme has that part; not sure, so small.

## Not checked

- The photograph itself (Library of Congress fsa.8b23599): I could not see it, so I did not check that it shows pie
  crusts, pie tins and a worktable as the E4 and E7 keys name. The day 60 page has the teacher check it; list as a
  browser check.
- Step 6 (reuse, sources, held pages) was not run: this is a recheck.
- Days 57, 61 to 64, the repair and exit cards, and the price tag sheet were not opened; no item used them.

## My errors and rules

No errors found in my own answers. No rule broken that I know of. No git, no record, settle or accept, no edits
outside this report and the run files.
