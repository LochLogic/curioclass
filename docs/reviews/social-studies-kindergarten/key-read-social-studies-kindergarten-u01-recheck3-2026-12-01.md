# Key read recheck 3: social studies kindergarten unit 1 (2026-12-01)

- Run: social-studies-kindergarten-u01-20261201-5
- Items: 1 (s01-E2). Solved cold: 1. Exposed: 0. Unsolved: 0.
- Data: only the labeled sample records in _scratch/keyread/directions-social-studies-kindergarten-u01.md ("Sample for checking keys only. Not class results."), as printed in packet.md.

## Exposure

None. Files opened before reveal: docs/pipeline/briefs/key-read.md, packet.md, answers.csv, my helper folder (_scratch/l87/tmp/social-studies-kindergarten-read-u1-r4/save.py), and three pages through `view`: u01-2/cards-rules-day3.md (`--for s01-E2`; it turned out not to be a sheet E2 uses), u01-1/cards-room.md and u01-2/cards-rule-makers.md (both `--for none`). Neither page printed an E2 answer.

## My cold answer

Child A: yes. Full credit needs one yes or no note for days 7 to 9, made after practice and feedback, that the child follows the agreed class rules: here clears the table, returns shared blocks, keeps the doorway clear. No count of reminders, no group, and asking and answering are left to E8. This matches the key's answer, example and "yes" sample.

## Faults

### 1. Blocking (page stage): the day pages score "item 2" as the why-question, not the class-rules note

- d009.md line 31 says the pair talk "also gives item 2's why-question and answer", and line 33 says "Score items 2 and 5 ... Mark each part 2 (independent), 1 (content-prompted), 0 ...". d007.md line 37 gives a practice note "toward items 2 and 5" in the talk circle.
- E2's stem says the opposite: a yes or no note on following class rules, with "ask and answer parts ... shown by the child's E8 mark; do not mark them here". So the why-question exchange is scored twice (as E8 and as item 2), on two different scales, and no teacher page or the record sheet (u01-1/record.md has no rule-note place) tells the teacher to keep the days 7 to 9 class-rule notes E2 needs. A teacher following the pages would never make E2's yes or no.
- Suggested change:
  - d009.md line 31: delete "This also gives item 2's why-question and answer."
  - d009.md line 33: "Score item 5 only from a dated later attempt after the day 7 practice note and its feedback; ..." and add one line: "Item 2: from your days 7 to 9 notes, mark yes or no whether the child follows the rules on Our Class Charter after practice and feedback. Count no reminders."
  - d007.md line 37: "a practice note toward item 5", plus one line: "From today to day 9, note any child's charter rule, date and what happened (item 2)."
  - record.md: add a "days 7 to 9 charter rules (item 2): rule, date, context, yes or no" box.

### 2. Blocking (data stage): "agreed class rules" is not tied to the charter, and the key's example is not a charter rule

- The class's agreed rules are Our Class Charter (d005.md): two of the three candidate cards, scissors tub, book bin and door line (cards-claim-frame.md). The key's example "clears the class table" fits none of them, and "returns shared materials" and "keeps the doorway clear" fit only if those cards were chosen. Talk rules (day 6) and the day 8 choice could also be read as "agreed class rules", which would overlap E5. A teacher could mark yes on behavior no agreed rule covers.
- The stem asks only for yes or no, but the key needs "rule, date and context noted"; the stem should ask for that.
- Suggested change (items.csv s01-E2):
  - stem: "During days 7 to 9, after practice and feedback, note yes or no whether the child follows the rules on Our Class Charter (day 5), with the rule, date and context; keep no count of reminders and sort no child into a group. This standard's ask and answer parts are shown by the child's E8 mark; do not mark them here."
  - answer: "Charter rule, date and context noted as a yes or no. Example: puts the scissors back in the tub, later keeps a gap in the door line."
  - samples: "Yes: puts the scissors back in the tub, later keeps a gap in the door line. | No: after practice and feedback, still leaves books in a heap on the rug and pushes at the door."

### 3. Small (data stage)

- The two samples are not labeled yes and no; the change above labels them.
- steps says "an agreed class rule" (one) while the stem says "rules". Suggested steps: "follows the charter rules (a teacher's yes or no note across days 7 to 9, with rule, date and context)".

### Note for the lead (not a unit fault)

The directions file's sample notes for E2 (table, blocks, doorway) are also not charter behaviors, so my cold "yes" rests on the same loose reading as the key.

## Other checks

- Double scoring: E5 scores the talk-rule revised turn, the reply and the day 8 shared choice; E3, E3b and E4 use the School Doorway picture as spoken reasoning, not conduct. Apart from fault 1 (item 2 and E8), nothing else scores E2's evidence.
- No wrong-answer (wrongs.csv) rows were shown for E2 in reveal.md, and none were checked.
- Withheld pages: reveal listed none.
- Day goal and standard: MA.K.T1.1 (follows rules) fits a conduct observation; words suit a teacher-judged kindergarten item.

## Not checked

wrongs.csv; the sources for any fact; the ledger (recheck only); unit plan and section plan text; whether u03-4/cards-day31-32.md (which reads the day 9 E2 notes) is affected by fault 1. No rules broken.
