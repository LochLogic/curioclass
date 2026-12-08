# Key read: social-studies-grade-5, unit 2, item s02-Q1c (Claude, 2026-12-08, r6)

- Run: social-studies-grade-5-u02-20261208-6
- Items: 1 (s02-Q1c). Solved cold: 1. Unsolved: 0.
- Directions file: /tmp/ss-sec/g5k/dir-u2.md (shown in the packet). Open points given: none.

## Exposure

None. Project files opened before reveal: the packet (packet.md), its two pictures (e2527a6365736117.png, 9f88e69e8f5ad6c4.png), answers.csv, and courses/social-studies-grade-5/u02-4/assessment-sources-25.md through `keyread.py view ... --for none` (it holds sources A, B and M4 only, nothing this item uses). After reveal: reveal.md and AGENTS.md.

## What I solved

M2 reads: "1703: 42 percent of New York City households enslaved someone. Charleston's was higher." My answer: slavery was common in both cities; a larger share of Charleston households than New York City households (more than 42 percent) enslaved someone, so it was not only a southern practice. One thing M2 cannot show: the exact Charleston figure, how many people were enslaved (it counts households, not people), what enslaved people's lives were like, or change after 1703.

The key agrees on the comparison direction and accepts "any true limit", including "counts households rather than people" and "covers one year". My limits are all true limits, so they earn credit.

## Faults

1. **Blocking. The key scores "not universal" in both cities, which M2 does not show for Charleston and the stem does not ask.**
   - What is wrong: step 1 is "Common in both, not universal, higher in Charleston", and the sample is "Many households in both cities enslaved someone, but not all". M2 gives no Charleston number, only "higher" than 42 percent, so a child cannot tell from what is printed that not every Charleston household enslaved someone. The stem says only "Compare", so a child who writes a correct comparison (both common, Charleston higher) and never says "not universal" may lose the step. A child who writes "in Charleston almost every household" cannot be shown wrong from M2. I was not sure a grader would read this step the same way each time, so by the brief's rule it is blocking.
   - Suggested change (data, item key and steps): step 1 becomes "Common in both; not every New York City household (42 percent); a higher share in Charleston". Sample becomes "Many households in both cities enslaved someone, but not all New York City households did; Charleston's share was higher." Keep wrong answer K, but word its note as "M2 shows 42 percent in New York City, not all households." Or, if the lead wants "not universal" in both cities, print Charleston's real 1703 share in M2 with a source row, and add "Was it true of every household?" to the stem.
   - Stage: section plan / data (the item key and steps rows).

2. **Small. "Higher in Charleston" in the steps does not say "share".** A child may write "Charleston had more enslaved people", reading a household share as a count. The key's answer line says "proportions differed", which steers a grader toward shares, so I judge the score is probably safe. Suggested change: write the step as "a higher share of households in Charleston" and add a wrongs.csv row: "Charleston had more enslaved people (reads a share of households as a count)". Stage: data.

3. **Small. Two tasks in one stem.** "Compare ...; name one thing M2 cannot show" asks two things on two lines. Both are printed and both are steps, so nothing is scored that is not asked. A split into two numbered parts would read better for grade 5. Stage: page.

4. **Small. Two pages print the item.** It appears in assessment-25.md and in the student page of d025.md, with the same M2 text and the same stem. The directions name "Side 1 and Side 2", which matches d025.md. For this item the two copies agree, so no score changes, but the brief wants one printed form. Suggested change: say which page children receive, or have one build from the other. Stage: page.

## My own errors

None I found. My comparison did not say "not universal" in so many words, only "42 percent", which is the point of fault 1.

## Not checked

- This was a read of named items, so step 6 (ledger reuse, source rows, held passages) was not run. I did not check a source for the 42 percent figure or the claim that Charleston's share was higher.
- I did not open the key page, the teacher directions or the day goal file. reveal.md gave the day goal, and it covers "how common owning enslaved people was", which this item tests (MA.5.T1.5).

## Rules broken

None. Every file was opened with the Read tool or `keyread.py view`. No git, no grep, no edits outside this report and answers.csv.
