# Cold key read: math-grade-1 unit 1, recheck 5 (2026-11-30)

Run: math-grade-1-u01-20261130-6. This run read 9 named items, not the full unit. All 9 were solved cold.
I had not worked on any part of this unit. I fixed nothing.

Result: 4 items have a real fault: s01-X13b, s01-X15c, s01-D2r-more and s01-D2r-fewer. No fault found in the other 5:
s01-X13a, s01-X15a, s01-D2a, s01-D2q-more and s01-D2q-fewer. Every number in the keys matches my cold answers.

## Exposure
None. Before reveal I opened these project files:
- docs/pipeline/briefs/key-read.md, and the run's packet.md and answers.csv
- with `view`: u01-4/cloud-check.md (linked to all five D2 items), u01-3/exit-13.md (X13a, X13b),
  u01-4/exit-15.md (X15a, X15c) and u01-4/exit-box-15.md (X15c)
- with `view --for none`, only to look: u01-3/question-frames.md and the first part of u01-4/survey-slips.md

The packet also held the directions file. CLAUDE.md and the memory index loaded without my opening them. Neither
showed an answer.

I drew all four pages before solving and counted every picture by eye. The D2 picture stopped after the spiral question,
so the more and fewer boxes were read as page text before reveal and drawn only after it. They match.

## Faults
### 1. s01-D2r-more and s01-D2r-fewer: the key needs more than the child is asked to show
- **What is wrong:** Kites are 6 and spirals are 3, so the difference (3) is also the spiral count. The key says a bare 3
  is not enough for that pair. The child must show matches, steps or both group counts. The page only says
  "Mark your count to answer your more question" (or "fewer"). No teacher direction I found asks for more. A child can
  work out 3 correctly, write it and lose credit for work nobody asked for. A bare 4 or 1 does earn credit for the other
  pairs. The key also does not say if three plain marks are a bare 3 or three unmatched marks.
- **The key is right to want more evidence.** Counting only the spirals also gives 3. Just accepting a bare 3 would
  bring that problem back. In s01-X14b the key also turns down a bare 3, but its prompt says "Match or count to show".
- **Suggested change, in both the data and the page:**
  - s01-D2r-more: "Match or count to show the answer to your more question."
  - s01-D2r-fewer: "Match or count to show the answer to your fewer question."
  - In both keys, after the sentence about a bare 3, add: "Three plain marks with no match, steps or group counts are
    also a bare 3." Then update the key page.
- **Other choice:** change one puff to a spiral, making kites 6, puffs 1, spirals 4. The total stays 11, and the
  differences become 5, 2 and 3. No difference then matches a count in its own pair. This also changes D2a,
  D2r-puffs, D2r-spirals and all the keys that use these counts. The general rule must still cover display mistakes,
  which can make a new match, so new prompts are still the better fix.
- **Stage:** data (item words and key), copied to the page.

### 2. s01-X15c: the key can mark a right answer from the child's own display as error B
- **What is wrong:** The key accepts the right difference for the child's own X15a display. If the spiky animal is also
  put with the finned animals (listed error D), that display has winged 8 and finned 4. The right difference is 4. Four
  steps back are 7, 6, 5, 4, so the stopping word is also 4. The wrong-answer row gives B for "the child's own stopping
  word after steps back". The key's only exception is "when the last word is 5". So the same work earns credit and B.
  Moving the spiky animal to finned, or putting a winged animal in both groups, also gives winged 8 and finned 4.
- **Same display, second problem:** a bare 4 counts as "shown in any accepted way", but it is also the finned count. A
  child who only counts finned animals earns credit. The D2 key guards against this, but this key does not. The prompt
  does not ask for a method here either, so the D2 guard cannot just be copied over.
- **Suggested change:**
  - Replace "Do not use B when the last word is 5" with "Do not use B when that word is the right difference for the
    counts the child used." Add the same exception to the B row about steps back.
  - Change the prompt to "Match or count to show how many more winged than finned." Add to the key: "A bare answer is
    not enough when it is the same as one of the two group counts the child used. This also covers plain marks with no
    match, steps or group counts." A bare 5 for the correct counts can still be accepted.
  - Change the data, the Exit box page and the key page.
- **Stage:** data (key, wrong-answer row and item words), copied to the pages.

### 3. s01-X13b: one joined-group question gives credit for a group count
- **What is wrong:** The key says the right difference still counts if the question joins groups. For hopping and
  building together (12) compared with drawing (6), the difference is 6. That is also the drawing count. The key gives
  credit for the right difference, but it has no rule for a bare 6. A child who only counts drawing can earn credit.
  This is rare, and X13a already catches the joining mistake, but the key does allow it. I found no match like this for
  any two single groups or any other joined question.
- **Suggested change:** Change the prompt to "Match or count to show your answer." After the joined-group sentence,
  add: "If that difference is the same as one of the counts compared, a bare answer is not enough. Plain marks with no
  match, steps or group counts are also a bare answer." Change the data, exit 13 and the key page. All bare answers for
  two single groups still count.
- **Stage:** data (item words and key), copied to the pages.

## Checks of each set
- **X13a and X13b:** The counts are hopping 7, drawing 6 and building 5. I checked all three pairs, both directions,
  matching, counting up, both ways of counting back, finding both counts, whole-group answers, yes/no or "which group"
  questions, and joined groups. A question mistake is scored only in X13a. The only fault is fault 3.
- **X15a and X15c:** The counts are winged 8, finned 3 and spiky 1. Both pages show the same 12 animals. I checked
  X15c with the right counts and with every display that leaves out, moves or double-counts one animal. Only winged 8
  with finned 4 causes fault 2. A display mistake is scored only in X15a.
- **All five D2 items:** The counts are kites 6, puffs 2 and spirals 3. I checked every pair in both directions, every
  joined-group question, the same counting methods and the key's rules for display mistakes. I did not work through
  every possible D2 display mistake. Display and question mistakes are each scored once. Among the correct counts, only
  kites and spirals have a difference that matches a group count. The same pair may be used for both questions. Nothing
  on the page says otherwise.
- **Slips:** The materials list shows that the D2 slips are the pictures printed on cloud-check.md.
- **Standard, goal and words:** All nine items fit their day goals and 1.MD.C.4. The words and lengths are fine for
  prompts read aloud. I saw one student form of each item. D2r-fewer is listed under "interpret" and D2r-more under
  "answer-compare". Both parts fit the standard, so I do not count this as a fault.
- **Key pages:** The keys I checked match the reveal. Reveal listed no held-back pages.

## My own errors, unsolved items and limits
- Unsolved: none. I found no wrong number in my locked answers, and I did not change them after reveal.
- **Missed before reveal:** Before reveal I noted the kites and spirals match. I did not work out the joined-group
  match in X13b or the winged 8, finned 4 display in X15c. I found both after reveal.
- In X15c, counting only the bottom row of winged animals also gives 5, as does counting only the tally bundle. These
  are chance part-counts, not listed errors, so I did not call them faults.
- After reveal I opened AGENTS.md, both unit openers (u01-3, u01-4), key-exits.md for both sections, and
  key-assessment.md. I also opened the plan rows for days 13, 15 and 16, the items.csv rows for these three days, and
  matching lines in u01-1/record.md, parts.csv, errors.csv and materials.csv. I listed only the course folder, three of
  its unit 1 section folders (u01-1, u01-3, u01-4) and its plan folder. The errors.csv and materials.csv output also
  showed some lines from later units, which I did not use. I also ran homes.py on key-assessment.md to check its kind.
- **Not checked:** other items in the unit; number, story or picture reuse; source rows; whether earlier pages show a
  held case (step 6 is for full reads); real class work; and how the pages fit on printed paper. I made a PDF of the D2
  page but did not look at it. I looked for separate day pages only in u01-3 and u01-4 and found none, so "no teacher
  direction" means none in the directions file, openers, day rows, keys, materials rows or matching record lines I read.
- I know of no broken brief rule. Two shell commands (one to save the answers, one to save this report) failed to parse
  before they ran. I then used the file tool instead. One script saved all nine answers. I checked that all were filled
  in, and only then ran reveal.

## Open for the unit
- Number reuse between checks waits for the owner's rule 4 decision. I marked no item bad for reusing numbers.

## Lead check (November 30, 2026)

The lead agrees with all three faults, which affect four items, and chose new prompts over changing a picture. X13b,
X15c and both D2r items now ask the child to "Match or count to show" the answer. Plain marks with no match, steps or
group counts are a bare answer. A bare answer is not enough for X13b's joined-question case when it equals one of the
compared counts. The same is true in X15c when it equals one of the two group counts, and for kites and spirals in D2.
A bare 5 still counts for the pictured slips in X15c. Error B does not apply when the stopping word is the right
difference for the child's counts; the wrongs row now says so too. The section plans match, and nothing in s01.md
conflicts. The course gate had no new failures. A new reader must solve the changed items, together with the linked
items in their sets. Number reuse between checks still waits for the owner.
