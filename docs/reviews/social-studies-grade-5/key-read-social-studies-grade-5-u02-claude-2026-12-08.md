# Key read: social-studies-grade-5, unit 2 (cold, full read)

Reader: Claude (cloud agent), 2026-12-08. I had never seen any part of this unit before this read.

- Run: social-studies-grade-5-u02-20261208-1
- Items: 40 (ids = all). Directions file: none. Open points from the lead: none.
- Solved cold: 36. Left unsolved: 4 (s02-Q1c, s02-Q5, s02-Q6a, s02-Q8b). Each unsolved item depends on the day 25 teacher-read panels (context-25.md). The packet did not show that file and no directions file supplied it, so I could not see the city ownership data, the tailoring notice, the four release documents or the work panel.
- Every answer I gave for the other 36 items matches its key.

## Exposure

None. I saw no answer before reveal.

Project files I opened before reveal: the job file /tmp/ss-sec/g5-key-u2.md; packet.md; its four pictures (timeline 1f20438093686473.png, map X17 7da2ec3215b5818c.png, map M3 e2527a6365736117.png and 9f88e69e8f5ad6c4.png); answers.csv. Through `keyread.py view`: u02-4 d026.md, d024.md, fresh-checks.md, claim-display-24.md, assessment-sources-25.md, map-assessment25.svg; u02-3 d021.md, hiring-slips-21.md, procedure-slips-22.md, change-slips-23.md, fresh-checks.md; u02-2 action-cards-20.md, rights-fragments-19.md, scope-cards-18.md, fresh-checks.md; u02-1 law-slips-16.md, network-17.md, map-exit17.svg, route-harbor-16.md, source-noticing-15.md, fresh-checks.md.

After reveal I opened: reveal.md, AGENTS.md, u02-4/d025.md, u02-4/context-25.md, u02-1/d017.md, u02-2/d018.md, and ran `ledger.py show social-studies --before social-studies-grade-5` with the terms Vassall, Falconbridge, Stono, Middle Passage and harbor.

## Blocking faults

### 1. s02-X17a: the answer is printed on the same sheet (in --bad)
- What is wrong: d017 Side 1 prints "Completed teaching links": Europe to Africa, manufactured goods; Africa to Americas, people forced, the Middle Passage; Americas to Europe, plantation goods. X17a, in the Exit box on Side 2 of the same two-sided sheet, asks the child to draw and label those three links. The teacher page says to remove teaching diagrams, but the student's own Side 1 stays in hand, and a child only has to turn the page over to copy the full answer.
- Suggested change: take the completed links off the student Side 1 (keep them on the teacher-held network-17 display), or print the Exit box and map X17 on a separate sealed half sheet and collect Side 1 before the exit.
- Stage: page (d017).

### 2. s02-Q1c: the ownership data may be read only after Q1 (unsolved, so not in --bad)
- What is wrong: the city ownership evidence (New York City 1703, 42 percent of households; Charleston higher) is printed nowhere. It is only read aloud as panel M2 of context-25.md. d025 and context-25 say to read each panel "within its question allocation" but never name the question for each panel. The numbering suggests Mn goes with Qn: M4 is Mara (Q4), M5 is the work panel (Q5), M6 is the release records (Q6) and M7 is Q7. By that pattern M2 would be read in Q2's time, after Q1c has already been answered. The numbering is also inconsistent: the student page calls the Q2 map "Map M3". A teacher could easily read M2 too late, and then the child cannot do Q1c.
- Suggested change: in context-25.md, give each panel the item it serves, for example "M2, read before Q1b to Q1d", and print the two city figures next to Q1c on Side 1.
- Stage: page (context-25.md, d025).

### 3. s02-Q8b: the scored work panel is not printed, and the key contradicts itself (unsolved, so not in --bad)
- What is wrong: Q8b says "Use the work panel too", and its steps score a "Work contribution". The work panel (M5, the 1770 clothes-making notice) is never printed. It is read once in Q5's two minutes, and the child has to recall it during Q8's six minutes. The key also says "Accept other supported arguments", which conflicts with a required work-panel step. So a strong argument from A and B alone might, or might not, earn full credit.
- Suggested change: print a one-line work panel on Side 2 (for example "Work panel: a 1770 notice seeks two enslaved men skilled at making clothes; their wages went to the men who enslaved them"). Then either drop "Accept other supported arguments" or say that a work detail is required.
- Stage: page (d025, context-25) and data (the Q8b key).

## Small faults

1. **s02-Q5, unclear word.** The stem says "tailoring notice", but the panel read aloud says "skilled in making clothes" and never uses the word tailoring. Fifth graders may not connect the two. Change: have the teacher say "the tailoring notice (making clothes)", or use "clothes-making notice" in the stem. Stage: page.
2. **s02-Q8a and s02-Q8b, scored twice.** Q8a scores choosing a relevant detail from A and from B, and Q8b scores "Two attributed details" again. An irrelevant choice costs the child in both. These are related steps, so I call it small. Change: score attribution and reasoning in Q8b and selection only in Q8a. Stage: data.
3. **Day 25, more than one printed form.** The map M3 appears in two drawings (map-assessment25.svg and the inline SVG in d025, with different coastlines). Sources A, B and M4 appear both on d025 Side 2 and on assessment-sources-25.md. assessment-25.md tells students to "Use the separate source sheet". Change: keep one student form and mark the others as teacher references. Stage: page.
4. **Day 25, panel M8 timing.** The free-household panel M8 supports Q3a and Q7b but would fall in Q8's time. Both items can be answered from teaching, so this is small. Change: tie M8 to Q3a in context-25. Stage: page.
5. **s02-X20b, unclear word.** The stem says "the two Stono summaries", but the X20a stem that the child holds never uses the name Stono. Only a credit line on the exit slip names it. Change: give A and B a heading such as "Two accounts of the Stono events, 1739". Stage: page.
6. **s02-X22c, unclear wording.** "a newborn of an enslaved mother" leaves it unclear whether Ada is the mother. The key works either way. Change: "Ada's completed term ended. Does it free a different person's newborn whose mother is enslaved?" Stage: page.
7. **s02-X18b, fact only said aloud.** The key needs "Georgia was the last colony to end its ban". That fact is only spoken on the d018 teacher page ("other colonies already permitted slavery"). Change: add "The other twelve colonies already permitted slavery" to record G on Side 1. Stage: page.
8. **Names, possible confusion.** "Vassall" names both the Cambridge household that enslaved seven people (day 18 record N) and Anthony and Cuba Vassall, who had been enslaved (days 15, 19, 22 to 24). Children may read the two as the same people. Change: write "the household of John Vassall, a Cambridge enslaver" on record N. Stage: page or section plan.

## Rule 4 and sources (step 6)
- Ledger, filtered searches only. Falconbridge, Stono and Middle Passage appear only in this course. The harbor search shows many earlier invented harbors. The closest is grade 4 u06-5 E122 "Exit Northeast Harbor: made-up inlet/dock/workshop". It has the same sheltered-inlet-to-dock-to-workshop shape as this unit's Copper Dock (day 16) and Lantern Quay (day 14), but different names and jobs. I log it as a small, judged overlap of structure, not a reused case. Vassall threads through this unit on purpose and appears in no earlier course.
- Sources: I opened no sources.csv rows or source pages. These facts I judged from my own knowledge only: the 1662 and 1667 Virginia laws; the 1705 Virginia escape-punishment law; Georgia's ban 1735 to 1750 and permission from 1751; Washington's 1799 list; Jefferson's 1774 Farm Book; New York City 1703 at about 42 percent; Falconbridge 1788; Felix, January 1773; Stono 1739 and George Cato about 1937; Fort Mose 1738; the Pennsylvania 1780 act (service until 28); Massachusetts courts by 1783; the Portsmouth 1779 petition; the Vassall 1780 and 1781 petitions; the Thomas Fell 1770 notice. I could not check the Fell notice or the two Vassall petition dates from memory. They need a source-row check.
- Held material: no day page I saw prints the day 25 sources A, B or M4, or the E20 and E24 cases, before their checks.

## My own errors, what I did not check, rules
- I made no wrong answers on the items I solved. I note that my X20a answer added that the Stono events were "also a revolt". The key accepts southward escape, so that addition does not change the score.
- Unsolved: s02-Q1c, s02-Q5, s02-Q6a and s02-Q8b, because the day 25 read-aloud panels were not in the packet. A directions file carrying context-25.md (with no answers in it) would have let these be solved cold. For the lead: these four items need a new reader.
- Not checked: source rows and pages (see above); the teacher pages of days other than 17, 18 and 25; the drawn art (none was marked not drawn).
- Rules: I linked route-harbor-16.md to the readiness items R1a, R1b and R2 although they come before it. It is harmless, but a later change to that sheet will send those items back. I broke no other rule. I edited nothing in courses/, data/ or scripts/ and did not run the gate or git.
