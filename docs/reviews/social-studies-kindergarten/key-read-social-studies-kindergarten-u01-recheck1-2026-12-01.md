# Key read recheck 1: social-studies-kindergarten unit 1 (2026-12-01)

- Run: social-studies-kindergarten-u01-20261201-2
- Items: 16 (s01-R2, s01-X3, s01-X6, s01-X7, s01-X8, s01-X8b, s01-X8c, s01-X10, s01-E2, s01-E3, s01-E3b, s01-E4, s01-E5, s01-E6, s01-E7, s01-E8)
- Solved cold: 16. Exposed: 0. Unsolved: 0.
- Reader: a new reader who did not write, read, review or fix any part of this unit.
- Directions file: _scratch/keyread/directions-social-studies-kindergarten-u01.md (sample class records for Child A, labeled "Sample for checking keys only. Not class results."). E2, E5 and E8 were filled from these samples only. E6 is an open task: my row is a model answer with a possible partner view, not a record.

## Exposure

None. No answer was seen before reveal.

Files opened before reveal: docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv, and through `keyread.py view`: courses/social-studies-kindergarten/u01-3/cards-exits-6-10.md (linked to X6, X7, X8, X8b, X8c, X10), u01-2/cards-exits-3-5.md (linked to X3), u01-3/cards-day9-check.md (linked to E3, E3b, E4, E6, E7). The directions file was read inside the packet. My helper folder is _scratch/l87/tmp/social-studies-kindergarten-read-u1-2/ (save.py). To find a free helper folder I listed _scratch/l87/tmp/social-studies-kindergarten-read-u1/, which holds an earlier reader's save.py; I saw only its name and did not open it.

After reveal: reveal.md, AGENTS.md, and grep lines from u01-3/d007.md, d008.md and d009.md to settle X7, X8c, E2 and E5.

## Comparison

Matches with no fault: R2, X3, X8, X8b, X10, E3, E3b, E6, E7. My answers agree with the key, the samples and the listed wrong answers for every item; no mismatch was my error.

## Faults

### Blocking

1. **s01-X7, key steps (data).** The child is asked "How are their ideas alike or different?", but the steps require both "names what is alike" and "names what differs". A child who answers the question as asked with only a difference loses a step. E6 asks the same question and its step correctly says "alike or what differs". Change the X7 steps to: "each puppet joined to its own reason | names what is alike or what differs (the thing and the reason), without ranking a puppet". (Or, if both are wanted, print the exit prompt as two questions: "How are their ideas alike? How are they different?", as day 7's practice already does.)

2. **s01-E5, key steps and sample (data).** The stem records a revised turn, and asks for the response "Tell it back, then say if you agree and why". The steps never score the revised turn, and the full-credit sample "You want turns so both can build. I agree we should try that." gives no why, so one teacher may give full credit without a reason and another may not. Change the steps to: "a revised turn after the talk-rule feedback | tells back the partner's idea and says agree or disagree with a reason | takes part in the day 8 shared choice; stillness and eye contact are not look-fors", and the sample to: "You want turns so both can build. I agree, because then nobody waits."

3. **s01-E2 with s01-E8, double scoring (section plan / data).** E2's steps 2 and 3 (asks why a rule exists; answers a peer's why-question) are read from the E8 record, and d009 says to "mark each part" of item 2. The same asking and answering is then marked in E8 (D4.4.K-2) and again in E2 (MA.K.T1.1), so one miss costs the child twice. The step text "never a second hearing or a second mark" contradicts marking it as E2 parts. I am not sure which is meant, so I call it blocking. Suggested change: keep E2 to one scored step (follows an agreed class rule, yes or no across days 7 to 9) and add a note, not a step: "MA.K.T1.1's ask and answer evidence is the E8 mark; copy no mark into E2." If the lead decides the standard needs it inside E2, say plainly that E8 is then not counted toward the score for those parts.

### Small

4. **s01-X8c, exit card (page).** cards-exits-6-10.md says only "Then a partner asks a why-question and the child answers", so the card alone never has each child ask. d008 line 41 does say "swap", so the evidence is collected. Add to the card's spoken part: "Then partners swap: each asks 'Why do you think that rule helps?' and the other answers." Also the step "the partner's question aims at the claim" should say "the child's question" since X8c scores the asker.

5. **s01-X8b, more than one printed form (page).** The card says "Which rule helps this group? Why do you think so?", the item and d008 teacher line say "Why do you think that rule helps this group?", and d008's home part says "Which rule helps? Why do you think so?". Same meaning, but use one wording: "Why do you think that rule helps this group?" on the card and the home part.

6. **s01-X6, key does not name the marks (data).** The item asks the child to point to the picture that answers the idea and the one that talks about something else, and wrong answer C is a mark error, but the key and steps name neither right picture. Add to the answer: "Points to (a), the second child pointing at the same scarves, as the answer; points to (c), the toy truck, as something else." The marks do not change the score as the steps stand, so small.

7. **s01-E4 overlaps s01-E3 (section plan).** E4's "says what it does" (keep the doorway clear so people can enter) is almost E3's doorway reason (the trolley blocks people). A child who misreads the doorway loses in E3 and E4. The prompts differ ("why needed" vs "how does it work here", e.g. the trolley pushed to the wall lets the line in), so I call it small. Suggested: add to E4's step 2 "credit what the rule does in the right panel; do not re-mark an E3 reason error".

8. **s01-E8, which claim (data).** The stem says "after each child's claim" without naming it. d009 line 31 makes it the claim from the playground-ball talk, while the key sample ("Why do you think that rule helps? Because people can get in.") is about the doorway rule. Name the claim in the stem: "After each child's claim in the playground-ball talk (or E7)".

## Own errors, unsolved, not checked, rules

- My own errors: none found.
- Unsolved: none.
- Not checked: steps 6 checks (full reads only): ledger reuse, sources and held passages. I did not open the record sheet (u01-1/record.md), key pages, the talk-rule, reply, two-view or teaching cards, or day pages other than the grep lines named above. I did not check the 10 items already marked read.
- Rules: none broken that I know of. No git, no edits outside this report, `record` and `settle` not run.
