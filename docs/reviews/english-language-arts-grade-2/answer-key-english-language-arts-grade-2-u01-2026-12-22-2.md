# Blind key read: english-language-arts-grade-2 unit 1, changed items (2026-12-22, second report)

Run: english-language-arts-grade-2-u01-20261222-4. Items: 34. Solved cold: 34. Unsolved: 0.
Reader: Claude (Opus 5.6), who wrote, read and fixed nothing in this unit before.

## Exposure

None. Files opened before reveal: the push job files KEYDELTA.md and KEYREAD-JOB.md, docs/pipeline/briefs/key-read.md, AGENTS.md, the
directions file, packet.md, answers.csv, and through `view`: texts g2-u1-01, g2-u1-02, g2-u1-c11, g2-u1-rc1, g2-u1-rc4, g2-u1-rc5,
question-card-day-26, discussion-record-day-26, reading-record-sheet-days-26-30, diagram-card-day-15, book-pages,
day-20-group-record and day-32-group-record (the last two after the answers were saved). None prints an expected answer.

## Blocking

**s01-A23, s01-A29, s01-A35: the key turns away the most direct right answer.** Stage: data. The question is "why does the note go by the
tap?" (on the shed door, by the door). The second scoring step takes only two reasons: "the next pair reads it before starting, or what it
reminds them to do (one is enough)". A child who says "because that is where they get the water" has answered the question correctly from the
card ("They fill a small can at the tap"), and so has "because the tools go in the shed" ("Ben carries the tools to the shed"). The step as
written marks both not yet seen. The made-up sample child for s01-A23 gives exactly this answer.
Exact change, `steps` cell of all three rows in data/plans/english-language-arts-grade-2/items.csv: replace
"says why the note goes there: the next pair reads it before starting, or what it reminds them to do (one is enough)" with
"says why the note goes there, such as: the next pair reads it before starting, what it reminds them to do, or that the job is done there (one is enough)".
Add to `samples`: s01-A23 "To find out how they water plants; the tap is where they fill the can."; s01-A29 "To find out how to put tools
away; the shed is where the tools go."; s01-A35 "To find out which beans to pick; they see it when they go out to pick."
The same step stands in no other row of items.csv. Days 26 to 30 ask the question and print no scoring for it, so no page changes.

## Small

1. **s01-A19.** The stem's question is "What do the first and second school articles show that schools help children do?" The printed card
   (u01-5/question-card-day-26.md) and the At home line of d026.md say "What do 02-a and 02-b show that schools help children do?" Same
   question, two wordings; children do meet the tags. Small because it changes no score. Change both pages to the stem's words. Stage: page.
2. **s01-X29.** The partner's note "Explain what the cloth helps." is not natural English. Better: "Explain how the cloth helps." Also in
   d029.md twice (exit and At home). The row's steps also lack the "support used is recorded" step the other exits have. Small: the task is
   clear and the key is fair. Stage: data and page.
3. **s01-A32.** Wrong answer F, "Uses a country word with no meaning given", does not say which words need a meaning. The book pages
   ask for one meaning on each fact page. Suggest: "Leaves the 'A ___ is ___' line on a fact page empty." Small: the step itself is fair. Stage: data.
4. **s01-X14v2.** "The words" could be taken to include the caption, which names the bowls, pot and ladle. The step says "not in the
   paragraph", so scoring is clear. Small. Stage: data.

## Compared and fair

The other 27 items: my answer earns full credit under the key, the steps ask only for what the stem asks, and the listed wrong answers fail.
The changed keys now take "Monday" or "after lunch" (s01-A5), either way of saying how (s01-X32v2), a or ea underlined (s01-A34), "farms"
(s01-X22v2) and a question about any unclear word (s01-X25).

## My own errors

s01-A32: I marked the sample book fully shown. Its page 2 has no meaning line and "cooperate" is left undefined, so the
definitions step is at most partial. The key is right about that step.

## Not checked, and rules

This is a read of named items, so the full-read checks (ledger reuse, sources, held passages) were not run.
I read AGENTS.md before reveal, because CLAUDE.md points there first; the brief says after. It names no item. I opened the brief, the job
file and the directions with cat, not the Read tool.
