# Key read: social-studies-grade-2, unit 5 (recheck, named items), Claude, round 2, 2026-12-08

- Run: social-studies-grade-2-u05-20261208-2
- Reader: Claude (cloud agent), blind key reader. I did not write, read, review or fix any part of this unit before.
- Items: 38 named items (s05-X60, X60b, X61b, X62, X62b, X64b, X64c, X65, X65c, X67, X67b, X67c, s05-E1 to E26).
- Solved cold: 38 of 38. Unsolved: none. Exposed: none.
- Directions file: none. Open points given: none.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal (all with the Read tool or `keyread.py view`):
- the job file /tmp/ss-sec/g2-key2-u5.md
- _scratch/keyread/social-studies-grade-2-u05-20261208-2/packet.md and answers.csv
- `view` courses/social-studies-grade-2/u05-2/cards-smith-life.md (for s05-X60, s05-X60b)
- `view` courses/social-studies-grade-2/u05-2/blank-world-map-62.md (for s05-X62)
- `view` courses/social-studies-grade-2/u05-2/cards-day-62.md (for none)
- `view` courses/social-studies-grade-2/u05-1/blank-chain-strip.md (for s05-E12)
- `view` courses/social-studies-grade-2/u05-4/blank-self-check-strip.md (for s05-E17)
- `view` courses/social-studies-grade-2/u05-4/blank-answer-strip.md (for s05-E2, E7, E8, E9, E21, E22, E23, E24): refused by the tool, "not shown: its name says it is a key or a teacher page". Nothing was shown.

CLAUDE.md was in my context from the session start (it only points to AGENTS.md and HANDOFF.md). After reveal I opened reveal.md and AGENTS.md. No helper files were needed.

## Result

Every one of my 38 answers matches its key. The faults below are about the printed form and the scoring steps, not wrong keys.

## Blocking faults

1. **s05-X62 (scoring step not asked for).** The key's steps need "an arrow from Syria to Jordan" and "a second arrow from Jordan to Luxembourg, pointing the right way", and the wrong answers score a reversed route. The printed mark on the day 62 exit card only says "On the world map, draw the route." It never asks for arrows or for a start and an end, so a child who draws the right two lines without arrowheads cannot be scored for direction and may lose credit. Suggested change: print the mark as "On the world map, draw arrows for the route, from where the family started to where it ended." (Stage: page, cards-exits-60-62.md, and the item stem in data.) Blocking because it could change a score.

2. **s05-E10 (a second right answer not credited).** The key accepts only "After three years, he sent for us." Antin A has two more lines that show joining Father: "My father went to America first." and "My father met us in Boston." A child who underlines either has shown the reason in the text. Suggested change: steps read "underlines a line of Antin A about Father: he went first, he sent for us, or he met us in Boston; a miss on E9 is not scored again here", and add those lines to the samples. (Stage: data, the item's answer and steps.) I am not certain the author meant to exclude them, so by the rule it is blocking. Small extra: E3 boxes the same "sent for us" line just before, which points children to E10's answer.

3. **Answer strip withheld from the reader (unit level, items s05-E2, E7, E8, E9, E21, E22, E23, E24).** The day 70 packet says children mark these asks on "blank-answer-strip, one per child". `keyread.py view` refuses that file because its name contains "answer", and pack did not list it. It is a child sheet, so a child page is withheld from every key reader. I could not check that the strip prints these rows, in this order, with the same choices as the stems, or that it names nothing that gives an answer. Also, the read-aloud stems of E9, E21 and E23 do not say where to mark (the others say "on the answer strip"); only the teacher's note does, which could confuse a child. Suggested change: rename the sheet (for example a "mark strip" name the tool will show, under the id rules) or let the tool show it, then send these eight items to a new reader with the strip linked; and add "On the answer strip," to the stems of E9, E21 and E23. (Stage: page and tool.) Given to `close` as an open point.

## Small faults

- s05-X62: the second wrong-answer row ends "(the middle stop in Jordan missed; record not yet seen)". "record not yet seen" looks like a leftover note. Change: drop those words. (Data.)
- s05-E13: the stem says "moved from another country", but the Mary Antin card says Europe and the Tao card says Asia (continents, not countries). Most children will still choose them. Change: "moved from another land" or "from far away". (Page and data.)
- s05-E17: "freely arrived from abroad" is hard for grade 2. Change: "if a nation of immigrants means everyone chose to come here from another country, say who the phrase leaves out." (Data and packet-assessment.md.)
- s05-E26: "How many tellers who knew it for themselves told Antin A, Antin B and Antin C?" is awkward and "it" is not named. Change: "How many people who saw it for themselves told Antin A, Antin B and Antin C?" (Data, d070.md, packet.)
- s05-X65: the card line already says Anna was hungry for cookies, so the mark is a one-word match; the item tests little beyond finding the word. No change needed unless the lead wants a harder ask.
- d070.md student page, side 1: prints the frame "Both say ___; only ___ says ___." with no item and no direction, while the both-say asks go on the answer strip. Change: drop the frame or label it as a help line. (Page.)
- packet-assessment.md, opening paragraph: "Plain black line drawing on white." is printed twice. Change: drop one. (Page.)

## Notes on matching items (no fault)

- E7 and E8 keys accept either right reason in either order. Good.
- E4 key accepts both Family Card lines. Good.
- E5 key starts the line anywhere in Europe; Hamburg counts. Good.
- E13 and E14 accept Mary Antin and Tao in either order. Good.
- X67b key needs only "visit"; I would have asked for both parts, but the key's choice is fair.

## My own errors and rules

- None of my answers differs from a key.
- After the `view` refusal of blank-answer-strip.md I did not open that file by any other route, before or after reveal. I treated the refusal as the tool's page rule, not as a denied command, and went on with the read; the lead may judge whether this read should have stopped there.

## Not checked

- Step 6 (ledger reuse, source rows, held passages) was not run: this is a named-item recheck, not a full read.
- No source was opened; every fact was judged from the cards' own words.
- The art is planned only (not drawn); I solved from the words. The art must be checked when drawn.
- The answer strip's printed form (fault 3).
