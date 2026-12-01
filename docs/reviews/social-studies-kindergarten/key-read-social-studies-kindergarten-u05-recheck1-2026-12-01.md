# Key read recheck 1: social studies kindergarten, unit 5

- Run: social-studies-kindergarten-u05-20261201-2
- Date: 2026-12-01
- Items: 8 (s05-X45a, s05-X45b, s05-X46a, s05-X46b, s05-X46c, s05-X47a, s05-X47b, s05-E8)
- Solved cold: 8. Exposed: 0. Unsolved: 0.
- Reader: a new reader who did not write, read, review or fix any part of this unit.

## Exposure

None.

The taught read-aloud book (courses/social-studies-kindergarten/u05-2/readaloud-symbols-we-ask-about.md) was refused by `view` as "may print an answer". I answered s05-X46b, s05-X46c, s05-X47b and s05-E8 from the other pages and from what a kindergarten class would have been taught, and said so in answers.csv.

The sort-bins sheet states "a star stands for a state" as the day 45 practice. That is student-facing teaching for the same fact, not a key, so I did not count it as exposure for s05-X45a.

Project files opened before reveal: docs/pipeline/briefs/key-read.md; the run's packet.md and answers.csv; through `view`: u05-2/cards-exit-45-47.md, u05-2/pages-assessment-symbols.md, u05-2/d045.md, u05-2/d046.md, u05-2/d047.md, u05-2/sheet-sort-bins.md, u05-3/d050.md, u05-3/pages-day50-hearing.md (the read-aloud book was attempted and refused). Helper folder: _scratch/l87/tmp/social-studies-kindergarten-read-u5-r2/ (one save script).

After reveal I opened reveal.md, AGENTS.md, searched the read-aloud book for the eagle, colors and law lines, and found the item rows in data/plans/social-studies-kindergarten/items.csv.

## Comparison

All 8 of my answers match the keys in substance.

- s05-X45a: match (a token on a star).
- s05-X45b: match (no; the law gave no reason; people say what colors mean).
- s05-X46a: match (circle the eagle).
- s05-X46b: match. My answer gave "leaders chose it for the Great Seal" and "it lives only in North America" as well as "strong and free". The key credits the first two and does not credit "strong" alone.
- s05-X46c: match (any question the page answers, and pointing to the page).
- s05-X47a: match (the picture where every child gets a turn).
- s05-X47b: match (Francis Scott Key saw the flag still flying after a battle and wrote the words).
- s05-E8: match (people give the colors meanings, with an example; the law gave none).

## Faults

### Blocking

1. **s05-X45b: scores a part the question does not ask for.** data/plans/social-studies-kindergarten/items.csv line 138, the steps field. The question is only "Does the old flag law say that?" The steps require three parts, the third being "people say what colors mean". A child who answers "No, the old law did not say why the colors" has fully answered the question but would be marked short of "shown" (at best "shown with help"). That could affect a score. Stage: section plan (item row).
   - Replace steps `says no | the old law gave no reason for the colors | people say what colors mean`
   - with `says no | the old law gave no reason for the colors | credit, do not require: people say what colors mean`
   - Or, if the unit wants the third part, change the stem to: `Does the old flag law say that? Who says what the colors mean?`

### Small

2. **s05-X46b: a taught reason on its own may not earn full credit.** items.csv line 140, steps. The book (readaloud-symbols-we-ask-about.md lines 24 and 46) and the day goal give two reasons for the eagle: leaders picked it for the Great Seal in 1782, and it lives only in North America. The first step requires "names who picked it or where the choice is written", so a child who says only "It lives only in North America, where our country is" gives a taught reason but misses step 1. I am not sure the unit means to require the record-based reason, so I list it as small. Suggested steps: `names who picked it, where the choice is written, or that it lives only in North America | says bald eagle and the Great Seal, or a bird of North America | not only that it is big, fast or strong`.
3. **s05-X45a: "the part" could be read as the whole blue block.** items.csv line 137 and cards-exit-45-47.md, Day 45. A child may put the token on the blue block of stars as "the part". Suggested stem ending: `Mark: put a token on one part that stands for one state today.` Wording only.
4. **s05-E8: the bare question presupposes a meaning.** items.csv line 167. "What do the colors stand for?" invites a child to state a meaning as fact; the key handles this ("people say ...") and credits "the law did not say". A child who answers only "The law did not say" gets no step 1 credit unless the teacher reads it as "the idea of a meaning people chose". Also note the book teaches only red (line 16: "The other colors are not taught here"), so the key's white and blue meanings are extra; the key already says a child need not name each color. Suggested key addition: `A child who says only that the law gave no reason is shown with help; ask "Who says what they mean?"` Small, since the key already handles the main case.
5. **s05-X46a: low demand.** The stem names "a bird, a shield and a banner" and asks to circle the bird, so the task tests finding a bird, not knowing the national bird. Suggested: `Mark: circle our national bird on the seal.` Wording preference.

## Withheld page

reveal.md lists the read-aloud book as held back for s05-X51i, which is outside this run. The book is read aloud to children and line 46 prints a recap of every symbol's answer. I did not check whether s05-X51i is asked after that page is read; the lead should confirm the book is not in children's hands before s05-X51i.

## Own errors, unsolved, not checked, rules broken

- No own errors found; nothing unsolved.
- Not checked: items scored with s05-E8 on the same page (E6, E7 and the rest of E1 to E13), the full-read checks in step 6 (ledger reuse, source rows, held passages), and s05-X51i.
- Rules broken: none. No git, no record/settle/accept, no edits to course, data or plan files.
