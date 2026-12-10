STATUS: FAIL
Line: unit social-and-emotional-learning-grades-6-to-8 4

I read the complete unit 4 plan with its data, the grade 6 frame and scope, the eight progression rows and their handoffs, the named standards and the SEL planning guidance. As found, the day list matched the ledger, but most instructional and assessment fields were placeholders. The full twice-weekly plan now passes its mechanical check. The once-weekly route still requires eight separately prompted written parts on a page capped at six. Locations in the findings table refer to the files as read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:16, scope-and-sequence.md:56 and :188 | FIRM | Short-path assessment | Day 41 has three written prompts. The short path moves all five other assessed codes to that page as one written part each. Three plus five is eight, two over the six-item limit. The watched refusal assesses RS6 again and cannot cover either missing part. | Owner change needed. Keep two written steps in the combined Application and identify the six that move to or remain on the shared Check. Proposed wording below. |
| s04.md:77 and :86 | FIRM | Safe access and disclosure | The day list names the school route, but the teacher has no home route for a disclosure or private alternative to the watched pressure scene. | Give the reporting and counselor steps, a home route and a private two-turn card option. Keep pressure with the teacher or paper. |
| s04.md:11 | FIRM | Teaching sequence | Three sections have calendar slots but no worked scene, skill steps, paired rehearsal sequence or point at which each student acts without the model. | Build the three model, rehearse and apply sequences around the frame's question. Withdraw cards on days 34, 37 and 40. Name handoffs and what returns. |
| s04.md:36 | FIRM | Retrieval | All nine openings name the earlier skill but lack the prompt, expected move and response to a miss. | Supply the earlier-depth scenario for each opening, with a model and retry. Fit any day 32 leave-out bridge inside the same ten minutes. |
| s04.md:53 and :54 | FIRM | Item ownership | Both the channel and perspective items name section 4.3 as owner. The scope assigns RS1 to 4.1 and SO1 to 4.2. | Correct those two owner cells to 4.1 and 4.2. RS6 belongs to 4.3. All are administered on day 41. |
| s04.md:53 and :57 | FIRM | End-of-unit evidence | All three written items are blank. There is no unseen refusal card, individual second-push look-for or key. | Supply three independently answerable cases and folded refusal cards, with a look-for and meeting and missing answers for each. |
| s04.md:59 | FIRM | Daily evidence | The goal map is blank. The teacher cannot elicit the two steps due on day 34, the two due on day 37 or the thanks due on day 40. | Give all nine teaching days an exit and a distinct practice task. Identify exactly which steps to record on the three Application days, with cases and examples. |
| s04.md:65 and :73 | FIRM | Marking and response | A blank error register and response allocation leave no way to turn a missed step into instruction or to observe each of 30 students across the two evidence days. | Key errors to specific repairs. Allow 12 minutes for eight pairs on day 40 and 10½ minutes for seven pairs during writing on day 41. Allocate marking time and a separate day 42 retry. |
| s04.md:81 | FIRM | Family and leave-out instructions | The blank family note omits the required home activity, its Spanish version and the eight skills grade 6 forgoes if the school omits this unit. | Give both versions, the class cue and steps, the invented face-to-face versus message activity, and all eight leave-out IDs. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: In frame.md's Evidence paragraph and scope-and-sequence.md's Shorter path paragraph, add this unit 4 exception for the owner to consider. “Once a week in unit 4, collect RS2 (friendship path and its cost) and RS5 (way forward in a heating chat) in writing during the combined Application while pairs rotate through the watched refusal. The shared Check has six written parts: RS1, SO1, RS6, SO4, SO3 and SO5.” This keeps a distinct prompt for each skill and retains the watched RS6 rehearsal. The regular day rows need no change.

For the layers below: none.

Checked:

- All 11 day-list rows match the source columns word for word. Days 32 to 42, sections 4.1 to 4.3, three Understanding, three Fluency, three Application, one Check and one Respond agree with the frame and scope.
- Matched all eight skill IDs and begun codes to their standards, grade 5 assumptions, grade 7 handoffs and grade 8 ownership. Checked the shared talk, refusal, decision and calm-down wording, the health-first and ELA-later seams, and the two leave-out bridges.
- The scope assigns “RS2 and RS5 day 34; SO4 and SO3 day 37; SO5 day 40; RS1, SO1 and RS6 on the Check.” The day 41 goal calls for “the channel and why; the question before taking a side; the refusal that fits.” The repaired assessment retains each demand. Grade 6's mid-year check precedes the unit. Its year-end check samples refusal on day 63.
- Checked the invented cases, fresh prompts, teacher keys, private response options, family languages, sources table and all SEL unit fields. No course DEFAULTS.md was present.
- For 30 students, the full-path rehearsal uses 15 pairs at 90 seconds each across days 40 and 41. A student observed in the 20-minute writing block retains at least 18½ minutes for three written items. These are planning estimates.
- Initial unitplan.py diagnostics for s04.md reported writer placeholders at expanded lines 11, 36, 37, 38, 39 and 42 (26 more reported in the summary), no Spanish family note at expanded line 137, and a missing goal map. The final run printed PASS for s04.md with no section-plan diagnostics.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Fields 5 and 8 now provide private rehearsal, the disclosure routes and role-play controls.
2. Fields 1 to 3 now name the unit and sections, model eight skills, withdraw each model and place the handoffs. Fields 8 and 10 name the paper materials and original scenes.
3. Field 4 now provides nine retrieval cases with examples and reteaching moves.
4. Field 5 now attributes RS1 to 4.1 and SO1 to 4.2.
5. Field 5 now contains the three written items and the two-turn individual rehearsal with scoring examples.
6. Field 5 now maps days 32 to 40 to distinct exits and practice, including the five Application evidence points.
7. Fields 5 to 7 now specify the timed pair rotation, written marking, error repairs and Respond groups.
8. Field 9 now provides the English and Spanish home activity and leave-out IDs.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL. One FIRM remains for the layer above.
<!-- read-hashes {"unit:social-and-emotional-learning-grades-6-to-8:4": {"docs/courses/social-and-emotional-learning-grades-6-to-8/s04.md": "748ea8f189313b75"}} -->
