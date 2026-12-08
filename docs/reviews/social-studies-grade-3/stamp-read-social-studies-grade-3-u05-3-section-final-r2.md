STATUS: PASS
Line: section social-studies-grade-3 5.3 (trusted final read)

Read cold, in full: docs/courses/social-studies-grade-3/u05-3.md and its pieces in courses/social-studies-grade-3/u05-3/ (opener.md, cards-days97-99.md, cards-exits-97-99.md, key-exits-97-99.md), against s05.md (fields 4, 5, 10), days.csv days 97 to 99, items.csv s05-E97 to s05-P99g, sources.csv U5A, U5B, U5C, U5O, U5R2, U5R3, U5AG, U5AH, U5AI, U5R8, U5R9. As found, the section was written before the layer-above pass and contradicted it in six places. All six are fixed inside the section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-3.md:10,57; cards-days97-99.md:25; opener.md:17 | FIRM | contradicts layer above; key unanswerable | Card 2 says "The page names no Timucua leader for Seloy". U5AG (s05.md:236) names Seloy principal chief in 1565, and s05-P97e is keyed "The page names Seloy as principal chief but no decision he made". | Done: Card 2 names Seloy, principal chief of the region in 1565 (U5AG), with the decision box blank. Plan and opener match. |
| u05-3.md:10,69; cards-days97-99.md:41-46; opener.md:37 | FIRM | goal not taught | days.csv 98 asks "Wahunsonacock and John Smith compared". The section cut Smith as unsourced (U5AH now sources him) and used the Virginia Company. The plan spelled the name Wahunsenaca against U5C. | Done: Card B is John Smith (council member, president from September 1608, the work rule; answered to the Virginia Company; U5AH). His food trips are left out because they touch the held-back siege line. The spelling is now Wahunsonacock. |
| u05-3.md:29 | FIRM | copy differs from data | E98 asked "Why did Wahunsenaca order a siege of the fort?". s05-E98 and s05.md:114 ask "What problem were the Powhatan towns facing when Wahunsonacock gave that order?". | Done: copied word for word, with the key from the item. |
| u05-3.md:66-71 | FIRM | readiness missing | s05.md:39 sets a retrieval task on grade 2 ss2-nation-of-immigrants on day 98. The day had none. | Done: three minutes at the head of "Why people came" (prompt, answer, the miss move, no family histories). It is also printed in cards-days97-99.md. Field 2 says so. Minutes unchanged (40). |
| u05-3.md:80; cards-days97-99.md:76; opener.md:19 | FIRM | contradicts layer above | Day 99 "from both sides" gave the company side as a label only ("no passage was read"). s05.md:232 assigns the Waterhouse sword line (U5AI) to day 99. | Done: the label plus a plain summary of the U5AI line. The U5R8 line is held, the slur is never read, and the 1646 treaty is named by date only. |
| u05-3.md:28,112 | FIRM | contradicts layer above | E97 and field 11 say dossier B's St. Augustine card repeats E97's fact. s05.md:100 dropped that card. The E97 copy also added "Say one thing." to the item stem. | Done: removed, and the stem now matches s05-E97. |
| cards-exits-97-99.md:20 | SOFT | locate-only | The E98 card prints "colonists kept demanding food from the Powhatan towns", almost the key's words. Source-reading, passable by locating. | Optional: reword the card line ("the English kept asking the towns for food"). |
| cards-days97-99.md:24 | SOFT | clarity | Card 1 fills "Answered to: the Spanish crown" and in the same line says to leave the box blank. | Print the box blank with the reason. |
| cards-days97-99.md:31 | SOFT | names | The card says "the principal", while P97f asks about "Ms. Ito". P99d/e say "Label 1/2", which this card does not use. | Name Ms. Ito; number the two papers Label 1 (Pamunkey) and Label 2 (company). |
| u05-3.md:56 | SOFT | unsourced | "The Timucua people and their descendants are part of communities today (source to check)". U5A is silent. | Keep it unsaid until it is sourced. |

Counts: 6 FIRM, 4 SOFT.

Items whose printed task or key changed: s05-P97e (Card 2, its printed card, now names Seloy).
For the layer above: none.
For the layers below: d097 Card 2 as above. d098: the Smith card and the retrieval task (gate note: d098 does not use 1608). d099: read the U5AI summary beside the Pamunkey history.

Checked:
- Rows 97 to 99 of s05.md fields 4 and 5, days.csv goals and notes, item stems and keys E97, E98, E99/E99b, P97a to P99g against the cards.
- Facts against sources.csv.
- No role play; the war is named plainly; no slur; nations in the present tense.
- Minutes: 97: 10+7+12+9+2; 98: 5+5+8+12+8+2; 99: 10+5+12+8+3+2.
Not checked: day files.

The read found 6 FIRM. Fixed and re-checked: (1) Seloy named on Card 2, plan and opener; (2) a Smith card on day 98, with the spelling; (3) E98 copy; (4) day 98 retrieval in the plan and cards; (5) the Waterhouse U5AI summary on day 99 in the plan, cards and opener; (6) the stale dossier B flag removed and the E97 stem matched.
Checks: unitplan.py PASS (u05-3.md). plan.py: only the pre-existing baseline shape-note lines (days 97 to 99). printday.py and keypages.py: no FAIL beyond the known s05-S1..S8. gate.py: no new failing lines, no "changed upstream". Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:5.3": {"courses/social-studies-grade-3/u05-3/cards-days97-99.md": "78271cc81bbf8f76", "courses/social-studies-grade-3/u05-3/cards-exits-97-99.md": "e9c25703bcec3e64", "courses/social-studies-grade-3/u05-3/key-exits-97-99.md": "d6d3edc7dce35fb0", "courses/social-studies-grade-3/u05-3/opener.md": "1787020b59f9aeb0", "docs/courses/social-studies-grade-3/u05-3.md": "91a801177a2c92d3"}} -->
