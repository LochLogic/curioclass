STATUS: PASS

# Page delta read, social-studies-grade-3 key-read fixes round 2 (units 2, 5, 7), 2026-12-08

## Hunks checked

- u02-2/cards-exits-28-32.md:29-35 (s02-E30b): Board A / Board B labels and made-up defaults; nothing names the selector in a label; the made-up notes agree with line 10's print rule. OK.
- u02-2/d030.md:17 Before class (s02-E30b): agrees with the cards page; 80 words, at the cap. OK.
- u02-2/d030.md:34 Exit (s02-E30b): labels match the stem. OK.
- u02-2/d030.md:43 At home Swap: names the same three defaults. OK.
- u02-2/d030.md:63 Credit: lists the three invented defaults. OK.
- u02-2/key-exits-28-32.md:12 card notes and built block 44-46 (s02-E30b): block matches items.csv; the off-item wrong row is gone; the defaults give voters / voters / the mayor; "Voters choose all three" is still wrong under any records, since one board is appointed. Section plan u02-2.md:32 still agrees. OK.
- items.csv s02-E30b, wrongs.csv (removed bus row): OK. The fault the r2 report named (appointed selector on nothing given) is removed.
- u05-7/cards-days113-116.md:83, d115.md:57, d116.md:30 and :98 (s05-P116a): stem, frame, look-for and Tomorrow line all say "goods and workers"; there is no "trading skills" left on a page. OK.
- u05-8/key-day120.md:78 (s05-R4): matches items.csv; it says the forced movement line is not scored; the R4 steps now rest on the frame and the Pike Cove / Tern Landing work. OK.
- items.csv s05-P116a, s05-R4: OK.
- s05.md:85 and :132, u05-7.md:103 and :113: agree with P116a and R4. OK.
- u07-5/d159.md:16, :44, :49, :87, :151: the outline is now named; the folder is in view at Q5 and closed at Reflection; teacher page 497 words, student 350. OK.
- u07-5/key-day159.md:12 card note and block (s07-Q2, Q5, Q5c, Q5d): matches items.csv; Q5 and Q5d no longer score the founders judgment twice; Q5c credits both interviews. OK.
- u07-5/packet-day159.md:14 (map A source), :58 (Q5 stem matches the item). OK.
- u07-5/packet-day159.md:16 ("What the crop shows, in words"): NEW FAULT, see below.
- items.csv s07-Q2, Q5, Q5c, Q5d; s07.md:56 and :62; sources.csv U7B: agree with each other and the key. OK.

## New fault found and fixed

1. courses/social-studies-grade-3/u07-5/packet-day159.md:16 (s07-Q2). The new map description sits in the printed per-child packet with no teacher-only mark. It says Province of Main is "edged with the same yellow band" as Massachusetts, and that today's outline has "nothing north of New Hampshire". That puts the Q2 answer in print, which contradicts the key's card note: "that is the Q2 answer, so never say it aloud". Change: the paragraph lead-in now reads "What the crop shows, in words (teacher only, for checking the crop; never printed or read aloud, since it states the Q2 answer):". No item row changed, so no key block changed.

## Noted, not changed (came before this round, or the fixer left it for the lead)

- s05.md:132 describes the day 116 Route Card exit as "Why did goods and workers gather at Port X?", but s05-E116 asks where the sugar sailed from and to. This mismatch came before this round; the hunk changed only the answer wording.
- d159 At home says "Skip. The folder records." but then lists "Your records" (R5, R7). Q5c at home may need the take-home interview from the folder. This came before this round.
- d030 Tomorrow's error A meaning (belongs to E30): the fixer left it for the lead.
- u05-7.md:17 still says "trading skills" where it explains the standard: the fixer left it on purpose.

## Checks

- printday.py check: every check item prints on a page of its own day.
- keypages.py check: 131 pages, 0 lines.
- unitplan.py check: all PASS.
- gate.py --course social-studies-grade-3: 0 failing findings, no FAIL-NEW, not blocking (/tmp/ss-sec/g3-pdelta2-gate.txt).
