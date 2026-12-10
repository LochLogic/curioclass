STATUS: FAIL
Line: unit social-and-emotional-learning-grades-k-to-2 1

I read s01.md (Hello, our class, days 1 to 8) in full, with plan_facts.py's data. I judged it against the frame's unit 1 row, Seams, Models carried, Course-level checks, Cross-subject and safety lines, the scope's layout and unit 1 section, days.csv days 1 to 22, the five kindergarten progression rows, APPROACH, the lens, STANDARD sections 3, 5 and 7, UNIT-PLAN fields and health APPROACH's disclosure steps. As found, the plan agreed with the layers above on days, sections, kinds, codes, the start-of-year check, the assessed days, the day 21 sample, the carry-out cue, the family activity and the leave-out bridges. It had two hard faults. First, watched item 1 had a partner play Ren, but the scope's rule is "Watched rehearsals and Check days keep the teacher voicing the part." Second, the 988 crisis link in the disclosure steps had a foreign tracking tag attached (`tel:988?oai_link_source=...`), which is a malformed dial link in the safety route. Verdict as found: FAIL. Both faults are fixed, so it now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:54 | FIRM | safety control vs scope | Item 1 (a watched rehearsal on days 6 and 7) has "The partner acts as Ren and then the roles reverse". The scope says watched rehearsals and Check days keep the teacher voicing the part. | Replaced with "The teacher voices Ren with a calm, scripted reply, and the partners take turns asking." |
| s01.md:112 | FIRM | disclosure route, link | The 988 link is `tel:988?oai_link_source=model_response_hotline`. That is another product's tracking tag in a crisis dial link. | Changed it to `tel:988`. |
| s01.md:54 | SOFT | item design | Item 2 (SO2) is answered aloud in a shared closing circle. Later children hear the earlier answers, and day 7 has no make-up for it. | Score SO2 from item 7 only, or have each pair whisper the answer to the teacher. |
| s01.md:63 | SOFT | item design | Item 4's key (the office checks the class lists) depends on the office's job. The teaching names the helpers only by picture. | On day 1, name one job for each helper picture (teacher, office, nurse). |
| s01.md:63 | SOFT | item design | Item 5: Ari's photo on a cubby in the key picture lets a child match the photo instead of recognizing the group. "Ari draws on the way to school" reads oddly. | Drop the photo, so the cubby row and the class greeting are the clue. |
| s01.md:18-19 | SOFT | evidence wording | The code table lists "Day 3 watched turn" and "Day 3 helper request" as evidence. Day 3 has no `assess`. | Call them practice evidence, not end-of-unit evidence. |
| s01.md:98 | SOFT | time | Day 8 spends six of its minutes marking the sheet while pairs rehearse alone. | Mark the sheet after class on day 7. |
| s01.md:102 | SOFT | time | Short-path session 4 gives 8 minutes to the page, feedback and revisions. Day 7 needed 9 minutes for the page alone. | Drop "revisions" from session 4. |
| s01.md:112,116-122 | SOFT | sources | 988 is not in the sources table. Health's "do not promise to keep it secret" is only implied. | Add a 988 row, and add "do not promise to keep it secret". |

Counts: 2 FIRM, 7 SOFT.

For the layer above: none
For the layers below: none (no unitplan.py lines name unit 1 section files).

Checked:
- Header, sections and their days, and kinds against days.csv. The day list matches word for word (the script passes).
- Codes and progression rows: the leads-to and handoff days (39, 40, 65, 68, 83, 105, 108) were checked in days.csv.
- Start-of-year check: last ten minutes of day 1, timing 4 + 6 + 8 + 2 = 20, and the gap reteach.
- End-of-unit items 1 to 7: one ask each, new cases, error letters, look-fors with two samples, one prompt per sub-skill as in days.csv.
- Timing: day 3 (4 + 6 + 7 + 3), day 6 (4 + 3 + 6 + 4 + 3, ten pairs at 36 s), day 7 (4 + 4 + 9 + 3), day 8, and the short path.
- Skill arc: model, carry and withdrawal days. Self-check once a unit.
- APPROACH fields: carry-out cue, family note in English and Spanish with leave-out ids, fidelity checklist, before-you-teach note, disclosure, sources and the logic model line.
- Safety (circle, walking feet) and sensitivity (no friend naming, families of every kind, invented pages).
- unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s01.md:54: item 1's partner role-play replaced by the teacher voicing Ren.
2. s01.md:112: 988 link cleaned to `tel:988`.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:1": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s01.md": "12e8dfc8ef0d085c"}} -->
