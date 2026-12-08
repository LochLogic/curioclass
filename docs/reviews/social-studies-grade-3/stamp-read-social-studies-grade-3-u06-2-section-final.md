STATUS: PASS
Line: section social-studies-grade-3 6.2 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-3/u06-2.md and its five pieces (opener, cards-day128, cards-day129, cards-exits-128-129, key-exits-128-129). I judged them against s06.md, the days.csv rows for days 128 and 129, the s06 rows of items.csv and wrongs.csv, and the ss3-founding-ideas and ss3-state-constitution progression rows. The facts and quotes check out: the Article I to III opening sentences; the May 1787 meeting, the 17 September signing and nine of thirteen states; 1789 proposal and 15 December 1791 ratification; the speech and free-exercise phrases; the Massachusetts dates of 2 March and 25 October 1780. The exit stems match items.csv word for word, and both days add up to 40 minutes. As found, there were 2 FIRM, both in cards-day129: the right and limit card was labeled an optional extension, and P129b printed under a part that does not do it. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u06-2/cards-day129.md:20,28 | FIRM | piece contradicts plan | The plan makes the right and limit card the day 129 record and evidence ("the class completes a two-column card", 5 minutes). The piece labeled it "Longer extension... only a Longer extension", so a teacher would skip the planned record. | Heading changed to "(class card, teacher board)"; the note now says the class fills it in the five-minute part as the day's right and limit record. (done) |
| courses/social-studies-grade-3/u06-2/cards-day129.md:40 and docs/courses/social-studies-grade-3/u06-2.md:74 | FIRM | piece and plan contradict the item | Item s06-P129b ("Draw each on the strip by its year and write its job", as in the goal map's "places three documents by year") was printed under a detail sort that never asks for it, so the child got a task with no part to do it in. | Part rewritten in both files: the six heard each sort one detail card aloud, then each child draws the three documents on the strip by year with each job (P129b). Still 6 minutes. (done) |
| courses/social-studies-grade-3/u06-2/cards-exits-128-129.md:14 | SOFT | weak exit | The Kestrel Isle card says "judges decide", so E128b ("courts or judges") can be answered by copying. | Use a neutral word ("a panel of three") in a later revision. |
| courses/social-studies-grade-3/u06-2/cards-exits-128-129.md:30 | SOFT | stray marker | A keyread line names s02-T41b, a unit 2 item, on a unit 6 card. | Remove or correct it at the next keyread. |
| courses/social-studies-grade-3/u06-2/cards-day128.md:30 | SOFT | confusing term | "Two branches of lawmakers" (the 1780 constitution's own phrase) in a lesson about three branches. | Say "two houses of lawmakers". |
| courses/social-studies-grade-3/u06-2/cards-day128.md:22 | SOFT | quote cut | The Article I sentence is cut before ", which shall consist of..." with no ellipsis. | Add "..." before the closing mark. |
| courses/social-studies-grade-3/u06-2/cards-day129.md:18 | SOFT | unclear card | It says "the speech card on the student page (made up case)" but prints no case. | Say the child makes up the case. |
| docs/courses/social-studies-grade-3/u06-2.md:40-42 | SOFT | routing | O and E from E129 both go to day 130's single five-minute repair slot. | Say which one goes to the side table if both are many. |

Counts: 2 FIRM, 6 SOFT.

Items whose printed task or key changed: s06-P129b (the instruction around it now matches its stem; the stem and key are unchanged).
For the layer above:
- items.csv s06-Q4b steps (the item this section owns; its key is printed on 6.4's key-day135.md): replace "a named difference | President and Governor, or state and country" with one look-for, "a named difference the two texts show". Today a right answer such as "Pinewood has one House of Delegates" or "B lists a right to petition" scores 1. This is counted as FIRM in the 6.4 report.
- s06.md field 5 calls the own-state card "a new official passage"; items Q4 and Q4b use the invented Pinewood card. Make the two agree.
For the layers below: re-check day 129's day file against the revised three-documents part and the right and limit card (the gate showed no "changed upstream" line).

Checked:
- The plan against s06.md, days.csv 128 and 129, items and wrongs rows (E128 to P129b, P128b, Q2 to Q2c, Q4, Q4b, R2, R2b)
- Facts and quotes against the archives.gov transcripts, from knowledge
- Error routing (T and O to day 128, K and P to day 129, E and O to day 130)
- Minutes; no belief asked on E129; built key blocks left untouched
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. cards-day129.md: the right and limit card is now the class record, not an extension.
2. cards-day129.md and u06-2.md: the three-documents part now runs P129b (strip and job) after a spoken sort.
Checks: unitplan.py PASS for u06-2.md. plan.py: only the baseline course-wide FAIL shape-note lines for days 128 and 129. printday.py and keypages.py report no FAIL. gate.py reports 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:6.2": {"courses/social-studies-grade-3/u06-2/cards-day128.md": "ae49025a1b0e44b6", "courses/social-studies-grade-3/u06-2/cards-day129.md": "41282d00e10e7a21", "courses/social-studies-grade-3/u06-2/cards-exits-128-129.md": "d7fbcce32f445401", "courses/social-studies-grade-3/u06-2/key-exits-128-129.md": "78c9295e54a8ff83", "courses/social-studies-grade-3/u06-2/opener.md": "ec46c78fffa82317", "docs/courses/social-studies-grade-3/u06-2.md": "bc400d294518aa47"}} -->
