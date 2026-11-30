# Cold key recheck 6: math grade 1, unit 1 (2026-11-30)

Run: math-grade-1-u01-20261130-7. Nine named items, all nine solved cold. This was not a full read, so step 6 was skipped.

I have not worked on any part of this unit.

## Result

- **No fault found:** s01-X13a, s01-X13b, s01-X15a, s01-X15c, s01-D2q-more, s01-D2q-fewer.
- **Fault:** s01-D2a, s01-D2r-more, s01-D2r-fewer.
- **Open point:** Number reuse between checks waits for the owner's rule 4 decision. No item is marked bad for number reuse.

## Exposure

None.

Project files opened before reveal: docs/pipeline/briefs/key-read.md; this run's packet.md and answers.csv; and, through
`view`, cloud-check.md, exit-13.md, exit-15.md and exit-box-15.md. The directions were read only as printed in the packet.
I did not open the directions file itself. CLAUDE.md was shown to me automatically. It only points to AGENTS.md and
HANDOFF.md. I read AGENTS.md after reveal and did not open HANDOFF.md. My instructions also came with the owner's saved
notes index, which had no answers for this unit.

Linked sheets: cloud-check.md to all five D2 items; exit-13.md to X13a and X13b; exit-15.md to X15a and X15c;
exit-box-15.md to X15c. I drew the packet's pictures and looked at each one. They match the counts in the keys.

## Faults

### 1. s01-D2r-more and s01-D2r-fewer: a listed wrong method can earn credit

There are 6 kites and 3 spirals. The difference is 3, and the last word when counting back from 6 to 3 is also 3.

- Take a child who marks 5, 4, 3 and gives the last word, 3, as the answer. This is listed error B, the stopping word
  given as the answer after steps back.
- The steps say not to use B when that word is the right difference. They also say three marked steps show the
  difference. So this child is marked shown.
- A child who makes the same mistake with kites and puffs marks 5, 4, 3, 2, says 2 and gets error B. The child's choice
  of groups decides whether the mistake is found.
- The B rows in wrongs.csv have no exception for the right difference, so they conflict with the steps. The X15c row
  has that exception. Adding it here would fix the conflict, but the mistake would still earn credit.
- The section 1.4 opener says not to infer a method from a correct number alone. The rule about a bare 3 stops a child
  who only counts spirals, but it does not stop this child, because the step marks are there.

**Change (data and page):** on cloud-check.md, change one puff picture to a spiral. The counts become kites 6, puffs 1,
spirals 4. The total is still 11 and the kite count is still 6. The differences are 5 for kites and puffs, 2 for kites and
spirals, and 3 for spirals and puffs. I checked all three pairs: no difference equals either count in its pair. Update:

- items.csv: D2a, D2r-total (working only: 6+1+4), D2r-puffs (1), D2r-spirals (4), D2r-more and D2r-fewer, with their
  samples. In both D2r comparison items, the bare answers that count become 5, 2 and 3. Remove the sentence about a bare
  3 for kites and spirals. Keep the general rule about a difference that equals a group count, since a child's own
  display can still cause that.
- wrongs.csv: the D2r-more and D2r-fewer rows. Change the B example to "such as 6 or 1 for kites and puffs", and add
  "unless that word is the right difference". That exception is still needed for a child's own display.
- key-assessment.md to match.

Every item linked to cloud-check.md then needs another new reader. The new numbers also need the owner's rule 4 decision.

**Made at:** data (the numbers chosen), then copied to the page.

### 2. s01-D2r-more and s01-D2r-fewer: the error F rows don't fit a child's own counts

The steps say to use the child's own counts when the display has an error, and they allow F for the larger count. But the
F rows name only 6 and 3, and the row for 6 says to use F "only" for a comparison with "the six kites". If a child shows
5 kites and 2 puffs and gives 5 as the difference, the steps support F but the rows don't. Two scorers could disagree,
and F decides which return group the child joins. X15c covers this case with "or the child's own larger count".

**Change (data, then key page):** in each item, replace both F rows with one: "The larger count of the child's two
groups, with no step marks", error F, "Larger count used as difference." This also works with the new counts in fault 1.

**Made at:** data.

### 3. s01-D2a: "slip" names something the child doesn't have

The sheet shows drawn creatures, not slips, and the other prompts that name everything on the sheet say "creatures". There
are no cloud-creature slips to hand out: survey-slips.md is for D1 only and says it has no cloud creatures. But the
packet's directions list slips and the sheet as separate things. No direction I read tells the child that "slip" means
a drawn creature. The same day, "slips" also means the group's real D1 list. A teacher could look for slips that don't
exist, and a child could look at the wrong ones.

**Change (data, page, key page):** change the stem to "Make a labeled display with one mark for each creature." Change
"slip" and "slips" to "creature" and "creatures" in the D2a answer, steps and D, E wrong answers. In the directions
file, say the creatures are drawn on the sheet and there are no separate slips. Fault 1 already sends D2a to a new reader.

**Made at:** data, then copied to the page. The directions file is the lead's.

## What I checked in each set

### X13a and X13b
- Counts: hopping 7, drawing 6, building 5. Differences: hopping and drawing 1, hopping and building 2, drawing and
  building 1. I solved all three pairs as more and as fewer questions, by matching, steps up, steps back and counting
  both groups.
- No difference equals either count in its pair, so a larger count, a smaller count or a stopping word is never right.
- A joined question can collide: hopping and building together are 12, drawing is 6, and the difference is 6. The key
  already says a bare answer is not enough there.
- A question in the wrong order, or one asking only which group has more, loses credit only in X13a.
- **Not a fault:** a child who reads each five bundle as 4 gets 6, 5 and 4, so the differences stay the same. This is not
  a listed wrong method. X13b scores the comparison, and I found no prompt or key that scores reading the tallies here.

### X15a and X15c
- Counts: winged 8, finned 3, spiky 1. The difference is 5. No wrong method listed for X15c gives 5 for these
  pictures. The second row happens to have 5 winged animals, but counting one row is not a listed method.
- X15c accepts an answer from its own pictures or from the child's X15a display, and scores a display error only in X15a.
- If a child's own display makes the difference equal a group count, a bare answer is not enough. If that happens with
  the stopping word, the B row has an exception. The child's error causes that, not the printed numbers.
- I also read X15b, which uses this display. It scores a display error only in X15a.
- X15c is marked "practice" in the data but is a judged exit item. The day 15 note says so, so this is not a fault.

### The five D2 items
- Counts: kites 6, puffs 2, spirals 3. Differences: 4, 3 and 1. I solved all three pairs in both directions. Only kites
  and spirals have a difference equal to a count in the pair.
- A wrong-order, which-group or joined question loses credit only in its D2q item. A display error is scored only in
  D2a. I checked all three joined questions (joining any two kinds and comparing with the third). None has a difference
  equal to a count compared.
- Both questions may use the same two kinds. Nothing asks for different kinds, and the key doesn't require them.
- I also read the rows for the other D2 questions and answers, but I did not solve those items in this run.
- **Not a fault:** the display is on the front of the sheet and the comparison lines are on the back, so a child has to
  turn the sheet over to match. Other accepted methods fit on the line.
- **For the lead to look at:** D2r-fewer has the part "interpret", but D2r-more and X14b, which is also a fewer
  question, have "answer-compare". I did not check what uses that field, so I did not count this as a fault.

No pages were held back, so there were none to check.

## My own errors, unsolved items and limits

- **My errors:** none in the nine answers. Before reveal I noted the risk of a child only counting spirals. The key
  handles that. I found the count-back problem (fault 1) only after reveal.
- **Unsolved:** none.
- **Not checked:** step 6 (reuse, sources and held material on day pages), the gate, real printed page size and breaks,
  time for D2, and any item outside the nine except as noted above. I read no day pages, only the day rows and section
  openers. No real child work was used.
- **Rules:** none that I know of were broken. My helper files are in _scratch/l87/tmp/math-grade-1-read-u1-2/. The
  first folder name was taken. I checked only exact paths, without looking inside any folder. Besides the -2 path
  I used, I also checked -3, -4 and -8, which I did not need to do. None of the three existed.
- After reveal I opened AGENTS.md, the math-grade-1 rows I needed in items.csv, wrongs.csv and days.csv, both section
  openers, key-exits.md for sections 1.3 and 1.4 (parts), key-assessment.md and survey-slips.md (text only). I listed the
  files in courses/math-grade-1/u01-3 and u01-4 to find the key pages. I ran homes.py once to check that days.csv was
  safe to open. I ran no git commands, and no command was denied.
- My first try at saving this report failed on a shell quoting error, so the first `close` found no report and stopped.
  I saved the report with the file tool and ran `close` again.

## Lead check (November 30, 2026)

The lead agrees with all three faults. The check sheet now shows 6 kites, 1 puff and 4 spirals. The differences are 5, 2
and 3, and none equals a count in its pair, so the right difference never matches a group count. The lead looked
at the new picture and counted it. With the right counts, a bare 5, 2 or 3 is enough. If a child's own counts make the
difference equal a group count, the child's matches, steps or group counts must show how the child found it. One error F row now covers the
larger count of the child's own two groups. The error B row makes an exception when the stopping word is the right
difference. D2a now says "creature", because the creatures are drawn on the sheet and there are no separate slips. The
totals, keys, plans, wrong answers, materials, ledger and teacher directions match. The lead looked for another display
with counts 6, 1 and 4 in unit 1 and found none, but did not make a full rule 4 check. The course gate had no new
failures. A new reader must solve all 13 D2 items on this sheet as one set. Number reuse still waits for the owner.
