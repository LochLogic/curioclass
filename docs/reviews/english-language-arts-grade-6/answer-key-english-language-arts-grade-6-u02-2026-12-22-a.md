# Cold key read: English language arts grade 6, unit 2, days 33 to 40 exits

Run: english-language-arts-grade-6-u02-20261222-1. A part of the unit: 16 items, 16 solved cold.
Result: no blocking fault. Five small faults.

## Exposure

None. Project files opened before reveal: the job file, docs/pipeline/briefs/key-read.md, and this run's packet.md and
answers.csv. The packet prints all nine exit pages (day 39 has two), so no `view` was run.

## How the keys did

For each item I wrote one strong answer, a different plausible answer from a careful 11-year-old, and one that should
get no credit. The key takes the strong answer and refuses the third for all 16 items. It takes the different answer for
15; X40a is small fault 4.

| Item | Different right answer tested | Key |
|---|---|---|
| s02-X33a | People made sure the deal was written correctly so nobody could argue | takes it |
| s02-X33b | The clay thing they wrote on, and what it says about the deal, so they could look back | takes it |
| s02-X34a | Visitors found the hours after someone helped them understand the sign | takes it |
| s02-X34b | One sentence with the rule, the explaining and the finding | takes it |
| s02-X35a | Clues from an old stone can teach some things but not all | takes it |
| s02-X35b | Words carved on it; how it sounds; the name but not when it was made | takes it |
| s02-X36a | Old writing can help readers find out what a lost agreement said | takes it |
| s02-X36b | The copies said the same thing, so they could verify the broken part | takes it |
| s02-X37a | They want the notice to stay up by the gate (1) | takes it |
| s02-X37b | "Useful" wording, to convince readers it is worth keeping | takes it |
| s02-X38a | The four checks shown as weak support under the rule | takes it, by the note in the answer |
| s02-X38b | The rule is the answer to the problem; fussy is a kind of insult | takes it |
| s02-X39a | People missed it, so read again; no proof for the end of fights | takes it |
| s02-X39b | A window helps you look in at the rule; fussy is a mean word for people who disagree | takes it |
| s02-X40a | Some people want to know the hours, but five on one day does not show everyone will understand | loses step 2, see small fault 4 |
| s02-X40b | Sam thinks one day does not tell you enough and wants to count more | takes it |

s02-X40b was judged on the made-up partner Sam (sample for checking keys only, not class data). Partner's point in the
writer's own words: met. The doubt is kept: met. Initials or a correction: not seen, because the sample has no partner
marks.

## Blocking faults

None.

## Small faults

All five were made at the data stage (items.csv); number 2 also prints on its exit page.

1. **s02-X35b, small.** The question asks what readers learned and what they did not. The steps score only what they did
   not learn, so a ticket that never mentions the name still gets full credit. No right answer is marked wrong. Change
   step 3 to: "Says that readers could say the name but still did not know the date".
2. **s02-X37b, small.** In "What should it make readers think?", "it" could mean the detail or the purpose. Either reading
   leads to a creditable answer. New stem: "Use another detail to infer the purpose. What should that detail make readers
   think?" The same words stand on courses/english-language-arts-grade-6/u02-2/exit-37.md.
3. **s02-X38a, small.** The question says to mark any gaps, and the answer calls the remark about objectors unsupported,
   but no step says whether a map must show it. Add to the end of the answer: "Full credit does not need the remark about
   objectors on the map."
4. **s02-X40a, small.** Step 2 can be read as needing the words "post the hours" or "line 1". A child who says that people
   want to know the hours has mostly answered how the count helps. Change step 2 to: "Ties it to posting the hours, such
   as saying that people need them or that it helps line 1".
5. **s02-X40b, small.** Step 3 scores something the partner does, not the writer. The page and teacher directions do ask
   for it, so the evidence is kept. Change step 3 to: "Partner has initialed or corrected it (if the partner left it
   blank, ask the partner; the writer loses nothing)".

## Looked at and not a fault

- *Fussy* is scored in s02-X38b and again the next day in s02-X39b. The day 38 page keeps the tickets until day 40, the
  day 39 page tells the teacher not to return them early, and day 38 keeps the two words out of the talk. No answer is
  given away.
- *Phon* is taught on day 35 before s02-X35b. That is the lesson for L.6.4b, and the exit asks for its use in a new text.
- s02-X34a and s02-X34b can share sentences, but one scores an idea with details and the other a summary with no opinion.
- Reveal listed no held-back pages.

## Stems an 11-year-old might misread

- s02-X37b, "it" (small fault 2).
- s02-X35b is one long sentence with two jobs. The day page has the teacher point to the last part.
- "Left bare" (s02-X39a, s02-X40a) is clear only after day 38 teaches *bare claim*. A student who missed day 38 may need it.
- "Bridge" in the s02-X36a text is a figure of speech. The s02-X36b key already refuses the literal reading.

## My errors, unsolved items and limits

- My errors against the keys: none. Unsolved: none.
- Files opened after reveal: reveal.md, AGENTS.md, and day pages 35, 38, 39 and 40.
- Not checked: day pages 33, 34, 36 and 37, so I cannot say whether those pages give an answer away before the exit.
  Also not checked: source rows, the ledger, and reuse of cases (step 6 is for full reads only).
- Rule slip: I read the brief with `cat` and listed this run's own folder with `ls` before I reached the rule to open
  files with the Read tool only. The listing showed only answers.csv, packet.md and run.json. I did not open run.json.
- The script that saved my answers is in _scratch/l87/tmp/english-language-arts-grade-6-read-u2-ela41-days33-40/. The
  brief names the folder english-language-arts-grade-6-read-u2; I used a longer name so as not to meet another reader's files.
