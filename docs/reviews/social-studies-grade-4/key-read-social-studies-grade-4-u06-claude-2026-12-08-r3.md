# Key read: social-studies-grade-4, unit 6, named items (round 3)

Reader: Claude (cloud, blind key reader). Date: 2026-12-08.
Run: social-studies-grade-4-u06-20261208-3
Items: 8 (s06-X109a, s06-M1b, s06-M1f, s06-F1b, s06-F1f, s06-F1g, s06-M2-se, s06-F2-se). Solved cold: 8 of 8.
Directions file: none. Open points given: none.

I did not write, read, review or fix any part of this unit before this run.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal (all through the Read tool or `keyread.py view`):
- the job file and brief (/tmp/ss-sec/g4-key3-u6.md)
- _scratch/keyread/social-studies-grade-4-u06-20261208-3/packet.md and answers.csv
- via `view`: u06-1/exit-109-stimulus.md (picture exit-109.svg), u06-1/d109.md, u06-1/practice-109.md,
  u06-1/atlas-southeast.md (picture reference-southeast-mainland.svg), u06-4/M1-locations.md (pictures M-locator.svg,
  M-ocean.svg), u06-7/F1-locations.md (pictures F-locator.svg, F-ocean.svg), u06-1/island-reference.md,
  u06-4/M2-cards.md (picture M2-line.svg), u06-7/F2-cards.md (picture F2-line.svg)

After reveal: AGENTS.md and courses/social-studies-grade-4/u06-4/d120.md (to check what the teacher reads and uses to mark
M1f).

## Results against the key

All eight answers match their keys.

| Item | My answer | Key | Match |
|---|---|---|---|
| s06-X109a | Delaware, Dover, Southeast (classroom grouping) | same | yes |
| s06-M1b | Virginia, Richmond east-central | same | yes |
| s06-M1f | D.C. between Maryland and Virginia; dot 3 Puerto Rico, dot 5 USVI | D.C. placement; PR and USVI "in Caribbean inset" | yes |
| s06-F1b | Maryland, Annapolis on the bay | same | yes |
| s06-F1f | D.C.; dot 4 Puerto Rico, dot 2 USVI | D.C. placement; PR and USVI "in Caribbean inset" | yes |
| s06-F1g | 1 Midway, 5 Wake, 3 NMI, 6 Guam, 7 American Samoa | same | yes |
| s06-M2-se | Florida at 1845 | Florida 1845, five years after 1840 | yes |
| s06-F2-se | Maryland at 1788 | Maryland 1788, eight years after 1780 | yes |

## Faults

### Blocking

1. **s06-M1f and s06-F1f: the key does not say which Caribbean dot is which.** The child labels two numbered dots,
   but the key only says "Puerto Rico and United States Virgin Islands in Caribbean inset." A child who swaps the two
   labels meets that wording, so the key can mark a wrong answer right. d120 says to mark with the generated item keys,
   so the teacher has nothing on the key that settles the swap (the island coordinates sit in the reference index,
   not in the key). Suggested change (data, items.csv answer and steps): M1f "... Puerto Rico at dot 3 (the western
   dot) and United States Virgin Islands at dot 5 (the eastern dot) in the Caribbean inset"; F1f "... Puerto Rico at
   dot 4 (western) and United States Virgin Islands at dot 2 (eastern)". This matches how F1g's key already names its
   dots. Stage: data.

### Small

2. **s06-X109a: the outline is called numbered but carries no numbers.** exit-109-stimulus.md says "Fresh numbered
   regions outline" and the wrong-answer shape says "fresh numbered outline", but exit-109.svg shows unnumbered shapes.
   A child can still find Delaware by shape, so it does not affect the score. Suggested change: drop "numbered" from
   the stimulus caption and wrongs shape, or add the numbers. Stage: page / data.
3. **s06-X109a: region depends on the classroom grouping.** Delaware is Southeast only in this course's grouping
   (atlas-southeast.md says other atlases differ) and "Delaware in the Northeast" is the listed wrong answer. The
   stimulus says the classroom region key stays available, so this is fair as printed. Logged only as a note for the
   teacher key: consider "Southeast in our classroom key (accept only with the classroom key)". Stage: data. Wording only.
4. **s06-F2-se (and every F2 item): F2-line decade labels run into one another** ("1780179018001810..."), and on
   M2-line the 1890 and 1900 labels touch. Ticks are evenly spaced and the first and last labels can still be read, so
   a child can still place 1788 by counting ticks. Suggested change: label every 20 years on F2-line or use a smaller
   font. Stage: page (picture).
5. **s06-F1f, s06-F1g: F-ocean uses the same dot layout as M-ocean, only renumbered.** The stem says "new numbered
   dots" and the wrongs shape says "unseen ocean-dot arrangement", which is not quite true. Locating by position is
   the skill, so no answer is given away. Suggested change: shift the dot layout slightly or reword the shape line.
   Stage: page / data.
6. **s06-F2-se: no print spot or component note on d131.** d120 prints a "Component records ... Write nothing here"
   block for M2-se; d131 has no matching line for F2-se. The child's F2a work is the evidence, so scoring still rests on
   a printed task. Suggested change: add the same component-record note to d131's student page. Stage: page.

## Own errors, unsolved, unchecked, rules broken

- Own errors: none found.
- Unsolved: none.
- Not checked: step 6 checks (rule 4 reuse in the ledger, source rows, held passages) since this is a named-item read,
  not a full read. Facts I judged without opening a source row: state capitals and coordinates (taken from
  atlas-southeast.md and island-reference.md as printed), admission years on the cards (judged correct from general
  knowledge: Pennsylvania 1787, Florida and Texas 1845, Iowa 1846, Utah 1896, New Jersey 1787, Maryland 1788, Ohio
  1803, Montana 1889, Arizona 1912).
- Rule broken: after reveal I ran one Bash command that was not a keyread.py or ledger.py command (a `python -c` line
  count of d120.md) before reading it with the Read tool. It read nothing beyond the line count and changed nothing.
