# Key read: social-studies-grade-3, unit 5, strip items S1 to S8 (round 4)

Date: 2026-12-08. Reader: Claude (cloud agent, cold reader). Run: social-studies-grade-3-u05-20261208-4.

I did not write, read, review or fix any part of this unit before this run.

## Scope

- Items: 8 (s05-S1, s05-S2, s05-S3, s05-S4, s05-S5, s05-S6, s05-S7, s05-S8), all on the end-of-unit strip of day 120.
- Solved cold: 8 of 8. Unsolved: none.
- Directions file: none. Open points from the lead: none.
- This is a named-item read, not a full read, so step 6 (ledger reuse, source rows, held passages) was not run.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal, all with the Read tool or `keyread.py`:

- /tmp/ss-sec/g3-key4-u5.md (job file, holds the brief)
- _scratch/keyread/social-studies-grade-3-u05-20261208-4/packet.md
- _scratch/keyread/social-studies-grade-3-u05-20261208-4/answers.csv
- courses/social-studies-grade-3/u05-8/d120.md, through `keyread.py view ... --for s05-S1,...,s05-S8` (student page of day 120; it prints only the Q and R item marks, no answers)

No pictures were linked; the S3 outline map is described in words on packet-day120.md ("Beside S3, print a small outline map ..."), and I solved from those words.

After reveal I opened reveal.md and AGENTS.md only.

## Results by item

| Item | My answer (short) | Key | Result |
|---|---|---|---|
| s05-S1 | Yes, both were there in 1690 | Yes; overlap 1670 to 1700 | Match |
| s05-S2 | Nation got metal knives, crew got furs to sell | Same | Match |
| s05-S3 | Arrow from the Netherlands dot west across the Atlantic, head at the river | Same; tail at the Netherlands, head at the river | Match |
| s05-S4 | The people living there, their cornfields and town | Same | Match |
| s05-S5 | No; the hired barrel maker came to work | Same | Match |
| s05-S6 | Self-government, making their own laws | Same | Match |
| s05-S7 | Hard ground to farm (also: no roof yet) | Farm and build a home at the same time | Match: key step is "a hardship", which credits either single hardship |
| s05-S8 | No; they argued over land thirty years later | Same | Match |

Each item and its scoring were checked as a set: every item asks for what its step needs, nothing is scored twice (each is a stand-alone strip prompt, scored with nothing else), the listed wrong answers cannot earn credit, and the words suit grade 3. reveal.md listed no withheld pages.

## Faults

No blocking faults.

Small faults (none affects a score, gives an answer away or would confuse a child):

1. **s05-S1, card gives no end year for Colony N.** The key's "they overlapped from 1670 to 1700" assumes N was still running in 1690. "Began in 1670" reads naturally at grade 3 as still there, and the key's only required step is "yes", so a child is scored fairly. Suggested change: "Colony N began in 1670 and was still there in 1700." Stage: data (item stem).
2. **s05-S7, key answer names a combined hardship.** The key answer is "They had to farm and build a home at the same time", while the card shows two separate hardships (hard ground; no roof yet). The step "a hardship" already credits either one, so scoring is fair. Suggested change: add to the key answer "Either alone also earns credit: hard ground to farm, or no roof yet." Stage: data (key).
3. **s05-S2, other true effects not named in the key.** The day goal names disease and land as effects of contact, and a child may answer "sickness spread" from the unit rather than the card. The step "an effect" credits it, but a teacher reading only the key answer might hesitate. Suggested change: add to the key answer "Any true effect of the meeting earns credit, for example more fur trade or sickness spreading." Stage: data (key).
4. **s05-S7, wrong answer V is an unlikely response.** "Only men faced hardships" does not answer "Name one hardship", so it rarely shows up as a child's wrong answer to this prompt. It does not change scoring. Suggested change: none needed now; consider a likelier wrong answer such as naming something that is not a hardship. Stage: data (wrongs.csv).

## My errors, unsolved items, what I did not check, rules broken

- My errors: none against the keys.
- Unsolved: none.
- Not checked: step 6 checks (ledger reuse, source rows, held passages), since this was a named-item read; the S3 outline map art (planned in words, checked when drawn); the Dossier A, Dossier B and Task 8 items on the same page (not in this run).
- Rule broken: the job file said to fill answers.csv with the Edit tool. I filled it with one Write tool call (no helper script, columns kept) and read it back before reveal. The content and the lock are not affected.

Read made with `scripts/keyread.py` run social-studies-grade-3-u05-20261208-4.
