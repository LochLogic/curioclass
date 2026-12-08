# Key read: social-studies-grade-3 unit 7, items s07-Q1, s07-Q1b, s07-Q1c, s07-Q3 (Claude, 2026-12-08, photo)

Run: social-studies-grade-3-u07-20261208-5. Items: 4. Solved cold: 4. Unsolved: 0. Exposed: 0.
Reader: Claude (cloud agent), a new reader who had not seen any part of this unit. Directions: none. Open points: none.

## Exposure

None. Project files opened before reveal: the job file (/tmp/g3p/key.md), the run's packet.md, the run's answers.csv,
and courses/social-studies-grade-3/u07-5/packet-day159.md through `keyread.py view ... --for s07-Q1,s07-Q1b,s07-Q1c,s07-Q3`.
No other page was viewed. The card B photograph (the Hayden House) is described in words on the packet; I solved from
those words, as the job says. It gives no answer away.

## Results

| Item | My answer | Key | Match |
|---|---|---|---|
| s07-Q1 | Any two groups on cards B and C (e.g. Irish and Italian families) | Any two supported groups, enslaved people included | yes |
| s07-Q1b | A card fact about a named group (e.g. Irish families lived in East Boston) | Anything a card says about a group named in Q1 | yes |
| s07-Q1c | Latino and Asian families came later | Later, Latino and Asian families came to live there too | yes |
| s07-Q3 | Why did Lewis Hayden let people seeking freedom stay in his house? | A question about the person's action or change | yes |

No mismatches. No blocking faults.

## Faults (all small)

1. **Second printed form (s07-Q1, s07-Q1b, s07-Q3). Small:** a child can still do each task and the key still scores
   fairly; it breaks "only one printed form is used". packet-day159.md prints its own Q1, Q1b and Q3 lines: Q1 and Q3
   drop "Cards B and C.", and Q1b reads "Write what a card says about one of your groups" where d159.md reads "a group
   you named". Suggested change: make the packet lines read word for word as the d159 stems, or drop the Q lines from
   the packet and leave the questions on d159 only. Stage: page.
2. **Q1b key list leaves out a group Q1 accepts (s07-Q1b). Small:** the key says "anything a card says", so a teacher
   should still credit it, but the listed examples omit Latino and Asian families. A child who named them in Q1 has
   only "they came later" to write, which is also the Q1c answer (overlap between items, small by the blocking bar).
   Suggested change: add "Latino and Asian families came later (C)" to the Q1b answer list. Stage: data.
3. **Q1c edge answer not ruled (s07-Q1c). Small:** card C also names a change that is not in who lived there: "The
   synagogue is gone and is now a parking lot". The steps line "a change named in C" could be read to credit it.
   Suggested change: steps "a change in who lived there, named in C"; add to the answer "The synagogue becoming a
   parking lot alone is a change in a place, not in who lived there." Stage: data.
4. **"This town" (s07-Q1). Small (wording):** the cards are about Boston and East Boston, while packet E and Q5 are about
   "our town". "This town" could be read as the class's own town. The d159 lead-in "Cards B and C." anchors it.
   Suggested change: "Cards B and C. Name two groups who shaped Boston." Stage: page.

## My own errors, what I did not check, rules

- My own errors: none found. My Q1 list also offered "traders or merchants" from card B's "Boston's trade"; the key
  does not list it but accepts "any two supported groups", so a teacher would judge it.
- Not checked: the day goal asks for "two questions about a person who shaped a change"; only s07-Q3 was in my run,
  so I did not check whether a second question item exists. Items s07-Q2, Q4, Q5 and the R items were not in my run.
  Not a full read: step 6 (ledger reuse, sources, held pages) was not done. I opened no sources.csv row, so the card
  facts (Hayden, the Bisceglia interview, the Hayden House photograph) are judged, not checked against sources.
- Rules broken: none. I ran no git and only keyread.py commands; no helper files were needed.
