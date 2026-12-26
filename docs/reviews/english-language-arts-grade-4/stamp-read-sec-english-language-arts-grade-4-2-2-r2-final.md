STATUS: PASS
Line: section english-language-arts-grade-4 2.2

I read the section plan docs/courses/english-language-arts-grade-4/u02-2.md in full, along with its three pieces (opener.md, practice-counts.md, text-structure-map.md). I judged them against s02.md, the days.csv rows 45 to 50, and the items.csv, wrongs.csv, handbacks.csv, materials.csv and skills-sequence.csv rows for those days. I also checked the texts the section releases or reserves: g4-u2-01, g4-u2-02, g4-u2-03 and g4-u2-p48. Days, kinds, codes, exits, owned items (D48a to d), readiness R5 and R6, the D44 and D48 revision timing and the discussion design all agree with the unit plan and the data. Every reserved exit span was still unread when its day came: section 2.1 holds the skunk's last two sentences, packet C, Graph 1 and the water path. Each exit key is supported by its passage, and the facts in the passages are correct. The section has no FIRM fault. Three places where the plan's copy of a key had drifted from items.csv (version 2) are now aligned word for word.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-4/u02-2.md:103, 123, 77 | SOFT | other | The plan's key text for s02-X47, s02-X50-oral (E key) and s02-A48d-count paraphrased the items.csv wording (version 2) instead of copying it. | Done: each key now copies items.csv word for word. |
| u02-2.md:123; opener.md:20; d050.md Tomorrow | SOFT | one-adult | The remaining 24 X50-oral turns fill day 51's 18-minute skills On your own exactly: 24 x 45 s = 1,080 s = 18.0 min. That leaves no changeover time, and the skills block that day has no catch-up group or cold reads (d051 moves them to the unit block). It runs only if many turns finish under the 45-second cap. | Not changed here because the fix would touch day 51 in section 2.3. Suggest 12 turns on day 51 and 12 on day 52 in the skills On your own, after the support group (12 x 45 s = 9 min). This needs d051, d052 and the items.csv `steps` and handbacks.csv rows changed together. |
| skills-sequence.csv rows 45 to 50 (used by the plan's "Skills exits") | SOFT | rule4 | Each day's analysis-strip word is an inflected form of a word the class mapped and dictated earlier that day: autograph to autographed, telegram to telegrams, telescope(s) to telescoping, telephone to telephoned. The split can be answered from that morning's practice. | No change. This is for the lead to weigh at the data layer. |
| items.csv codes for K46-recall, K47-recall, K47-word, K49-word, X50-oral | SOFT | other | Codes do not fit the tasks. K46-recall removes an opinion but is coded RI.4.7. K47-recall names a counted unit but is coded RI.4.9. K47-word and K49-word are sentence combining but are coded RF.4.3a. X50-oral asks for an explanation from a passage but is coded SL.4.1a. | Listed under Data fixes. |

Counts: 0 FIRM, 4 SOFT.

Items whose printed task or key changed: none. Only the plan's copies were aligned to items.csv; no stem or key in the data changed.

Data fixes for the lead (optional, all SOFT):
- items.csv s02-K46-recall: code RI.4.7 to RI.4.2.
- items.csv s02-K47-recall: code RI.4.9 to RI.4.7.
- items.csv s02-K47-word and s02-K49-word: code RF.4.3a to the course's sentence-combining code (the skills-sequence `warmup` is "combine:").
- items.csv s02-X50-oral: code SL.4.1a to RI.4.3 if the lead accepts a code outside the day's row; otherwise SL.4.1d.
- If the X50-oral schedule changes: in items.csv s02-X50-oral `steps` and wrongs.csv s02-X50-oral note, change "24 on E in 18 minutes on 51" to "12 on 51 and 12 on 52, 9 minutes each". Make the same change in the handbacks.csv 50 to 51 X50-oral rows.

For the layer above:
- P48 Display B prints "Each block represents three scenes", and D48a-scale asks what one block represents. The item is answered by reading the legend aloud (SOFT; s02.md field 5 and g4-u2-p48). If a scale-reading item is wanted, keep the legend and ask instead how many scenes four blocks represent.
- s02.md field 5 words D48d-count as "Tell a reader what the practice counts show, in your own words." items.csv (the data) reads "In your own words, tell what both practice counts show." Align the unit plan's copy.

For the layers below (day faults): one day fault was found and fixed. d049's Warm-up gave the whole 5 minutes to the D48 revision on top of the K49 recall. See days-2.2.md.

Checked / not checked:
- Checked: plan header and fields 1 to 11 against s02.md and the days.csv rows. Owned D48 items and keys against P48. Every exit passage and key against its text (X45 C last paragraph, X46 Graph 1, X47 skunk sentences and packet C, X49 E paragraph 1, X50 C limit paragraph and Overview paragraph 5, X50-oral D paragraph 1). Whether each reserved span was held in the section 2.1 days. Skills words against skills-sequence.csv. Handbacks. The three pieces. Facts on armadillo, skunk, octopus, porcupine, hermit crab, poison frog and hover fly.
- Not checked: whether texts outside the spans used here are right. The 2.3 day 51 file, beyond its X50-oral part. Every key solved blind.

The read found 0 FIRM. Fixed and re-checked: none FIRM. SOFT copy alignments are in u02-2.md (X47 key, X50-oral E key, A48d-count key).

daycheck.py after fixes: clean.

<!-- read-hashes {"section:english-language-arts-grade-4:2.2": {"courses/english-language-arts-grade-4/u02-2/opener.md": "3b22294c9509110c", "courses/english-language-arts-grade-4/u02-2/practice-counts.md": "9aabb14b9669edb1", "courses/english-language-arts-grade-4/u02-2/text-structure-map.md": "f93d3497b99b98bd", "docs/courses/english-language-arts-grade-4/u02-2.md": "1c4c5d3df5e06c8e"}} -->
