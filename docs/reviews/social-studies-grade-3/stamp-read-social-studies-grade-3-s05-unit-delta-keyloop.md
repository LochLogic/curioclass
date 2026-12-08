STATUS: PASS
RIPPLE: none

Small-change read of docs/courses/social-studies-grade-3/s05.md against its own diff; the parent (scope and sequence, days.csv) has no diff since the full read. Each changed row was checked against items.csv (s05-E90 to E119, M1 to M8, Q1 to Q8d, R1 to R9, S1 to S8), days.csv rows 90 to 121 (including check_min for day 120: directions 3, assessment 30, marking 5, collection 2) and sources.csv (U5U, U5Y, U5R8, U5R9, U5AG to U5AL). The changes bring the plan into line with the items: Owner cells now name the section that teaches each code (5.2, 5.4, 5.8 by the day ranges in the plan's own header), day 120 minutes add up and match days.csv (8 + 2 + 7 x 2 + 6 = 30; 3 + 30 + 5 + 2 = 40), and the Q, R, E and dossier texts match the item stems and keys. The new facts have sources: Winslow's account printed in Mourt's Relation in 1622 (U5Y), the open-houses line (U5R8), the 1646 treaty's York River terms (U5R9), Georgia's 1751 change for the all-thirteen fact (U5AL), and Seloy as principal chief (U5AG). I found nothing unsafe, no wrong fact or key, and no contradiction with the layer above that changes what is taught or scored. Nothing was edited, so unitplan.py check was not run. RIPPLE is none because every changed row copies items and day pages that already exist (d120 runs exactly the new minute split and item set). Nothing new is asked of a lower layer.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/s05.md:64 | SOFT | Q1, Q2, Q5 and Q6 now each hold two written answers (Q1/Q1b and so on), but each still gets 2 minutes that also include reading two cards aloud. That is about 40 to 60 seconds per short sentence for grade 3 writers. It fits only if the cards stay very short. The plan already says its time targets are untested and "Shorten dossier text if the minutes do not fit". | Watch this in the first trial. If it runs long, take the 2 reading minutes from the S strip or cut the b parts to one word or a phrase. |
| docs/courses/social-studies-grade-3/s05.md:58 | SOFT | The MA.3.T3.3 Meets asks for "one shared feature and one difference", but s05-M4b scores only "one label that changed". The shared feature lives only in E96, which is practice. | Change the Meets to the M4b key (one changed label, not read as an empty place), or add the shared feature to M4b. |
| docs/courses/social-studies-grade-3/s05.md:81,84 | SOFT | The code split differs from items.csv. The plan puts Q6 and Q6b under MA.3.T5.5 and has Q6 also answer T5.5c. items.csv codes s05-Q6 as MA.3.T5.5c and s05-Q6b as MA.3.T5.5. Every part is still asked. | Change the T5.5 row to "Q6b" and the T5.5c row to "Q6". |
| docs/courses/social-studies-grade-3/s05.md:56 | SOFT | M2 says "point to" the continents and ocean. s05-M2 says "Label". Pointing is allowed as an answer, so the two agree in effect. | Use the item's verb. |
| docs/courses/social-studies-grade-3/s05.md:127,163 | SOFT | The day 111 exit has two names: "New Northern Labor Card" in the exit table and "Charlestown Labor Card" in the goal map and the item. This row did not change in this diff. | Use one name. |

**For the layer above** (not failed; the ss node's file, days.csv):
- days.csv day 99 note still says "exit uses new Conflict Source Labels, distinct from worked and assessment passages". The exit is now the invented Pier Rule Pair (s05-E99, E99b). days.csv's own shows column already maps day 99 to E99 and E99b, so only the note's card name is out of date. Fix: change the note to "exit uses the Pier Rule Pair, invented for practice". A stricter reader could call this a contradiction of the layer above. I call it SOFT because the note's real rule (fresh, distinct from worked and assessment passages) still holds and the scored items are the same.
- days.csv day 112 note says "assessment family lines remain withheld". The unit plan (line 239) and U5R7 now say the family lines are used nowhere. The two do not conflict, but "assessment" suggests they appear on day 120. Fix: "family lines are used nowhere".

**For the lower layers / data:**
- sources.csv U5U's note still says "the harvest gathering is named by date only". Days 103, 117 and 118 now read Winslow's account through U5Y. That row's note should point to U5Y.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-3:5": {"docs/courses/social-studies-grade-3/s05.md": "55d756fdb9fed28b"}} -->
