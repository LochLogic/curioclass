# Key read: ELA grade 11, unit 1, part of the unit (8 items)

Run: `english-language-arts-grade-11-u01-20261222-4`. Reader: a new Claude reader who wrote and fixed nothing in this unit. Items: s01-R1, R2, R5, R7, X1, X2, X3, X5. Solved cold: 8 of 8. Unsolved: none.

**Result:** 2 items have a blocking fault (s01-R7, s01-X1). The other 6 pass, with 7 small faults in all.

## Exposure

None. Before reveal I opened: the job file, the key-read brief, packet.md, answers.csv, and these pages through `view`: mather-excerpt (linked to R5, X3, X5), d002, d005, half-sheet, two-readings, three-column-chart, week-words (looked at only). The two CLAUDE.md files loaded by themselves and hold no course content. After reveal I opened reveal.md, AGENTS.md, d001.md, d004.md, family-card.md and readiness.md.

## Blocking faults

1. **s01-R7, the key's adjective list is closed (stage: data, items.csv).** The key takes only variable, various or varied. "Variant" (a variant spelling) is a true adjective of the same family, and so is "varying". A student who writes one did what was asked and would be marked wrong.
   - `answer`, new words: "Variation is a noun. The verb is vary; the adjective is variable. Any other real adjective of the family also counts, such as various, varied, variant or varying. Not a score."
   - `steps`, third step, new words: "a real adjective of the family, such as variable, various, varied, variant or varying"
   - Same words elsewhere: family-card.md gives "variable" as the adjective. That is one right answer and needs no change.

2. **s01-X1, the key's list of what stays a guess is closed (stage: data, items.csv).** The stem asks "what stays a guess" in the paragraph and does not limit it to the staff's movement. A careful 16-year-old may well write that who the traveller is, or whether he is the devil, stays a guess. Paragraph 13 supports that: he looks like Brown's father, has "an indescribable air", carries a snake staff, and is never named. The third step allows only whether the staff seemed to move and whether the narrator's explanation is right, so this right answer would lose the step. The key's own wrong sample shows that calling him the devil is the leap to avoid, so naming it as a guess is the skill being tested.
   - `steps`, third step, new words: "what stays a guess, such as whether it only seemed to move, whether the narrator's explanation is right, or whether the traveller is the devil"
   - `answer`, add at the end: "That the traveller may be the devil also counts as what stays a guess, if the student does not call it proved."
   - Same words elsewhere: none met on day 1's page.

## Small faults

1. **s01-R1, stem.** It asks whether a detail "is only a guess". A detail is in the text; the idea drawn from it is the guess. The key labels ideas, so the score is safe. Suggested stem: "Pick one detail from her first speech, the one that begins Dearest heart. Say what it makes you think about her, and whether the speech supports that idea or it is only a guess. Give your reason."
2. **s01-R2, third step.** "Adds nothing the paragraph does not say" could turn away a fair inference, such as that Brown is uneasy about leaving. The main step still credits the sentence, and it is not a score. Suggested step: "adds nothing the paragraph does not support".
3. **s01-R7, day 4 page.** The family card prints vary, variation, variable. The day shows it only after a miss, but it is also printed one per student with no word on when to hand it out. Add to the 2-minute line in d004.md: "Keep the family card back until this is done."
4. **s01-X2, time.** Two readings with phrases, a rewrite and a note on the stress is a lot for 5 minutes. For the lead to weigh against the day's minutes.
5. **s01-X2, third step.** It counts three facts, but the stem says to keep every fact, and the sentence also says he looked "into her face". Suggested step: "the rewrite keeps the facts (stern and sad look into her face, passed on, no greeting)".
6. **s01-X5, stem.** It sets two sentences side by side but asks only for "a phrase from each text", so a student cannot tell whether the phrases must come from those sentences. The key takes either. Suggested words: "cite a phrase from each of the two sentences", or add to the key "a phrase from anywhere in each text counts".
7. **s01-X5, time.** Five asks in 5 minutes, right after the talk. For the lead to weigh.

## My three test answers against each key

| Item | Strong | Plausible, different | Should get no credit |
|---|---|---|---|
| s01-R1 | accepted | "of all nights in the year" with the errand as a guess: accepted | refused |
| s01-R2 | accepted | sad Faith, uneasy Brown: main step met, third step unclear (small 2) | refused |
| s01-R5 | accepted | "brag" or "crying out", and Mather's own suspicion of Bishop: accepted | refused |
| s01-R7 | accepted | various, varied: accepted; **variant: refused** (blocking 1) | refused |
| s01-X1 | accepted for the staff; **the traveller as devil, named as a guess: refused** (blocking 2) | whether the narrator's explanation is right: accepted | refused |
| s01-X2 | accepted | fear against grief, "No greeting did Goodman Brown give her": accepted | refused |
| s01-X3 | accepted | more fits in court; cannot prove what she meant: accepted | refused |
| s01-X5 | accepted | the positions clash: accepted | refused |

For s01-X5 I used the two positions in the directions. Sample for checking keys only. Not class data. My strong sample meets each listed ask: both speakers named, a phrase from each text, the relation stated, and further evidence named.

## My own errors, and rules I broke

- In R1 my plausible answer first used "softly and rather sadly". Those are the narrator's words, not Faith's speech, so the key would rightly not count them. My second plausible answer holds.
- I printed the empty answers.csv once with `cat` instead of the Read tool, and ran the tool's `--help`.
- I sent the six page views in one batch, not one at a time.
- I put my small save script in the run folder, not in `_scratch/l87/tmp/`.

## Not checked

The full-read checks (step 6), the other items of the unit, the story against its source, and any plan, ledger or history. I did not open the other key-read report for this unit. I did not search the course for other copies of the faulty words; I name only what I met.
