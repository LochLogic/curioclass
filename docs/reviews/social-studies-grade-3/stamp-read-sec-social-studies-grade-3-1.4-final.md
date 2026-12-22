STATUS: PASS
Line: section social-studies-grade-3 1.4

Read in full: the section plan, all pieces and days 11 to 15. Read in the parts that touch this section: the unit plan and the course's data rows (days, items, handbacks, materials, parts, errors, wrongs, sources). Checked: standards and their limits, order of days, exits against goals, error repairs and where they land, agreement of plan, days, pieces and data.

## Verdict

Six FIRM rows, all fixed. The plan covers its three standards, repairs land where handbacks.csv says, and Q4 to Q6 material stays out of teaching.

**Day 12, minutes.** 5, 4, 6, 14, 4 and 7 make 40. The longest lists have 12 names; seven minutes to write them is workable by estimate, not by trial, on an outline with room to write. Partners is the tightest part, but it asks for one position or gap only. The exit has no bank, while Q5 on day 23 has one; the unit plan sets that on purpose.

**Day 13, map in view.** It does not give the answer away. The map shows where each named state is, not which states are the Southwest. The child gets that from the key and must leave out two outside states, a region name and a mountain name. The goal says "use the key on another region", so the key and map are the tools being tested. It is not evidence of recall; day 12 and Q5 cover placing our region.

**Day 14, two spoken questions.** One teacher can run it. C and D are asked once each to the whole class, every child writes one or two words in a printed box with the panel in hand, and pages are collected. No child is heard one by one. The box prints only "Place C" and "Place D", and the handback rows return those answers on day 15.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| u01-4.md, day 11 | FIRM | Grid sheet with no source; group task with undescribed towns | Same text as d011.md |
| u01-4.md, day 12 Partners | FIRM | Wall map not named among what is hidden before E12 | Wall map named |
| u01-4.md, days 13 and 14 On your own | FIRM | Tasks too long for children pulled to the small group | Order of work set; what may be left or pointed to is stated |
| u01-4.md, section 7 | FIRM | Day 12 question assumed every state touching ours is in our region | "how do you know which are in our region?" |
| opener.md:26 | FIRM | Called a river or bay a landform | "land or water feature" |
| cards-exits-11-15.md:10, cards-state-cards.md:10 | FIRM | Real maps and states labeled invented | Corrected |
| u01-4.md, section 7 and Evidence | SOFT | Puts the day 15 sentence on the Our Town Card; the day prints it on the student page | none |
| opener.md, errors list | SOFT | Leaves out errors L and B, which the days repair | none |

RIPPLE: days 11 to 14 were changed with the plan (see the days report). Sections 1.3, 1.5 and 1.6 not touched.

## For the lower layers

Day files already match the changed plan lines.

## Fixed and re-checked

All changed lines were re-read in the diff. chk.py on u01-4: 0 failures in every file.

## For the lead

All SOFT; nothing here holds a pass. Exact text for data and the unit plan:

- `data/plans/social-studies-grade-3/wrongs.csv` line 42, s01-E12: old shown `One touching state and stops.`, note `one state named when more touch`. New shown `Names the states touching ours and stops.`, note `some states named, short of the key's count`. (Left over from an older question.) Rebuild the key page after.
- `data/plans/social-studies-grade-3/items.csv` s01-E11b: answer `(MO in the Midwest list)` to `(Missouri in the Midwest list)`; first sample `MO is circled` to `Missouri is circled`. The child's key prints full names.
- `docs/courses/social-studies-grade-3/s01.md` line 123, E11 row: old `On a US map, find our state and name its region. Key: the right state and region.` New `On a new US map, find Missouri (Tennessee for a Midwest class) and write its region from the key. Key: the state marked; Midwest (Southeast for Tennessee).`
- `data/plans/social-studies-grade-3/materials.csv`: day 11 gives each child a US political map, but the row says `per=class`. Add a per-student row, days 11 12 13, kept in folder.
- West classes only: day 11 models Michigan (Midwest) and the exit state Missouri is also Midwest, so a child could echo the word. E11b still makes the child find Missouri in the list. Cleaner: swap Michigan for Florida as the West model in d011.md lines 18 and 28, cards-state-cards.md line 10, u01-4.md day 11 Teach, and ledger.csv line 988 (`Washington or Michigan as the model state`).
- Browser check (automated fetch refused, not worked around): the Britannica pages for sources 12A, 14A and 14C. 12B and 14E are on the same site and were not tried; 14B was not reopened. The NOAA page (14D) was opened; it supports Maryland and Virginia waters.

<!-- read-hashes {"section:social-studies-grade-3:1.4": {"courses/social-studies-grade-3/u01-4/blank-feature-card.md": "2b8bef4cd6a5082d", "courses/social-studies-grade-3/u01-4/blank-our-town-card.md": "2f705fd5725c77c6", "courses/social-studies-grade-3/u01-4/blank-region-card.md": "16a862534130719d", "courses/social-studies-grade-3/u01-4/cards-exits-11-15.md": "76ac08329886b1a7", "courses/social-studies-grade-3/u01-4/cards-five-regions.md": "1146761898e86642", "courses/social-studies-grade-3/u01-4/cards-gull-cove.md": "5fb626892640baac", "courses/social-studies-grade-3/u01-4/cards-land-water-pictures.md": "a41caca4b7be286d", "courses/social-studies-grade-3/u01-4/cards-outlines-and-banks.md": "504f38162b745d88", "courses/social-studies-grade-3/u01-4/cards-saddle-notch.md": "0ca0f08328b78f92", "courses/social-studies-grade-3/u01-4/cards-state-cards.md": "f9f6a39479508fa7", "courses/social-studies-grade-3/u01-4/key-exits-11-15.md": "a48f8d42ba44414f", "courses/social-studies-grade-3/u01-4/opener.md": "6fe2ea8157b59afc", "courses/social-studies-grade-3/u01-4/overlay-answer-sample.md": "65ec9bd7b32b8f92", "docs/courses/social-studies-grade-3/u01-4.md": "4915735cfb7e13b6"}} -->
