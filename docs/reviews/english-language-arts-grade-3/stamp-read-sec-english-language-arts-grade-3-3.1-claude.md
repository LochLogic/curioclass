STATUS: PASS
Line: section english-language-arts-grade-3 3.1

Re-check after the data pass (2026-12-20): The data-fix pass (datafix-log 2026-12-19/20) made no change to this section's days (81 to 86), items, wrongs, materials, texts (g3-u3-01, -04, -p85) or pieces; none of its 25 entries names s03-K81 to s03-X86, the P85 sheet or u03-1. I re-read the items printed on days 81 to 86 against the texts and the plan's quotations and exit lines, and they agree; both FIRM faults of the first read stay resolved, and the plan still holds the corrected chapter word counts and the RL.3.1 error letter. The three layer-above notes are unchanged and still open as SOFT notes for the lead (s03.md line 369 exit table, line 54 retrieval, days.csv 82 and 84 exit kind). The Day 84 hand-off SOFT is still open.

Read: the section plan u03-1.md in full and all nine pieces (cards-exits-81-86, chapter-map-frame, family, hook-drawings-day-81, item-sheets-day-85, one-note-card, opener, record, view-table), against s03.md, the days.csv rows 81 to 86, the items, wrongs, handbacks, materials and errors rows, and the texts g3-u3-01 (chapters 1 to 6), g3-u3-04 and g3-u3-p85. I checked the PR #1779 diff: its only row in this section is s03-K82-2, and it now matches article paragraph 1 and the "I think this is the best choice" line in paragraph 3. Item stems, keys, exits and the P85 sheet agree with the texts as written. Day files were not read. Verdict: two FIRM faults found and fixed in the plan, plus three small SOFT fixes. The section now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-3/u03-1.md:21 and :161 | FIRM | content | The plan says chapters run 790 to 930 words and chapter 5 about 840. The text has 801 to 956 words for chapters 1 to 6 (chapter 5 is 868, chapter 6 is 956). | Now reads "800 to 960 words fills 7 to 8 minutes of read-aloud" and "about 870 words". |
| u03-1.md field 3, day 85 RL.3.1 | FIRM | key | The plan labels "a question the text cannot answer" as error O, which is "unrelated to the discussion". wrongs.csv and s03.md use A. | Removed the (O). The line reads "a question the text cannot answer, or She hates Ben (A)". |
| u03-1.md Day 86 block | SOFT | handoff | Hand-backs in omitted E85, which day 86 hands back. | Now "the packet from day 85, E84 and E85". |
| u03-1.md field 4 | SOFT | other | Error L is used on day 86 but was missing from the section's letters. | Added an L line (recopying as revision, repair with the one-note card, 5 minutes). |
| u03-1.md Day 84 hand-off | SOFT | handoff | The Skills hand-off sends the day 84 missed part to the day 87 group. Day 86 has a Skills group. handbacks.csv only says "next teaching group". | Not changed; the lane may decide. |

Counts: 2 FIRM (both fixed), 3 SOFT (2 fixed, 1 left). Days not read.
Items whose printed task or key changed: none
Data fixes for the lead: none required.
For the layer above:
- s03.md line 369 (day 86 exit table) describes an exit on five word classes with revision for two readers. items.csv s03-X86 and the plan use the brown-cat pronoun card. The data are the working version, so the unit plan row should be updated to match s03-X86.
- s03.md line 54 (day 81 retrieval) asks to "recount chapter 1's beginning" after the hook, before chapter 1 is read. The plan retrieves grade 2 story structure on The Lion and the Mouse, which works. SOFT.
- days.csv 82 and 84 exit kind "recognize" (s03.md lines 218 and 220) against exit items that are written or copied. SOFT.
For the layers below: none (days not read).
Checked / not checked:
- Checked: plan against s03 and data (codes, exits E81 to E86, A1 to A5, error letters, hand-backs, materials); part minutes of all six plan blocks (30+60 each, day 85 items 8+8+6+2+6=30); quotes and paragraph numbers against the texts; P85 sheet against the text and items; family note; no keys on any child page.
- Not checked: day files, art, a blind solve of keys.
The read found 2 FIRM.
Fixed and re-checked: (1) chapter word counts and the chapter 5 figure, in u03-1.md, still right. (2) the error letter on the RL.3.1 wrong, in u03-1.md, still right. No new fix after the data pass.
Checks after fixes: clean (daycheck 0 FAIL; unitplan check 39 PASS, 0 FAIL, 2026-12-20, after the data pass)

<!-- read-hashes {"section:english-language-arts-grade-3:3.1": {"courses/english-language-arts-grade-3/u03-1/cards-exits-81-86.md": "d75056a15b84fffc", "courses/english-language-arts-grade-3/u03-1/chapter-map-frame.md": "bd1ef809799be686", "courses/english-language-arts-grade-3/u03-1/family.md": "7a144742f161d018", "courses/english-language-arts-grade-3/u03-1/hook-drawings-day-81.md": "094814ae4204ff0b", "courses/english-language-arts-grade-3/u03-1/item-sheets-day-85.md": "35de8709c4d3dff7", "courses/english-language-arts-grade-3/u03-1/one-note-card.md": "5d1930244ece72af", "courses/english-language-arts-grade-3/u03-1/opener.md": "1640eb8d33e1760d", "courses/english-language-arts-grade-3/u03-1/record.md": "298114117fe81f34", "courses/english-language-arts-grade-3/u03-1/view-table.md": "fdd8bfb139761f1d", "docs/courses/english-language-arts-grade-3/u03-1.md": "356741d19f5fb8b2"}} -->
