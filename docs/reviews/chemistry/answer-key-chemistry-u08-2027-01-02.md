# Cold key read: chemistry unit 8, 2027-01-02

- Run: `chemistry-u08-20270102-1`, a full read by a new reader.
- Items in the pack: 20 (s08-X103 to s08-X110, s08-T1a, T1b, T2a, T2b, T2c, T3a, T3b, T3c, T4a, T4b, T4c, s08-X112).
- Solved cold: 20. Exposed: 0. Unsolved: 0. Every answer agrees with its key.
- Blocking faults: none. Small faults: 8, listed below.

## Exposure

None. No answer was seen before reveal. Project files opened before reveal:

- docs/pipeline/briefs/key-read.md, _scratch/keyread/directions-chemistry-u08.md, and the run's packet.md and answers.csv
- 15 item pictures named in the packet. All were drawn and matched their text.
- Through `view`, linked to items: u08-1 anchor-sheet (X103), exit-104 and path-fan (X104), exit-105, reaction-frames and particle-audit (X105); u08-2 exit-106, emission-frames and decay-sheet (X106), exit-107, dice-record and repair-strips (X107), exit-108, clock-frames and clock-sheet (X108); u08-3 exit-109 and energy-cards (X109), exit-110 (X110), fresh-cases (X112)
- Through `view` with `--for none`: u08-3 repair-routes and readiness
- The CLAUDE.md files loaded by themselves. They only point to AGENTS.md, which was read after reveal.

The station displays and the linen and dose page were printed in the packet. My one helper file is `_scratch/l87/tmp/chemistry-read-u08/save_20270102_a.py`.

## How the scoring held up

- Each stem asks for what its note requires, apart from the small wording gaps below.
- The 20 points add up: T1a and T1b are 4 each, T2a to T2c are 2 each, and the six T3 and T4 items are 1 each.
- One slip costs one point. This holds for a missing neutron, a forgotten incoming neutron, swapped process names, a missing alpha cluster, an electron taken from the shells, and a new element after gamma.
- Right answers in other words score, and the listed wrong answers do not.
- key-nucleus.md agrees with the item notes.
- No page was held back, and no page prints an answer as a choice.

## Small faults

None of these marks a right answer wrong, stops a student from doing the task or gives an answer away.

1. **s08-X105, wording.** The note needs energy to leave "by a labeled path". The stem says only "show how energy leaves". Small because a path must be named to show how energy leaves, and the day teaches labeled arrows. Change the stem to "show with a labeled arrow how energy leaves". Stage: data.
2. **s08-X110, examples in the note.** The examples of a condition leave out the half-life, a likely right answer. Small because "such as" already lets it score. Add "the half-life" to the examples. Stage: data.
3. **s08-T1a and s08-T1b, wording.** "Write the total of protons and neutrons" could be read as two totals, such as 94 protons and 146 neutrons on each side in T1a. Small because the day pages teach one joined total. Change to "Write the total number of protons and neutrons together", and say in the note that matching separate totals also earn the third point. Stage: data.
4. **s08-T3c, accepted words.** The note says "beta-minus decay". Small because beta minus is the only beta decay taught, so "beta decay" means the same thing. Add "or beta decay". Stage: data.
5. **s08-T4a, note narrower than the sheet.** The sheet says "nuclear fuel" and does not say that it splits. The note says "nuclei that change in fission". Small because day 109 teaches nuclear fuel that splits. Change to "nuclei that change, by splitting or joining". Stage: data.
6. **s08-T3c, recall.** Students already drew carbon-14 becoming nitrogen-14 on the day 106 decay sheet. Small because notes are away on day 111, so nothing is given away, but the item tests memory as much as a new case. Record the overlap in the section plan, or use another beta-minus nucleus. Stage: section plan.
7. **s08-X110 and s08-X109, overlap.** Record 2 on day 110 uses the same pair of bars as day 109, with new fuel names. Small because the two items ask for different work. Change the bar lengths or the picture. Stage: section plan.
8. **Ledger row, day 108.** The row for 40 parents with a seven-year half-life says "Two halvings in 14 years". The day page works three halvings, 40 to 5, in 21 years. No item uses the row. Correct the row. Stage: data.

## Full-read checks

- **Reuse.** Filtered ledger searches for carbon-14, half-life, linen, detector, fission, scattering, dice, equal masses, parents and protons found no case, story or picture reused from an earlier course. The nearest results share only a word, such as the detectors in grades 6 and 8 and "Juniper and Linen" in grade 7. Inside chemistry, day 64 also compares equal masses, in a different case. These searches are by word, so they can't prove that no case is reused.
- **Held cases.** Days 103 to 112 do not print or read out a held check case before its check. Day 109 asks in general what could make a detector's reading smaller. That is teaching, not the T4c case.
- **Sources.** data/plans/chemistry/sources.csv has a row for each main outside fact: carbon-14's half-life of 5,730 years (C8S2), carbon-14 to nitrogen-14 (C8S14), added carbon changing a date (C8S15), the six-gram pellet and one ton of coal (C8S3), gold foil (C8S10), fission and fusion (C8S4 to C8S7), decay kinds (C8S8, C8S9), and dose and shielding (C8S11 to C8S13). I read the rows only. I opened no outside page, so I only judged that the facts agree with the rows and with general knowledge.
- **Browser check.** C8S17 is already marked as one. Its row says that no claim rests on it.

## Not checked

- **s08-P112-1 to s08-P112-7 and s09-R1 to s09-R5.** The directions name them, but the pack did not include them as items and printed only their ids. They were not solved cold. I saw their text and answers in the section plan after reveal, so another reader would have to do it.
- key-models.md and key-clock.md were not opened.
- The pictures of the practice sheets were read as text and labels, not looked at as drawn images.
- s08-X112 was solved from the made-up finished strip in the directions, not from real student work.

## My own errors and rule slips

- Errors in answers: none.
- After reveal I listed file names twice with a file finder (the chemistry plan files, and whether this report existed). The reading rules allow only the Read tool.
- I sent some independent views, reads and ledger searches together instead of one at a time. The save and the reveal were separate, and the save was confirmed first.
- No command was denied.
