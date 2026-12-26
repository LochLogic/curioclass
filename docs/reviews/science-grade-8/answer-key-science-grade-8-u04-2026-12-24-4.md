# Blind key read: science grade 8, unit 4, items s04-X98, s04-X99 and s04-P2

Run science-grade-8-u04-20261224-1. Three items, all three solved cold. Nothing in the course was edited.

## Exposure

None of the three answers was seen before reveal. The run was started from a job message that asked for the subject line of the newest commit. That line says that P2 and T4 "no longer print how the core was found". It names no answer.

Opened before reveal: the brief key-read.md, the packet with its three pages (d099.md student page, exit-98.md, exit-99.md), answers.csv, the help text of keyread.py, and the list of names in _scratch/keyread/. The directions file was read inside the packet. The files were opened with shell commands and not with the Read tool.

## Result

| Item | Reader's answer beside the key | Verdict |
|---|---|---|
| s04-X98 | The same: 4 centimeters and 4 centimeters; Model B; the planet looks as wide as its distance | good |
| s04-X99 | The same: 5 centimeters and 0.2 centimeters; more mass, less time; numbers of two planets | good |
| s04-P2 | The same answer, but the task prints part of it, and one likely paper gets two scores | **bad** |

## Faults

**1. s04-P2, blocking: part (c) answers its own question.** The stem asks, "Which one was seen, and which one was worked out?" The next sentence is, "Tell how the core was worked out." A student copies the answer from it. This is half of what (c) scores, and error P (the core was photographed) can no longer show honestly. The unit plan does not have this fault: field 5 says "and how". It came in with the section plan (u04-5.md, field 3) and went on to items.csv.
Mend, in items.csv and in u04-5.md: replace "Tell how the core was worked out." with "Tell how people worked that one out."

**2. s04-P2, blocking: two teachers can score a likely paper 1 and 2.** See paper 3 below. The scoring page has no ruling for "The crater was seen. The core, from gravity." It refuses "From gravity" with no word that the core was worked out. One teacher reads the contrast with "seen" as that word, and one does not.
Mend, on scoring-p2.md, row (c), "Earns it", and in the rulings of u04-5.md, add: "The crater was seen. The core, from gravity" earns it too, because it sets the core apart from what was seen.

**3. s04-P2, blocking with fault 2: a right (b) that leaves out the telescopes has no ruling.** "The spacecraft can, because 3 is less than 9" says nothing about the other two. The steps say "only the spacecraft", and the page also says "One right comparison is enough."
Mend, row (b), "Does not", and in u04-5.md, add: "The spacecraft can, because 3 is less than 9," with no word that the telescopes cannot. The stem asks which cannot.

**4. s04-P2, small: "from how the spacecraft moved" has no ruling.** The table prints "a radio that shows its motion", so a careful student may write, "The core was worked out from how the spacecraft's motion changed." It is true, and it names no pull.
Mend, row (c), "Does not", add: "From how the spacecraft moved," with no word on gravity or a pull. The comment for (c) already asks the right question.

**5. s04-X98, small.** A student could defend Model A as the honest scale. The key handles it: Eli needs a poster that shows the width, and Model A draws the planet 0.001 centimeters wide. No change.

## Four made-up papers for P2

Sample for checking keys only. No student wrote them. Scored with the steps and rulings as written.

| Paper | (a) | (b) and (c) | Score |
|---|---|---|---|
| 1. "Yes. 6,000 and 6,100 are inside 5,600 to 6,400. Only the spacecraft: 9 is more than 3 and less than 120 and 600. The crater was seen. The core was worked out from how hard the body pulls the spacecraft." | 1 | 1 | 2 |
| 2. "Yes, both fit in 5,600 to 6,400. Only the spacecraft, 3 is less than 9. The crater was seen. The core was worked out from the radio." | 1 | 0: no pull and no gravity | 1 |
| 3, odd. "Not exactly, they are 100 apart, but both are between 5,600 and 6,400. The spacecraft can, because 3 is less than 9. The crater was seen. The core, from gravity." | 1 | 0 or 1: two gaps in the rulings (faults 2 and 3) | **1 or 2** |
| 4, odd. "No. 6,000 is not 6,100, and the ground gives a range. The telescopes cannot, 9 is less than 120. The camera saw the crater. The core was worked out from how the spacecraft moved." | 0 | 0, but see fault 4 | 0 |

## My own errors, unsolved items and what I did not check

No errors and no unsolved items. This is a read of three items, so the checks for a full read (step 6 of the brief) were not run here.
