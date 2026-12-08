# Key read: social-studies-grade-1 unit 4, round 2 (Claude, 2026-12-08)

Run: social-studies-grade-1-u04-20261208-2. Items: 21 (s04-E1, E2, E2b, E3, E3b, E4 to E16, E16b, E17, E18).
Solved cold: 21. Exposed: none. Unsolved: none.

The reader had not written, read, reviewed or fixed any part of this unit before this run.

## Exposure

None. Before reveal I opened only the job file, packet.md, answers.csv and these pages through `keyread.py view`:

- courses/social-studies-grade-1/u04-3/packet-day40.md (first with `--for none`, then again linked to all 21 items)
- courses/social-studies-grade-1/u04-3/d040.md (student page only; linked to all 21 items)
- courses/social-studies-grade-1/u04-2/story-term-strip-and-citizens.md (E14, E15, E16, E16b)
- courses/social-studies-grade-1/u04-2/story-town-card-and-jar.md (E9 to E13)
- courses/social-studies-grade-1/u04-2/cards-offices-and-helpers.md (E8, E9)
- courses/social-studies-grade-1/u04-2/d035.md (student page only; E8, E9)
- courses/social-studies-grade-1/u04-1/story-garden-election.md (E1, E2, E2b, E4 to E7)
- courses/social-studies-grade-1/u04-1/story-kite-club.md (E3, E3b, E6)
- courses/social-studies-grade-1/u04-1/story-day32-cases.md (E3, E3b)

The packet listed no pages the items print on; the day 40 packet and day 40 student page hold them. Reveal held back no pages. After reveal I read d040.md (teacher page) and AGENTS.md.

## Comparison

Matches the key: E1, E2, E2b, E3b, E4, E5, E6, E7, E8, E9, E10, E11, E12, E13, E14, E15, E16, E16b, E17, E18.
Mismatch: E3 (key's scoring, below).

## Faults

### Blocking

1. **s04-E3: the key scores more than the stem asks.** The stem says "Name two groups whose members might want different things." The key's step is "names two groups and, for each, a thing its members might disagree about." A child who names two groups (my cold answer: a class and a sports team) has done what was asked but would not meet the step. That changes a score. Suggested change: either reword the stem to "Name two groups. For each one, say a thing its members might want differently." or cut the step to "names two groups whose members could want different things." Stage: section plan (item stem and steps), data.

2. **s04-E17: the student page gives no place to circle the choice.** The teacher page, item 4, says "Paper: circle vote for Nell again or vote for someone else", and E17's first step is "circles a choice". The student page's line 6 prints only "Draw the deed. Then draw why it matters." with a `{sketch}`; nothing printed says "Circle one" or shows the two choices. If the sketch does not carry them, the child has no mark to make and the step can't be scored from the kept sheet. Since I'm not sure, I count it as blocking. Suggested change: add a line to the student page before 6: "**Circle one: Vote for Nell again. Vote for someone else.**" (or put the two choices in item 6's sketch and say so in the packet's item 4 sheet). Stage: page.

### Small

3. Student page line 3, "Circle the fair rule cards", is not scored by any item and has no `[[id]]`. The packet's item 2 sheet shows only a covered box, a ballot and two counters, so every card is fair and nothing is tested. Suggest: drop the line, or add an unfair card (for example a ballot counted twice) and an item to score it. Stage: page.
4. The student page numbers 1 to 6 but the teacher page and packet number "Item 1" to "Item 4". A teacher could mix them up. Suggest using the same numbers in both. Stage: page.
5. The s04-E5 stem quotes the rule card as "votes once and privately", leaving out "Each vote counts equally", which the read-aloud card includes. The item can still be solved, but the stem should match the card. Suggest: "The rule card says each member votes once, privately, and each vote counts equally." Stage: data.
6. The s04-E9 full-credit sample begins "No." in answer to a "Why" question. Suggest dropping "No.". Stage: data.
7. The s04-E1 key is written as "seven is more than four". The teacher page tells the teacher to change it to eight and five if day 34 was seven and four. That works, but a key that depends on class data is easy to miss. I note it only. Stage: page.

## My own errors, what I did not check, rules

- No errors of my own found. My E3 answer gave only the groups, which is the mismatch above.
- I treated this as a named-items read, not a full read, so I did not run the step 6 checks: ledger reuse, source rows, and held-passage timing.
- I did not view d032 to d034, d036 to d039, d041 to d043, the repair or exit cards, or the claim frame sheet.
- Rules: I filled answers.csv with the Edit tool and not with Python's csv module, as the job file said to. I ran no git. I edited nothing except this report.
