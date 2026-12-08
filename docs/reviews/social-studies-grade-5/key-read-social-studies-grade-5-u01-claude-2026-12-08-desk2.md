# Key read: social-studies-grade-5, unit 1, named items (desk2)

Reader: Claude (cloud agent), 2026-12-08. Cold reader: I did not write, read, review or fix any part of this unit before.

- Run: social-studies-grade-5-u01-20261208-3
- Items: 12 (s01-Q1a, s01-Q1b, s01-Q1c, s01-Q2a, s01-Q2b, s01-Q3, s01-Q4a, s01-Q4b, s01-Q4c, s01-Q4d, s01-Q5, s01-Q6)
- Solved cold: 12 of 12. s01-Q2b was solved as a model built from the day 8 Penn sources, since no sample of a
  child's retained notes was given (see "Unsolved and limits").
- Directions file: none. Open points from the lead: none.

## Exposure

None. Files opened before reveal, in order:

1. /tmp/desk/k3-1.md (the job file)
2. _scratch/keyread/social-studies-grade-5-u01-20261208-3/packet.md
3. `view` of courses/social-studies-grade-5/u01-4/assessment-sources.md, --for all 12 items
4. the linked picture of map-assessment.svg (pictures/4bce2f24c91c9195.png, as named by `view`)
5. `view` of courses/social-studies-grade-5/u01-3/research-notes.md, --for s01-Q2b
6. `view` of courses/social-studies-grade-5/u01-3/d009.md, --for s01-Q2b (looking for the Penn research day; it was
   not that day, so this link is extra)
7. `view` of courses/social-studies-grade-5/u01-3/d008.md, --for s01-Q2b
8. answers.csv (filled with the Edit tool)

CLAUDE.md was shown to me by the environment at start; I did not open AGENTS.md until after reveal.

## Results by item

All twelve of my answers agree with the key's answer. The faults below are about scoring steps and printed sources,
not about the key's answers.

| Item | My answer vs key | Verdict |
|---|---|---|
| s01-Q1a | match (deaths harmed communities) | pass |
| s01-Q1b | match (Aquinnah communal vs English private) | pass, small fault |
| s01-Q1c | answer matches; key step 2 scores something not asked | blocking |
| s01-Q2a | match | pass, small fault |
| s01-Q2b | match to the key's sample (preface finding, card 6 limits, Penn citation) | pass |
| s01-Q3 | answer matches the mechanism; key step 2 scores something not asked | blocking |
| s01-Q4a | match, all 13 | pass |
| s01-Q4b | match (oats, wheat, tobacco) | pass |
| s01-Q4c | match (B, D, A, C) | pass |
| s01-Q4d | match (circle in Massachusetts) | pass |
| s01-Q5 | match | pass |
| s01-Q6 | match | pass |

## Blocking faults

### s01-Q1c: step 2 scores source mediation, which the item never asks for

- What is wrong: the stem is "Use card 2. Explain one dispute linked to King Philip's War." The key's steps are
  "Specific grievance | Named conflict linked with source mediation". The war is already named in the stem, so the
  only new demand in step 2 is the "source mediation" (that Easton recorded or mediated the complaints). Nothing on
  the page asks the child to say who reported the dispute, and the only place "mediates" appears is the sheet's
  footer line ("Summaries; Easton mediates leaders' complaints."). A child who writes "Before the war, the leaders
  said English documents claimed more land than was agreed" has fully answered the printed question but loses step 2.
  That is the key marking a right answer wrong.
- Suggested change (either one): change the stem to "Use card 2. Explain one dispute linked to King Philip's War, and
  say who recorded it." or change step 2 to "Dispute linked to King Philip's War".
- Stage: data (item steps), or page if the stem changes.

### s01-Q3: step 2 scores "other influences not erased", which the item never asks for

- What is wrong: the stem is "Use card 4. Explain English influence despite other nations' exploration." The key's
  steps are "Institutional mechanism | Other influences not erased". Card 4 gives only two English charter facts and
  says nothing about other peoples' or nations' influence remaining. A full answer to the printed question (English
  charters set up elected deputies and English-law limits that kept being used, so English ways lasted) loses step 2
  unless the child adds a qualification nobody asked for. The key marks a right answer wrong.
- Suggested change (either one): change the stem to "Use card 4. Explain why English influence lasted though other
  nations explored. Name one other influence that remained." (and give card 4 a detail to support it), or drop step 2
  and keep "Influence proves English superiority" as the wrong answer it already is.
- Stage: data (item steps), or page and source sheet if the stem changes.

## Small faults (log each with `plan.py defect`; none should go in --bad)

1. s01-Q1c, card 2 does not say whose leaders. "Leaders disputed English documents" never says Native or Wampanoag
   leaders, and the card does not name the war; the child must bring both from earlier days. Small because the stem
   names the war and the dispute itself is clear. Suggested change: "Easton, 1675: Wampanoag leaders disputed English
   documents claiming extra land before the war." Stage: page (source sheet).
2. Source sheet footer "Easton mediates leaders' complaints" is hard for grade 5 ("mediates" is not glossed) and reads
   as present tense. Suggested change: "Easton, a colonist, listened to the leaders' complaints and wrote them down."
   Stage: page.
3. s01-Q1b key asks for "specifically attributed Aquinnah communal practices". A child who writes "Native people"
   instead of "Aquinnah" may be marked down though the stem does not ask for attribution. Small because card 1 names
   Aquinnah and the not-a-universal-model point is the unit's own rule. Suggested change: add to the key "Accept Native
   or Aquinnah; do not accept all Native peoples everywhere." Stage: data.
4. s01-Q2a stem says "religious aims" but card 3 gives what each colony did (enforced, protected), and the day goal says
   "why two colonies were founded". The answer still works. Suggested change: "Compare how the two colonies treated
   religious disagreement." Stage: page.
5. s01-Q3, card 4 has no detail about other nations' exploration or about English language, both named in the stem and
   day goal; the child relies on earlier days. Suggested change: add one line to card 4, for example "Dutch and French
   explorers also claimed land nearby." Stage: page (source sheet).
6. s01-Q4a, number 2 is printed on two separate shapes (Massachusetts and its northern part). The key and wrong
   answer N/"Maine is a fourteenth colony" cover it, but a child may think a number is missing. Suggested change: add
   "(two parts)" beside the second 2, or a note under the name bank. Stage: page (map).
7. s01-Q2b key mentions an "II/III council finding" as an allowed retained finding. I did not see where that finding
   comes from (it is not on the d008 student page I viewed), so I could not check it. Note only.

## Unsolved and limits

- No item left unsolved. s01-Q2b scores a child's retained day 8 notes; no sample was given, so I solved it as a model
  from the day 8 preface fragments and card 6, and wrote what finished work must show. I did not see a real record.
- Not checked: teacher directions for day 13 (not needed to settle a difference); step 6 checks (ledger reuse, fact
  sources, held passages), since this is a named-items read, not a full read; s01-Q7 (not in my ids).
- The extra `view` of d009.md --for s01-Q2b links a page s01-Q2b does not use; a later change to d009 may send
  s01-Q2b back needlessly.

## Rules I broke

- I opened the job file with `cat` before reading its rule that files are opened with the Read tool only. Every file
  after that was opened with Read or `keyread.py view`.
- I made no helper folder (none was needed) and ran no git, no gate and no edits outside answers.csv and this report.
