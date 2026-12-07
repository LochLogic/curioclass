STATUS: PASS
Line: unit english-language-arts-grade-9 07 (trusted final read)

I read docs/courses/english-language-arts-grade-9/s07.md (Island birds, days 117 to 130) cold and in full. I judged it against the frame's unit 7 row, seams, checks and cross-subject lines; the scope's unit 7 section, word lists, assessment ledger, text record and load ledger; days.csv rows 117 to 130; and the progression rows e9-ri-unfolding-ideas and e9-w-informative, with their grade 8 assumes and grade 10 hands_on. The day span, sections, kinds, assessed days (128 to 130 end), retrieval days (117, 122), discussions (121, 124), research days (122 to 124), due day 128, panels, the cold C130 (357 words, inside 350 to 500), the model (about 1,616 words, inside 1,500 to 1,800) and the human-impact bridge all agree with the layers above. I checked the model's facts against the federal ecology page: sparrow-like ancestors, the second Animals paragraph and the feeding captions, including insects and spiders and nectar. The NPS "chorus ... quieted" sentence is the second sentence of the first body paragraph, under the hero-image caption. As found, the read failed on four FIRMs. (1) The generated Day list dropped SL.9-10.4, 5 and 6 from days 125 to 127, against days.csv. (2) The weekly word lists contradicted the scope, which the frame says sets each list. (3) The plan contradicted itself on when the digital visual is built (126 or 128), and field 8 gave no devices on 128. (4) The typed-publication arithmetic did not fit (below). All four are fixed. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:301-303 | FIRM | data mismatch | The Day list codes for 125, 126 and 127 lack SL.9-10.4; SL.9-10.5; SL.9-10.6, which days.csv has. | Rows rebuilt from days.csv with unit_skeleton.swap_day_list, applied to s07.md only. |
| s07.md:23-29 | FIRM | contradicts scope | Week 24 to 26 word lists (peculiar, genus, endemic, radiation, ...) differ from the scope's weekly lists, which the frame says set each list. | Rows replaced with the scope's week 24, 25 and 26 lists, split Tier 2 before the semicolon; line 23 names them as the scope's lists. |
| s07.md:132, 109, 267 | FIRM | self-contradiction | Exit table day 126 says "prepare ... digital visual", but field 5 (109) builds it in 128's panel-preparation block, and field 8 gave devices only on 122 to 127. | 132: "Prepare an informal explanation and panel outline; the digital visual is built on 128." 267: devices "on 122 to 128 ... the digital visual built on 128 for 129". |
| s07.md:267 | FIRM | cannot run in its minutes | Half-class device rotation on 124 to 126 types about 400 words (plan's own figure). The final is 800 to 1,200 words. The 400 to 800 words left need about 30 to 50 minutes of typing, but 127 gives each student one 10-minute rotation. | Field 8 now says the remaining typing needs an in-school lab window before 128, 127's rotations only link, share and update, and W.9-10.6 is recorded unfinished without the window. |
| s07.md:123 | SOFT | fact, source to check | The exit 117 key says Darwin names the gull's closest relative "in the Strait of Magellan". The 1839 page could not be reached (proxy), and the later text, from memory, says "southern parts of South America". | Check page 461 of F10.3. If it does not say this, write "southern South America". |
| s07.md:78-85 | SOFT | beyond days.csv codes | Day 128 scores retained records for SL.9-10.1a to d, L.9-10.4b, L.9-10.6, W.9-10.9b and W.9-10.10, which are not in day 128's codes or the scope's 128 ledger. The minutes fit (28). | Mark them as retained-record confirmations, or ask the layer above to name them in the day 128 note. |
| s07.md:103 | SOFT | exit gives answer | C130 defines disorientation and beacon in its own sentences, so the technical-meaning part of R130c can be copied. | Ask for the effect in context, not the meaning. |
| s07.md:126, 128, 132 | SOFT | more than one ask | Exits 120, 122 and 126 each ask two things. The brief asks for one. | Split, or keep the second part as an unscored follow-up. |
| s07.md:109 | SOFT | timing wording | "126's last five minutes" for the informal explanation and outline collides with exit time. 126 has a free 8-minute independent-reading slot. | Say "in the 8 minutes freed from independent reading on 126". |
| s07.md:125 | SOFT | exit form | Exit 119 pairs the real reserved passage with an invented line. DEFAULTS says never a card invented for the exit. | Use a reserved sentence from the ecology page in place of the invented line. |
| s07.md:133 | SOFT | tight block | 127's 8 minutes hold independent reading, five 90-second conferences and the exit. | Move the exit into the 12 revision minutes. |
| s07.md:132 | SOFT | key tags | "(C, E)" tags two letters on one wrong answer (checker note). | Keep both only if they are two separate wrong answers. |

Counts: 4 FIRM, 8 SOFT.

For the layer above:
- days.csv day 127 note: "15 devices give two ten-minute publication rotations; compose on days 124 to 126" does not let 30 students type an 800 to 1,200 word piece. Suggested change: add "An in-school lab window before day 128 types the remainder; the 127 rotations link, share and update."
- None of the frame, scope or progression rows makes the plan impossible otherwise.

For the layers below:
- Section plan 7.3 and day files should carry the day 128 digital-visual build and the lab window.
- Items for C130 R130c should not ask meanings the passage defines.
- Check the Darwin 1839 page locators (461 to 462, 474 to 475) and the gull wording when the excerpt is filed.

Checked:
- Header, sections, kinds and day span against days.csv; the Day list regenerated for s07 only.
- Codes per day, assessed days, retrieval rows and the no-readiness call against the scope.
- Discussions 121 and 124, the research stage 122 to 124, due day 128, panels of five, and Biology timing and bridge.
- Word lists and word-family slots against the scope and days.csv.
- Minutes on 124, 125, 127, 128 (28 + 10 + 10 + 2), 129 (50) and 130 (5 + 8 + 6 + 6 + 25), and marking (270).
- Model and C130 word counts.
- Model facts against the USGS ecology page and captions; the NPS Thomas article structure and sentence; Callicrate 2014 cited as background.
- Progression grade 9 limits: two-level outline, single and paired choices, no headings required.
- Sensitivity: evolution taught without belief statements; threats kept as context; no solution design.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Day list rows 125 to 127 rebuilt from days.csv (SL.9-10.4, 5 and 6 restored).
2. Field 2 word table and line 23 replaced with the scope's week 24 to 26 lists.
3. Exit table day 126 and field 8 now build the digital visual on 128, with devices on 122 to 128.
4. Field 8 now states the typing arithmetic and requires a lab window before 128, or W.9-10.6 is recorded unfinished.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-9:7": {"docs/courses/english-language-arts-grade-9/s07.md": "a47be13e2e0c5926"}} -->
