STATUS: FAIL
Line: unit social-and-emotional-learning-grades-k-to-2 2

I read s02.md (Naming my feelings, days 9 to 20) in full, with plan_facts.py's data. I judged it against the frame's unit 2 row, Inside the 20 minutes, Evidence, Leave-out, Models carried, the mid-year check and the health seam, the scope's unit 2 section and Shorter path, days.csv days 9 to 22, the eight kindergarten progression rows, APPROACH, the lens, STANDARD sections 3, 5 and 7 and UNIT-PLAN fields. As found, the plan agreed on days, sections, kinds, codes, assessed days 18 and 19, keeping the calm-down record for day 21, the carry-out cue, the family activity and the leave-out bridges. I checked the balloon-breath source on its page: it supports the cue. It had three hard faults:
- Item 4's key was contestable. It marked wrong a child who reaches to right a tipping cup, in a case with no feeling in it.
- The short path in field 7 modeled all four group 3 sub-skills in one session. That breaks the frame's three-a-session cap and the scope's short-path layout (SM3 and SM7 are modeled in session 4).
- The 988 crisis link carried a foreign tracking tag.

Verdict as found: FAIL. All three are fixed, so it now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:62 | FIRM | wrong key | Item 4: "Mika's cup tips". The case has no feeling, and the wrong choice (righting the tipping cup) is a sensible act. | Now reads "Mika's paper chain rips, and Mika feels mad." The key is hands resting still. The distractor is "Mika reaches at once to crumple the chain" (F). |
| s02.md:112 | FIRM | contradicts frame and scope | The short path's "one per section" put SM6, SM5, SM3 and SM7 all in session 3. The frame caps an Understanding session at three, and the scope puts SM3 and SM7 in session 4's first minutes. | Now "with only SM6 and SM5 in session 3", with SM3 and SM7 modeled first in session 4 and the watched calm-down steps in session 5. Line 71 now watches item 1 in session 5: six groups of five, about a minute each, matching the scope. |
| s02.md:122 | FIRM | disclosure route, link | The 988 link is `tel:988?oai_link_source=model_response_hotline`. | Changed it to `tel:988`. |
| s02.md:56 | SOFT | time | Day 19 gives the page 10 minutes for eight read-aloud items, about one minute an item for kindergarten. That is tight. | Move item 5's table turns into the 3-minute item 1 slot, or allow 11 minutes. |
| s02.md:64,66 | SOFT | item design | Items 4, 6 and 8 have only two choices, so a guess has a 50% chance. Item 8's stem ("and finishing") points to the key. | Add a third strip to each. Drop "and finishing" from item 8. |
| s02.md:61 | SOFT | item design | Item 3's only distractor is a planted blue towel, so the item can be passed by elimination. | Add a second event in the picture that could plausibly cause a feeling. |
| s02.md:122 | SOFT | sources | 988 is not in the sources table. Health's "do not promise to keep it secret" is only implied. | Add both. |
| s02.md:50 | SOFT | feasibility | On day 18 the teacher watches calm-down groups while the center routines run unwatched. Any center feedback on day 18 is thin. | Give center feedback on day 17 only. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (no unitplan.py lines name unit 2 section files).

Checked:
- Header and kinds (4, 3, 3, 1, 1), sections and their days. The day list matches days.csv (the script passes).
- Codes, progression rows and later days named (23, 26, 31, 73, 76, 83, 94).
- Retrieval field: none due, as the scope says. The calm-down opening runs from day 12.
- Items 1 to 9: one prompt per sub-skill, as in days.csv. Teacher voices every upset line. Feelings are always a character's.
- Look-fors and samples. Error letters.
- Timing: day 18 (4 + 2 + 6 + 5 + 3), day 19 (4 + 3 + 10 + 3), day 20 (4 + 13 + 3, four groups of 3 minutes), the short path, and the 15 minutes of marking.
- Skill arc: models withdrawn on days 11, 14 and 18. Self-check.
- APPROACH fields: carry-out cue, bilingual family note with leave-out ids, fidelity note, before-you-teach note, disclosure, sources and the logic model line.
- Safety: an easy breath, no holding, enclosed timers. No clinical or spiritual framing.
- UNICEF deep-breathing page: it says the tummy blows up "like a balloon", so the source supports the cue.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s02.md:62: item 4's case rewritten with a mad character and an unambiguous key.
2. s02.md:112 and :71: the short path follows the scope (SM6 and SM5 in session 3, SM3 and SM7 in session 4, the watched calm-down steps in session 5).
3. s02.md:122: 988 link cleaned to `tel:988`.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:2": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s02.md": "ca5352b1f1d5bf25"}} -->
