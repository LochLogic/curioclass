STATUS: FAIL  
Line: section health-grades-k-to-2 11.1

I read the complete section plan, all ten non-day pieces, the unit plan, the relevant course rules and ledger rows, and both lessons. The stories, family representation, private response options and assessment sequence support the intended learning. Three hard faults remain in the feedback and repair arrangements. The section also needs reconciliation with two requirements in the layers above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u11-1.md:72,81,86,93 | FIRM | handoff | The teacher keeps E53 until after the day 54 assessment. `s11-X53a` and `s11-E1` assess the same skill and the same part of `~NHES.S4.2.5`. Children are assessed again before receiving their earlier feedback, contrary to lessons.txt rule 11. The delayed route postpones feedback even further. | Return E53 privately in a named classroom routine between days 53 and 54, after securing outstanding E53 responses. Allow children to inspect their own feedback and put the slips away. Keep all assessment pictures hidden. Retain the six-minute book-night repair after the assessment. Update the corresponding materials and handback rows. |
| u11-1.md:26,37–43,86,91 | FIRM | handoff | Neither repair for item 2 addresses its actual reasoning requirement. A child can welcome both guests on item 1 but deny the aunt's family membership on item 2. Repeating a greeting does not address that misconception. An unrelated reason on item 2 is coded C, but the C repair addresses a possible feeling about a puzzle turn. | Within the existing two-minute model, explain that Grandma belongs because she is Jo's family and looks after Jo. Assign children missing item 2 a paired turn explaining why Grandma belongs, followed by feedback and a retry. Apply this to both A and C responses on item 2, including the later small-group route. |
| u11-1.md:14,91–93 | FIRM | handoff | The section ends its response arrangements before day 55. `scope-and-sequence.md:27` requires other not-yet-seen steps to return in the year's next course-level Respond groups. There is no day 56 route for unit 11, even for children still needing help after the private follow-up. | Carry unresolved steps on the record to day 56. Arrange a fresh ordinary welcome scene within an existing parallel group and specify how a child needing another group receives the additional practice. Preserve day 55's assessment and the existing time allocations for units 8 to 10. Reconcile the receiving row with the lead. |
| u11-1.md:61,65 | SOFT | engine | The preparation alternative allows children to point to the large shared card, but Together requires every child to indicate a step on a raised individual card. The shared display alone makes a simultaneous scan unreliable. | Require a copied or supplied individual three-picture strip for the scan. Offer an individually observable gaze or pointing response when holding a card is impractical. |
| record.md:1–8,14–24 | SOFT | other | The individual record correctly separates the exit steps and combines item 4. Its header leaves the generated class record at the default 28 rows and the two E53 responses in one generated column. The class has 30 children. | Add `rows: 30` and `exitlooks: 53` to the record header. Explain that the two generated item 4 cells hold supporting observations for one judgment. |
| u11-1.md:64,97–98 | SOFT | lost | Unit field U7 asks children to propose wording for an all-family sign. The section substitutes identifying words on Eli's completed sign. Children generate invitations elsewhere, but this particular whole-family composition opportunity is weakened. | After reading Eli's sign, invite a different oral greeting that would welcome all three families. Keep the library, unfinished sign and uncertainty about adults reserved for E53. Add the practice prompt to the item ledger. |

Counts: 3 FIRM, 3 SOFT

Data fixes for the lead:

- `materials.csv:274`, Library half slip, replace the note with “library.md. Collect E53 folded. Return privately between days 53 and 54 after securing all E53 answers. Put away before the assessment.”
- `handbacks.csv:243–244`, retain the shared six-minute allocation. Replace the instructions to withhold and distribute E53 during the model with the private between-days return above. Continue withholding assessment feedback until all assessment answers are secure.
- `errors.csv:115,117`, extend `if_many` for A and C to include explaining Grandma's family or caregiving role when item 2 was missed.
- `handbacks.csv:247`, retain the A route and add a parallel `54,55,s11-E2,Warm-up,,C` row with the same outside-instruction return and the item 2 reasoning repair.
- Add a `54,56` handback for unresolved `s11-E1 s11-E2 s11-E3 s11-E4a s11-E4b` in `Groups`, with no additional charged minutes when sharing an existing parallel round. Name the selected round and the alternative for overlapping needs.
- `items.csv`, add `s11-P53-14`, practice, day 53, unit 11.1, `~NHES.S4.2.5`, part a, spoken, teacher judged. Suggested stem “What else could Eli say to welcome all three families?” Accept an invitation open to all three groups. Add the corresponding wrong example in `wrongs.csv`.
- `sources.csv:124`, source 11F, change the date to 2026 for the currently linked edition and cite PDF pages 1 and 4 for the caregiver examples. Page 11 discusses housing and education.

For the layer above:

- **Day 53 timing.** `s11.md:102` allocates 5 + 8 + 7 + 3 + 5 + 2 = 30 minutes. `days.csv:54` instead specifies Teach 5 and Together 2. The section's full schedule is 5 + 5 + 2 + 8 + 5 + 5 = 30, including collection in the exit. Keeping the unit's separate two-minute collection alongside that schedule would require 32 minutes. Reconcile U6 with the current engine and ledger by specifying the six section parts, including collection inside the last five minutes. The original unit allocation cannot remain an additional constraint.
- **Day 56 response.** `days.csv:57` names only units 8 and 9 and the year-end check, while `scope-and-sequence.md:27` requires remaining missed steps from the year's units. Extend the day 56 note to include unresolved unit 11 work in a shared group. Unit 10 already demonstrates this approach in `u10-1.md:89`.
- **Unit classification.** Remove “(sensitive)” from `scope-and-sequence.md:45`. Lines 59 and 127, `frame.md:85,253` and the day rows consistently identify unit 11 as ordinary.
- **Item 1 wording.** `s11.md:40` uses “Which greeting fits this family?” while `items.csv:509`, the section and concert sheet use “Which greeting fits here?” Reconcile the unit field with the current item wording. Both versions ask for the same decision.

For the layers below:

- Day 53 and day 54 implement the late E53 return.
- Day 54 repeats the incomplete item 2 repair and omits the unresolved-step handoff to day 56.
- The face-card reuse instructions and the home route for a blank item 3 need clarification.

Checked / not checked:

- Read `lessons.txt` first, the required engine and lesson rules, `DEFAULTS.md`, unit 11, section 11.1, all ten pieces, both days and the relevant CSV records.
- Both `dayshape.py` reports returned zero deviations. The filtered `lesson.py check` reported zero failures for all twelve files. The repository-wide command exited 1 outside the filtered results. The targeted course check and `frame.py check` passed. Browser printing was disabled to preserve read-only operation.
- Checked the SVG content against the scenes and questions. No factual picture contradiction found. Rendered appearance and printed fit were not assessed.
- Verified family variety, peer relationships and caring communication against [CDC HECAT 2021, Module SH](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_sh.pdf), pages SH-1, SH-3 and SH-32. Verified the practice indicators against [National Health Education Standards, 2024](https://shapeamerica.org/standards/health/new-he-standards/).
- Verified calm private listening, avoiding pressure and explaining next steps against [Oregon disclosure guidance, PDF page 18](https://www.oregon.gov/oya/ResourcesProviders/What%20You%20Can%20Do%20About%20Child%20Abuse.pdf#page=18). Local reporting requirements remain a school-specific check.
- Checked representation and privacy against [Family Equality](https://familyequality.org/resource/advocating-for-your-family-in-the-classroom-starting-the-conversation/), [Pact](https://pactadopt.org/resources-for-teachers-creating-an-adoption-inclusive-learning-environment/) and [Kinship/Grandfamilies: Strengths and Challenges](https://www.gksnetwork.org/wp-content/uploads/2022/07/General-Grandfamilies-Fact-Sheet-2022-FINAL-UPDATE.pdf). The separate [2024 Grandfamilies Report](https://www.gu.org/app/uploads/2024/09/2024GrandfamiliesReport-FullReport-Final.pdf#page=40) could not be opened. The kinship source independently supports the relevant family examples.
- Anticipated errors are explicitly from memory. Classroom timing remains an untested estimate. No outside factual conclusion in this report rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:health-grades-k-to-2:11.1": {"courses/health-grades-k-to-2/u11-1/concert.md": "4b6a7a1c7ec4e999", "courses/health-grades-k-to-2/u11-1/drawing.md": "aa0a3c279fda4e9f", "courses/health-grades-k-to-2/u11-1/faces.md": "b87626bb793c4baa", "courses/health-grades-k-to-2/u11-1/family.md": "b78943bb8ec8fe83", "courses/health-grades-k-to-2/u11-1/library.md": "8e031cc38120c355", "courses/health-grades-k-to-2/u11-1/opener.md": "86f51ff89981dd7b", "courses/health-grades-k-to-2/u11-1/record.md": "142b2f78a5c2494d", "courses/health-grades-k-to-2/u11-1/retry.md": "bb0cfb436aa38a3f", "courses/health-grades-k-to-2/u11-1/steps.md": "8d930dd0502d32af", "courses/health-grades-k-to-2/u11-1/story.md": "1f5d889dc22c79d8", "docs/courses/health-grades-k-to-2/u11-1.md": "9b07e9a9a4c1541a"}} -->
