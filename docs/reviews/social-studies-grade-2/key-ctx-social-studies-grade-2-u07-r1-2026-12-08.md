STATUS: FAIL

# Delta read, social-studies-grade-2 unit 7, round 1 (2026-12-08)

Reader: a delta reader (not blind; keys read). Material: /tmp/ss-sec/g2ctx-u7.md. I read every page named in (a) or (b) in full, plus d090.md and d091.md, which the day 89 to 91 turn changes reach. I also read the items.csv rows for s07-X87 to s07-X93b and s07-E1 to s07-E19.

No fault reaches a context item of a page listed under (a). The faults below reach s07-E7, s07-E8, s07-E10, s07-E11 and s07-E19, which are not context items of any waiting page, so no --reopen applies.

## courses/social-studies-grade-2/u07-3/blank-report-page.md (waiting)

- Change: line 12, the map line adds "put the water symbol in your key".
- Items checked: s07-X89, E1, E2, E3, E4, E15, E16, E18, and E5 as well.
- Direction A: the change sets up the key that E5 scores ("finds the water symbol in the key, then shows that symbol on the map"). It does not give away where the water is, and it does not touch the part boxes, the claim or the fact lines that the context items rest on. d089.md:38 and :59 now match it.
- Verdict: PASS.

## courses/social-studies-grade-2/u07-3/cards-exits-88-90.md (waiting)

- Change: line 23 sets the day 89 digital turn to "the day's seven". Line 29 sets day 90 to "the day's nine" and adds that the other fourteen direct their entry at their day 91 showing.
- Items checked: s07-X88, X88b, X89 to X89d, X90 to X90d.
- Direction A: the counts (7, 9, 14 = 30) agree with the rotation sheet (:10), d089.md:17 and :39, and d090.md:17, :33 and :37. Nothing changes the day 88 card or X88b. The teacher-only key (:36 and :37) still fits.
- Verdict: PASS for the page. Fault F3 is the downstream effect, in d091.

## courses/social-studies-grade-2/u07-4/packet-assessment.md (waiting; no base found, whole page read)

- Changes (from (b)): item 2 steps 2 and 3 (:32, :33) now ask the child to write 1 and 2 beside the facts and on the cards. Item 3 steps 3 and 4 (:43, :44) now say "on Page I" where they used to say "on it".
- Items checked: s07-E6 to E13.
- Direction A for E6, the context item: step 1 is unchanged, and the new numbering in steps 2 and 3 does not change what E6 asks or give it away. PASS for E6.
- Direction B: faults F1 and F2.
- Verdict: FAIL (F1, F2; neither reaches E6).

## Pages in (b) only

- u07-2/key-exits-85-87.md:39, the X87 wrong answer now matches the items.csv sample. PASS.
- u07-3/blank-rotation-sheet.md:10, seven and nine names, 2.5 minutes each, fourteen on day 91. This agrees with d089 and d090. PASS.
- u07-3/d089.md:38 and :59 add the water symbol to the key. This agrees with the report page and E5. PASS.
- u07-4/key-assessment.md: E7, E8, E11, E12, E13 and E17 match items.csv. PASS, apart from F1 and F2, which reach these items through the sheet.

## Faults

- F1 (s07-E10, s07-E11). packet-assessment.md:43 and :44 now print and read "on Page I" right under step 1 ("Circle Page I or Postcard P", :41). The whole sheet is read aloud once before the steps (:10), so a child hears that the work question is answered on Page I before choosing. That gives away E10 and makes E11's "the one you circled" moot. Suggested change: put back "on the one you circled" in :43 and :44 and add a key note that a Postcard P choice scores E12 and E13 not yet seen. Or print and read steps 3 and 4 only after step 1 is marked.
- F2 (s07-E7, s07-E8). packet-assessment.md:30 does not say clearly whether the three supporting-question cards are printed on side 1 or handed out. Steps :32 and :33 now ask the child to write 1 or 2 on a card, and key-assessment.md:10 scores items 2 and 3 from the printed sheet. Shared or loose cards would leave no per-child mark to score. Suggested change for :30: "Side 1 prints Page I and the three supporting-question cards beside these steps: ..."
- F3 (s07-E19). d091.md:37 says "the seven in each circle who carry a turn from days 89 and 90 and direct their entry take about 30 seconds more". After this round the children who still need an entry are the fourteen with no day 89 or 90 turn (cards-exits-88-90.md:29, blank-rotation-sheet.md:10, and the same line's own last sentence). A teacher may give the extra time to the wrong children, and an entry E19 needs may never be made. Suggested change: "the seven in each circle with no day 89 or 90 turn, who direct their entry here, take about 30 seconds more".

## Settle

The job's settle command names unit 5 (`ctx settle social-studies-grade-2 5 ...`), but this job's unit slot is 7. I did not run it, so the three waiting pages are not yet settled. Intended outcome for each: no --reopen.
