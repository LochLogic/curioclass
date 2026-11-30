# Cold key recheck: social-studies-grade-4 unit 1, items s01-X3 and s01-X3b (2026-11-30)

Run social-studies-grade-4-u01-20261130-9. Two named items, not a full read. The reader had not worked on this unit.
**One item was solved cold (s01-X3). The other (s01-X3b) was solved after exposure, so it does not count as cold.**

## Exposure

- **s01-X3b: exposed.** The job's {open} text said "Whether to keep the Hualapai lands inset without asking the Tribe
  waits for the owner's decision." Hualapai is the answer to this item. The reader saw that before opening the packet.
  The reader noticed the match only after reveal, so the locked method note does not mention it. The same name is
  also the label on the inset, and the answer was worked out again from the drawing. It is still exposed.
- **Suggested change for the lead (stage: job file).** Give the next new reader an {open} text that does not name the
  nation, such as "Whether to keep the day 3 lands inset waits for the owner's decision." Add the full sentence
  after that reader's reveal.
- s01-X3: none.

Project files opened before reveal: docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv, its two
pictures (8d2dc75228ada9e9.png and 9a2ac9617792a03f.png), and, through `view --for s01-X3,s01-X3b`, exit-03.md and d003.md
in u01-1. The reader also made and opened helper files in _scratch/l87/tmp/social-studies-grade-4-read-u1/ (the d003
view, and the inset drawn from the packet). CLAUDE.md and the saved memory index were loaded automatically. Neither
gave an answer. AGENTS.md was read after reveal. The job itself came in the launch message, not a file.

The reader looked at both exit maps as drawn pictures. The inset was drawn in a browser from the packet's SVG. The
physical map is the tool's own picture, and the reader did not draw it again. The inset's line from "Hualapai" ends in
the striped area, and its patterns match its key.

## Faults

### s01-X3: two printed forms that help the child differently (stage: page, data and section plan)

Two versions of the Exit Physical Map are set out for students:

- **d003.md, Side 2:** the index gives clues about place ("the long range in western Mexico", "the smaller desert
  patch farther northwest"). It never says which number goes with which name. The teacher directions say to uncover
  this map, and the Print line lists it with only the inset and half slip for the exit.
- **exit-03.md:** the index says "Sierra Madre Occidental 1; Mojave Desert 2", so it matches each name to its patch
  number, much as the key does. materials.csv lists exit-03.md as a student master "with the Exit Physical Map", and
  the section plan says to keep exit-03.md unseen until the exit and print the shared masters. Its teacher note says
  the map is "also" on Side 2.

Depending on the page, a child either uses the location clues or copies the numbers. The same score would not mean
the same thing.

Suggested change: keep the d003.md Side 2 map as the only form.

1. In exit-03.md, remove the "Exit Physical Map" heading, the map and the line "Index: Sierra Madre Occidental 1;
   Mojave Desert 2. Hatching: mountain range. Dots: desert. Sources 3G and 3D." Keep the inset and both questions.
2. In its teacher note, change "The Exit Physical Map is also on day 3's Side 2." to "The Exit Physical Map is only
   on day 3's Side 2."
3. In materials.csv, change "held exit-03.md, with the Exit Physical Map and the Exit Lands Inset" to "held
   exit-03.md, with the Exit Lands Inset; the Exit Physical Map is only on Side 2".
4. In the section plan's day 3 "Materials/print" line, change "held Physical Map" to "Exit Physical Map (Side 2
   only, covered until the exit), held Exit Lands Inset".

### s01-X3: the prompt does not ask for what full credit needs (stage: section plan and data, then page)

"Mark" could mean trace, shade, circle or write a name. The key needs each name matched to its patch, and the strong
sample is "Range 1; desert 2." But the scoring step says only "Marks both named landforms." A child who circles both
patches without names has followed the prompt and arguably met that step, without showing which is which. Two blank
lines under this map task also suggest a written answer.

Suggested changes:

- Stem, in items.csv, the section plan and exit-03.md: "Label Sierra Madre Occidental and Mojave Desert on Exit
  Physical Map."
- Scoring step: "Labels each named landform on its own patch, using the index and patterns. Any understandable
  spelling or short form counts. A name written beside its patch with a line to it counts." Update both samples to
  match, and generate key-03.md again.
- In exit-03.md, remove the two blank lines under this item. Keep the lines under s01-X3b.

s01-P2-E and s01-P4-E also use "Mark" with two names. They were not in this run. Check them for the same problem.

## Comparison with the key

- **s01-X3:** the reader's places match the key: the range at 1, the desert at 2. The wrong answer and the weak sample
  (the white country line marked as the range) earn no credit. The answer agrees, but the faults above remain.
- **s01-X3b:** the answer matches (Hualapai, the Hualapai Tribe or Hualapai Nation). The reader did not list the
  people's own name, Hwal'bay, which the key also accepts. That is a gap in the reader's answer, not a fault in the
  key. No item fault was found. "Arizona" and the answer that puts the nation only in the past earn no credit. Naming
  the nation is the evidence for both scoring steps, so they should be judged together, not as two separate scores.
- **As a set:** the items ask about different maps and different things. Neither scores the other's answer. Together
  they fit the day 3 goal and the MA.4.T1.1 parts named in the data (locate and map-parts). The directions collect
  the map, the inset and the half slip. No pages were held back by the tool.

## Open point

- Whether to keep the Hualapai lands inset without asking the Tribe waits for the owner's decision. It was not used
  to mark either item bad. This read is not a review or approval of the inset by anyone.

## Own errors, unsolved items and what was not checked

- Own errors: the late exposure note and the missing Hwal'bay answer, both described above. To get picture names, the
  reader also listed the run's own pictures folder before reveal. It held only those two pictures and their HTML files
  (not opened). The brief does not clearly allow listing it, so this may break its rule. No answer was seen there.
- Unsolved: none. Nothing was edited outside this report and the run and helper files. No git, gate or other agent
  was used.
- Not checked: any source page or fact behind either map, including the extra history and pronunciation notes in
  key-03.md (some of those lines were cut short on screen); whether cases are reused (step 6 is for full reads); the
  standard's own text; the printed paper size; how the built pages print; other items.

## Lead check (November 30, 2026)

The lead agrees. X3 had two printed forms, and "Mark" did not ask for the names its key needs. X3b was exposed because
the lead's own prompt named its answer. That was the lead's mistake, not the reader's. Prompts no longer name answers.

Days 2 and 4 had the same faults, and their Exit box was printed twice. Changes to all three days:
- Each exit map and Exit box is now printed only on the day page's Side 2. Exit-03 keeps the inset and both questions.
  X3's two writing lines are gone, because the child answers on the map.
- P2-E, X3 and P4-E now say "Label". Any understandable spelling or short form counts, and so does a name written beside
  its place with a line to it.
- X2 and X4 now name the map they use, because their slips no longer show it.
- Map numbers that were hard to read were moved. All but number 1 on day 2 also have a white edge. The lead drew both
  changed maps and looked at them.

P2-E, P4-E and P11-E are Exit box items whose "Exit box" words are only in the practice column, so the read tool missed
them. The tool now counts them. None had been marked before, so each needs its first cold read. X11 is on P11-E's page
and also shows as unread.

The course gate had no new failures. A new reader must solve the changed items and these newly counted ones. The unit
also waits for the owner's answer about the lands inset.
