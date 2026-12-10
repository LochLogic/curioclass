STATUS: FAIL
Line: unit health-grades-3-to-5 20

I read “Signs and helpers” in full with its generated facts, the grade 5 frame and scope, both day rows, the progression handoffs and the health planning requirements. The two-day sequence fits, and the year-end check excludes the optional content. I found five FIRM faults. Four were fixed in the unit plan. The generated plan still tells a teacher that unit 20 owns and assesses two indicators that the frame assigns elsewhere.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s20.md:12 (generated field 2, lines 17 and 18) | FIRM | Indicator ownership | Both generated entries say the indicator is owned and assessed in this unit. Frame row 20 lists no owned indicator. The day 85 note explicitly calls both codes practice. | Open for the lead. Generate “practiced here, owned in unit 12” for S4.5.4 and “practiced here, owned in unit 3” for S3.5.1. |
| s20.md:85 and 87 | FIRM | Leave-out choice | Both notices sent home gave the parent the decision at home at every age. The first-page note gave students 18 or older their own choice. | Fixed the first-page directions and both notices to identify who receives the note and who chooses at school or at home. |
| s20.md:34 | FIRM | Retrieval | Only a class that missed unit 13 was given the full bridge. The response could earn credit for reassurance alone, without retrieving how to keep telling. The scope requires both ideas for every class. | Fixed the five-minute opener. Every class hears the no-blame and keep-telling bridge, then writes Lee's line after the first adult walks away. |
| s20.md:45 and 51 | FIRM | Item coding | Item 1's code cell omitted S3.5.1 even though its first look-for is choosing a suitable helper and its scoring note identifies both practiced codes. | Fixed item 1's code cell to list S3.5.1 and S4.5.4. Both give practice feedback only. |
| s20.md:16 and 93 | FIRM | Source attribution | The source note credited g5-v-body-safety with the picture-request example. That row names touch, secrets, helpers and blame. The unit 20 scope supplies the picture example. | Fixed the fact and source note to distinguish the HECAT teaching about unwanted touch, the progression's helpers and the scope's picture example. |
| s20.md:18 and 45 | SOFT | Performance cue | The suggested day 85 question named a second person, and item 1 told the student to write to the next person. Both cued the decision the teacher wanted to observe. | Fixed while correcting item 1. Ask “What would Ari write now?” and use the valuing question after the performance. |
| s20.md:41 and 46 | SOFT | Facts-in-use prompt | The harmless surprise-card message makes it easy to pick the other message by elimination. | Give Dani just the picture message and ask which detail would lead Dani to seek help. Credit identifying the picture request or the request for secrecy. |
| s20.md:49 | SOFT | Sample answer | The scene takes place on Saturday. “Asking the counselor tomorrow” assumes the counselor is available on Sunday. | In the example, use “Asking the counselor when school reopens” or name a helper available that day. |

Counts: 5 FIRM, 3 SOFT.

For the layer above: The frame, scope, progression and day rows agree. In the shared plan generator, derive the ownership note from the frame's owned standards. A bare code in a practice-only day row is insufficient evidence of ownership. The wording originates at scripts/unit_skeleton.py:1713. Regenerate field 2 and verify the two unit numbers before rereading.

For the layers below: none.

Checked:

- Compared the six printed cells in each day row with days.csv word for word. Both rows match. Section 20.1 spans days 84 and 85, school days 418 and 423. Only day 85 has the end-check flag. Day 84 retrieves g4-v-body-safety. The optional grade 6 handoff is g6-v-unwanted-touch-and-help.
- Verified both NHES actions and HECAT.V.HBO8 and HBO9, the one main skill, model, paired telling practice, independent retry, step-card withdrawal, three objectives, five fictional cases, self-checks and the teacher's private response record.
- Reviewed the day 84 exit and all five day 85 items for their asks, case, look-fors and two samples. Day 85 includes one performance, one item per decision fact and one valuing item. Section 20.1 owns all five items. The marked retry uses the next lesson's exit time once.
- For 30 children, day 84 uses 5 + 7 + 8 + 4 + 4 + 2 = 30 minutes with 15 pairs working together. Day 85 uses 5 + 2 + 7 + 9 + 4 + 3 = 30 minutes with simultaneous individual responses. Private marking takes 30 × 2 = 60 minutes after class.
- Checked day 82 notice, bilingual home task, unit 18 alternate practice, day 88 exclusion, written fictional rehearsal, accessible responses, voluntary participation and the four disclosure steps. The plan distinguishes school reporting from hotline guidance. It includes no food or weight judgment, scare tactic or request for personal information.
- Verified the cited grade 3 to 5 HECAT expectations on pages V-4 and V-5, the CDC source date and the hotline's guidance role. The 2009 family-guide PDF was inaccessible in this read. The frame's federal prevention page remains marked for a browser check. [HECAT Violence Prevention](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_v.pdf), [CDC background](https://www.cdc.gov/child-abuse-neglect/about/about-child-sexual-abuse.html), [hotline service description](https://childhelphotline.org/how-it-works/).
- The course checker printed `PASS docs/courses/health-grades-3-to-5/s20.md` and no unit 20 section-file diagnostics. Regenerating the facts after the edits reproduced the ownership fault.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. First-page and bilingual leave-out directions agree on the decision-maker (lines 7, 85 and 87).
2. All classes receive the full bridge and practice telling another trusted adult (line 34).
3. The performance row identifies both practiced indicators (line 45).
4. The fact and source note give the correct origin for the picture example (lines 16 and 93).

unitplan.py check: 0 failures on s20.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:health-grades-3-to-5:20": {"docs/courses/health-grades-3-to-5/s20.md": "34b5d65c72e30b51"}} -->
