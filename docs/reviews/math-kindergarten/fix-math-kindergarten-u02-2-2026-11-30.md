# Fixes 2: math-kindergarten, unit 2 (2026-11-30)

Fixes after answer-key-math-kindergarten-u02-recheck1-2026-11-30.md. That report is unchanged. This job clears nothing: a new reader must solve the items below.

**A second pass at the end of this file replaces this state line and any first-pass text that differs from it.**

**First-pass state:** X23, X24, X26, X36 and A44-F2 are fixed. **The four F2 left/right stems are not changed** because the approved words break a gate rule. The lead needs to choose (see "Left"). The gate exits 0.

## Changes

| Item | Old | New | Where |
|---|---|---|---|
| X23 | Day 24: "Intentional none requires the earlier finish tick and confirmation, not a guessed interpretation." | "Intentional none needs only the earlier finish tick; a blank unfinished page stays not yet seen." The item row is unchanged. | d024.md |
| X24 | Sample: "or complete count marks for both groups" | "or complete count marks for both groups, with the brushes marked as more". The stem is unchanged. The teacher then says, "Your paper must show which group has more.", in class and at home. | items.csv, d024.md, u02-2/teacher-key.md, s02.md, u02-2.md |
| X26 | Stem "Match the mugs to compare the groups." Answer "Seven unique links, no extra mug." B: "Calls longer column more because of spacing." | Stem "Ring the group with more. Ring both if they are the same." Answer "Both mug groups ringed." B: "Rings only the spread-out column." A ring around each group or one ring around both earns credit. Links and counting marks are optional and not scored. If the child was seen skipping or repeating a mug, the letter is K or L, not B. The picture is unchanged. | items.csv, wrongs.csv, exit-26.md, u02-3/teacher-key.md, d026.md, s02.md, u02-3.md |
| X36 | The ticket printed 6, 4 and 5 beside the towers. | Only those three numbers were removed. Directions now say to give three loose towers and three loose number cards, with the cards mixed and kept apart from the towers. The stem and answer are unchanged. | exit-36.md, items.csv (steps), materials.csv (tower-pieces note), d036.md, u02-5.md |
| A44-F2 | Answer and Shown sample ended "with heard counting reason." | Both now end "with heard counting reason; s02-Gm23 has more than five marks and s02-Ge23 has eight." | items.csv, u02-7/teacher-key.md, d044.md, s02.md, u02-2.md, u02-7.md |

- **X26 day page:** the observation note says to note which group or groups each child rings. It says not to ask for links, counting marks or a reason. The home directions match. Both Shape notes in u02-3.md, and the one in items.csv, describe the ring decision.
- **X26 goal map (s02.md):** the exit shape is "Rings the mug group with more, or both if the same, despite uneven spacing". The old practice shape was "Link matching picture groups, tell if spacing changed the count". The second half is close to the new exit, and the day doesn't practice it that way. It now says what the day does: "Check supplied links on equal fours, compare filled frames, repair drawings".
- **One more plan fix:** u02-3.md still gave F2's equal groups as "four equal to four". It now says "six equal to six", which matches the F2 key.
- **Versions:** X24, X26 and X36 are now 3, and A44-F2 is 4. X23's row did not change, so its version stays 2. Days 24, 26, 36 and 44 went from draft 1 to draft 2 (LESSON-DAY.md rule 8). I did not raise any exit page or key page version.

## Checked as one set

- **X23:** days 23 and 24, the key and the plan all require only the finish tick, with no confirmation question.
- **X24:** the child is now asked for both things the key needs, which group has more and why. Any valid method still counts.
- **X26:** ringing both groups is the only full-credit answer. B (ringing only the spread-out column) cannot earn it. A child can still guess, because there are only three choices. O26 is a separate case and is not scored with X26. D027 already returns X26 and repairs error B, so it did not change.
- **X36:** on the ticket and on tower-pieces.md, the towers stand in the order 6, 4, 5. The cards run 5, 6, 4 down the side, past a cut line, so no card lines up with its tower. The ticket has no numbers or other pairing cue, and its tower order is not the answer. **Materials check:** tower-pieces.md already had separate cards, but d036.md did not say to cut them loose or mix them. It does now, for class and home. One recording problem remains (see "Other faults").
- **A44-F2:** the day 23 papers are evidence for making a group with more and making one with the same number. The F2 papers and heard reason are evidence for comparing. Nothing is asked again, and nothing in this item is scored twice. Day 44's "Before class" now collects the day 23 papers.

## Day 26 practice and the X26 exit

**The practice does not have children do the exit's action.** None of it asks for a ring, and none asks for an open decision about unlinked groups with different spacing. In K26-1, children check links that are already drawn. C26m, C26f and C26e use frames, and each prompt names the relation (more, fewer or the same). G26m, G26f and G26e repair drawings. F26 and P26-1 repair a route and a missing dot.

**One weakness remains.** K26-1 and O26 both use equal groups with different spacing, and O26 comes shortly before the exit. Both cases have the same result as X26. A child could ring both groups by following that pattern, without comparing. These cases were there before this job, but they matter more now that X26 scores only the decision. I did not change them. Options:

1. Keep X26 as approved and accept this.
2. Make X26 unequal, with fewer mugs in the longer column. Children who judge by spread would choose the wrong group, and copying "both" would fail. This needs a new picture, key and reuse check. (My pick.)
3. Make O26 unequal. This changes an item that earlier readers passed, and K26-1 would still have the pattern.

Day 40's F2umore and F2esame also ask for rings. F2esame compares equal groups with different spacing, like X26. The objects, numbers and layout are different, so I did not count it as a reused case. The lead may want to check.

## Left

**s02-F2uleft, s02-F2uright, s02-F2eleft and s02-F2eright.** The approved words would give F2uleft and F2eleft the same stem, and F2uright and F2eright the same stem. plan.py check 3b fails each pair of items in a unit with the same stem. I read that code but did not test the change. I expect two new failing lines in the plan gate, and the same two in the lesson gate, because both already report this rule. FIX.md says to leave a fix that cannot meet every rule, and not to change content just to pass a gate. I did not change these items, matching-record-u.md or matching-record-e.md. They still say "upper" and "lower", **so the fault remains.** Options:

1. Use the approved words and accept the new failures. Other unit 2 items already share stems (M1, M2a, F2reason and F3reason), but those repeat one task for different groups of children. These two pairs are about different pictures.
2. Name the objects: "Write the left tab group's number." and "Write the right tab group's number."; "Write the left snail group's number." and "Write the right snail group's number." I have not checked these against the gate. This wording tells the child which picture to use, so it fixes the fault without sharing stems. It is not the approved wording, so the lead must choose it. (My pick.)
3. Have the lead change the rule for items that point to different pictures.

Whichever you choose, change the four rows and their versions, both matching records, and day 40's version. The day 40 teacher page gets the stems from the rows. Its home directions already say "left group" and "right group".

**X26's exit kind stays "produce".** UNIT-PLAN.md matches the kind to the goal verb but does not list "compare", and says an unlisted verb may take either kind. unitplan.py is stricter: it lists "compare" under produce, so "recognize" would fail the gate. The course has labeled marking exits both ways. Days 7 (rings a tray) and 121 (marks the larger build) are "produce"; days 30 and 40 (ring a numeral) are "recognize". I did not change this label, and passing the gate does not show it is right. If the lead thinks a ring choice is "recognize", the options are to change the script's list, change the goal verb, or accept one failing line.

## Other faults (not changed)

1. **X36's paper may not show the pairing the key scores.** The child "arranges and outlines". An outlined card is an empty square, so once the pieces are lifted, the paper does not show which number went with which tower. The teacher watches six children. The other children's papers, and the home paper, may not be enough to score the pairing or show error M. The outlines were like this before, so this job did not cause it, but the key now depends on the pairing. Options: tape or paste the pieces down (new materials and more time), or have an adult write each card's number in its outline before the pieces are moved (more time). **I'd settle this before the next read.**
2. **Absent on day 23:** day 44's list of missing papers does not include Gm23 or Ge23, and I don't know if its ten working minutes could also fit them. A child who missed day 23 stays "not yet seen" for that part of A44-F2. The lead should decide if that is acceptable.
3. A44-F2's Shape note says Gm23 and Ge23 are used "alongside the fewer exit" (X23). The approved answer does not include X23, so I did not add it. The lead may want to say if X23 counts.
4. The E25 entry in u02-3.md still says "one leaf". The exit now shows fish, so it should say "one fish".
5. In the last read of day-skeletons/d044.md, the A44-F2 text still said "equal fours". It is a generated file, so it needs a refresh.
6. Day 42 reads the F4 number prompts as circle, square, triangle. That is also the fewest-to-most order that F4order scores, so the reading order may hint at the answer. The block below keeps the order children hear, so the next reader gets the same hint. Options: keep it, or change the reading order on day 42 and give the reader the new order.

## For the next reader's prompt

Updated in the second pass. Paste only the block between the lines. It gives the teacher's directions, with no answers. The M1 cutting steps let a reader work out how many tabs are on the first tray, as a child could by counting them.

---

Read every stem aloud, exactly as printed, one at a time. Give no coaching.

**s02-X23.** Show exit-23.md. Point to the stamps, then the drawing space, and read the stem. The corner box is for the Finish tick taught earlier: a corner tick means finished. Ask nothing else.

**s02-X24.** Show exit-24.md and read the stem. Then say, "Your paper must show which group has more." Do not suggest a method.

**s02-X26.** Show exit-26.md. Read both sentences of the stem as one decision. Point to each column without counting. The child rings on the paper. Links and counting marks are optional. Do not ask for a reason.

**s02-X36.** Cut out the three towers and three number cards from tower-pieces.md. Mix the cards and keep them apart from the towers. Give the child all six loose pieces with exit-36.md. Read the stem. Then say, "Outline each tower. Copy its number beside it." The child arranges the pieces in the large box, outlines the towers and copies the card numbers. Cards are not outlined. How neatly a number is formed is not scored, and a readable reversed number is accepted. If needed, the child points to a card and an adult copies that number and records the help.

**s02-F2uleft, s02-F2uright, s02-F2eleft and s02-F2eright.** Use the day 40 student page. The same pictures are on matching-record-u.md and matching-record-e.md. For F2uleft, point to the left tab group and the box under it. For F2uright, point to the right tab group and its box. On Side 2, do the same with the snail groups for F2eleft and F2eright. Read each stem separately while pointing.

**s02-F4a, s02-F4-square, s02-F4-triangle, s02-F4-circle and s02-F4order.** Cut out the cards in shape-cards.md and mix them. Cut out only the three mat panels in category-record.md. Lay them out shuffled: square, triangle, circle. Read F4a. Then point only to each mat's blank number box and read its stem, in this order: F4-square, F4-triangle, F4-circle. Then read F4order. Show no sample sort. The child moves the cards and mats and writes the numbers. The teacher records the mat order before collecting the work.

**s02-M1a, M1b, M1c and M1d, days 34 to 39 (24 items; full ids are under s02-A44-M1).** For each child, use the four stems for that day, in order. Print conference-tabs.md twice and cut out every tab. Keep the two copies apart. Put the first copy on the first tray, then take three tabs off and set them aside. Put every tab from the second copy on a separate second tray. The four M1 stems use only the first tray. The second tray is for M2a.

- M1a: point to the tabs on the first tray and read the stem.
- M1b: leave the tabs where they are and read the stem.
- Before M1c, the teacher spreads out the tabs on the first tray. Then read the M1c stem.
- Before M1d, the teacher points to the tab at the opposite end from where the child began M1a. The child starts there. Read the M1d stem while pointing to that tab.

Quietly reset the tray for the next child.

**s02-F2reason-40, s02-F2reason-41 and s02-F2reason-42.** Nothing goes on a tray. Use the child's kept day 40 paper. Each time, point to the tab picture on Side 1 that has a number box under each group: first the left group, then the right. Do not point to the snails. Read the stem while pointing. The child answers aloud. There is no new paper task.

**All five s02-A44 items below.** These are teacher judgments of kept work. The child gets no new task, nothing goes on a tray, and the child writes nothing. The teacher lays out the child's original paper or notes, the feedback and any revision, and points to each part when judging it. Keep first work separate from work done with help. If a part was not collected or heard, mark it "not yet seen". Solve every item listed for a row before you judge that row.

**s02-A44-M1.** Scored items: s02-M1a-34, s02-M1b-34, s02-M1c-34, s02-M1d-34, s02-M1a-35, s02-M1b-35, s02-M1c-35, s02-M1d-35, s02-M1a-36, s02-M1b-36, s02-M1c-36, s02-M1d-36, s02-M1a-37, s02-M1b-37, s02-M1c-37, s02-M1d-37, s02-M1a-38, s02-M1b-38, s02-M1c-38, s02-M1d-38, s02-M1a-39, s02-M1b-39, s02-M1c-39, s02-M1d-39, s02-O20, s02-O31. Each child does the M1 items for only one day. Use the M1 directions above. For O20, show heard-20.md. For O31, show heard-31.md. For each, point to the picture and read its one stem. Ask once. Every child may mark the picture. Six children are heard that day, one at a time, and the teacher writes down their words. Use only words that were heard as evidence for the explanation part.

**s02-A44-M3.** Scored items: s02-M3-1, s02-M3-2, s02-M3-3, s02-M3-4, s02-M3-5, s02-M3-6, s02-M3-7, s02-M3-8, s02-M3-9, s02-M3-10, s02-M3-11. Show numeral-record-1.md and numeral-record-2.md, with no number cards or models in view. The teacher points to each numbered box and reads its stem. The child writes in that box. Judge the quantity and how the number is formed separately.

**s02-A44-F1.** Scored items: s02-F1a, s02-F1b, s02-F1c, s02-O37. Show one-more-record.md for F1. Point only to the frame and the loose tab. Read F1a, F1b and F1c in order, with a pause after each. The child marks the paper alone. For O37, show heard-37.md, point to the picture and read its one stem. Ask once. Every child may mark the picture. Six children are heard that day, one at a time, and the teacher writes down their words. To credit working without recounting, the teacher must have seen the child's strategy or recorded the child's O37 words.

**s02-A44-F2.** Scored items: s02-F2um, s02-F2uleft, s02-F2uright, s02-F2umore, s02-F2ufewer, s02-F2em, s02-F2eleft, s02-F2eright, s02-F2esame, s02-F2reason-40, s02-F2reason-41, s02-F2reason-42, s02-Gm23, s02-Ge23. s02-X23 does not count here. Each child gives only one of the three F2reason answers. On day 40 Side 1, point to the tab picture with number boxes for F2um, then use the left and right directions above. For F2umore and F2ufewer, point to the separate row of tabs under each stem. On Side 2, point to the snail picture for F2em, then use the left and right directions above. Point to both snail groups for F2esame. Read each stem separately. Use the F2reason directions above. For Gm23 and Ge23, use comparison-checks.md (day 23, Side 2). Point to the pictures above each blank panel and read that stem. The child draws in the blank panel. If the child missed day 23, that part stays "not yet seen".

**s02-A44-F4.** Scored items: s02-F4a, s02-F4-square, s02-F4-triangle, s02-F4-circle, s02-F4order. Use the F4 directions above. Judge the grouping, counts and order separately. Keep the day 42 work separate from the day 43 revision done with help. Do not use day 41 practice.

---

## For the lead

1. Choose the F2 stems. Decide on X36's record, X26's exit kind, and the options under "Day 26 practice and the X26 exit".
2. **Ledger (math-kindergarten):** these rows describe the old items. Match each one on its full current text.
   - u02-3, day 26, "E26 two offset seven-mug columns": change the last part of the note, "seven unique links, none left over", to "both groups ringed; links optional". "Seven matches, no extras, same despite different spread" still describes the picture.
   - u02-3, no day, same entry: change the quoted stem to "Ring the group with more. Ring both if they are the same." Change "seven unique links, no extra mug" to "both mug groups ringed, seven in each; links and counting marks are optional".
   - u02-2, no day, "E24 six paint pots and nine brushes": after the quoted stem, add: Then say, "Your paper must show which group has more."
   - u02-2, day 24, same entry: change "complete count marks for both groups or another valid reason" to "complete count marks for both groups, with the brushes marked as more, or another valid reason".
   - u02-5, no day, "E36 scrambled four-five-six tower order": change "labels 4, 5, 6, blank order box" to "separate loose number cards 4, 5 and 6 in mixed order, blank order box, no numbers printed on the ticket".
   - Then run `ledger.py check math`.
3. Refresh the generated skeletons for the changed rows and plans: section-skeletons u02-2, u02-3, u02-5 and u02-7, and day skeletons d024, d026, d036 and d044. Others that quote these rows, such as d025, d027 and d037, may also need it. I did not edit any.
4. No files need to be deleted or archived.

## Ids a new reader must solve

- **Changed or corrected here (5):** s02-X23 (its scoring conflict is fixed, but its task is unchanged), s02-X24, s02-X26, s02-X36, s02-A44-F2.
- **After the lead chooses their stems (4):** s02-F2uleft, s02-F2uright, s02-F2eleft, s02-F2eright. A44-F2 scores these, so settle them before its new read.
- **Still unsolved from recheck 1 (31, besides A44-F2):**
  - s02-M1a-34, s02-M1b-34, s02-M1c-34, s02-M1d-34, s02-M1a-35, s02-M1b-35, s02-M1c-35, s02-M1d-35, s02-M1a-36, s02-M1b-36, s02-M1c-36, s02-M1d-36, s02-M1a-37, s02-M1b-37, s02-M1c-37, s02-M1d-37, s02-M1a-38, s02-M1b-38, s02-M1c-38, s02-M1d-38, s02-M1a-39, s02-M1b-39, s02-M1c-39, s02-M1d-39
  - s02-F2reason-40, s02-F2reason-41, s02-F2reason-42
  - s02-A44-M1, s02-A44-M3, s02-A44-F1, s02-A44-F4
- **Scored items the last packet left out:** s02-O20, s02-O31, s02-O37, s02-Gm23, s02-Ge23 and the M3 and F4 items listed above. The reader needs their pages to judge the A44 rows. I did not check their read status. Except for the four F2 stems, no listed scored item changed.

## Gate

- **Before any edit:** exit 0, with 280 known failing lines. The gate saved this baseline itself, at commit 577a271e9.
- **After the last course, plan and data edit:** exit 0, with the same 280 lines, no new failures and nine new notes. Eight are page word counts and one is the s02.md word count. During the job, HEAD moved to d9bb140d9 through someone else's commit. The gate says lines committed since the baseline count as new, and it found no new failures.
- **Word counts:** day 26's student page has 59 words (cap 60). It did not change in this job. The day 26 ticket has 19 counted words. I added teacher wording only to teacher pages, home directions, keys, plans and data.
- Output: `_scratch/l87/tmp/math-kindergarten-fix-u02/gate-before.txt` and `gate-after.txt`. I wrote this report after the last run, so the gate has not checked it.

## Not checked

- I viewed page images from the new X26 and X36 ticket PDFs. X26 has seven mugs in each column. X36 has three towers and the box, with no numbers. I checked tower-pieces.md in its code, not as a page image. I did not render the other changed pages.
- I did not print anything, cut out pieces, or try ringing the mugs by hand. No child or teacher has used the new wording.
- I did not test any option for the F2 stems, X26 or X36.
- For X26, I searched the math ledger for "mug" and "ring", limited to courses before kindergarten. It printed kindergarten rows too, and I saw only the start of its output. I also read the day 26 rows, and the other unit 2 stems that use "ring", "same", "more" or "fewer". I did not look at every unit 2 picture.
- I did not run `ledger.py check`, the read tool or the pre-commit checks.

## Rules

- **Broken: FIX.md says never to run git.** I ran `git status --short` and `git log --oneline` in the same step that opened FIX.md, before I had read that rule. Both only read. I ran no git commands after that. I also listed files and folders in that step.
- **Broken: AGENTS.md comes first.** I read FIX.md and the report before it, and started the first gate run in the same step that opened it. I had made no course edits by then.
- Some commands began with `cd /s/CurioClass`, then ran standard tools such as `grep`, `sed`, `cp` and `find`. Once I imported a PDF library (fitz) to make the two page images. I also read gate scripts and other course plans, but did not change them.
- I used a new helper folder, `_scratch/l87/tmp/math-kindergarten-fix-u02/`. It holds the edit script, the gate output, two page images, and copies made before any edits of the five page folders I backed up (u02-2, u02-3, u02-5, u02-6 and u02-7) and all this course's plans and data. A name search showed the older folder `math-kindergarten-fix-u2`. I did not open it.
- All changes to items.csv, wrongs.csv and materials.csv went through `rows.py`. I did not start any agents, run keyread.py, store a baseline by hand or delete any files.

# Second pass (lead decisions, 2026-11-30)

This section replaces the first pass wherever they differ, including its state line, "Left" list, options, ledger changes, ids and gate results. The reader block above is now the current one. It is also saved as `_scratch/keyread/directions-math-kindergarten-u02.md`. All six decisions are done.

## Second pass: changes

1. **F2 left/right stems.** "Upper left", "upper right", "lower left" and "lower right" are now "Write the left tab group's number.", "Write the right tab group's number.", "Write the left snail group's number." and "Write the right snail group's number." I changed the four rows and both matching records. Day 40's home directions used "Write how many in the left group." and the same line for the right group. They now use the new stems, and change "tab" to "snail" for the snails. Day 40 also said "Reuse those prompts for the second picture; read each separately." That is no longer true, so it now says "Read each prompt separately." On the printed records and day 40 student page, the tab and snail groups are on the left and right, with a box below each. Versions: F2uleft and F2uright 3; F2eleft and F2eright 4; day 40 draft 2.
2. **X26.** It had seven and seven. It now has **nine spread-out mugs on the left and ten close-together mugs on the right**. The spread-out column is longer.
   - **Answer:** "Both mug groups ringed." is now "Only the close-together column ringed." The rule about one or two rings is gone. B is unchanged ("Rings only the spread-out column."), so its wrongs row did not need an edit. The K/L note stays.
   - **Ringing both:** "Ringing both is not yet seen and gets no letter by itself." The paper does not show why a child ringed both, so no letter fits.
   - **Alt text:** "Two columns of mugs: the left column is spread out, the right column is close together". It gives no counts.
   - **Plans:** the row, key, u02-3.md (E26 and both Shape notes) and s02.md (goal map and exit table) match. The Shape notes now say "Decides which unseen mug column has more when the longer column has one fewer" and "nine/ten comparison".
   - **Days:** day 26 already fits one or both rings, so only its version changed (draft 3). Day 27's repair uses equal fours to show that wider does not mean more. That still fits B, and other needs are queued, so day 27 is unchanged. X26 is version 4. Its stem, the "produce" label, O26 and K26-1 are unchanged.
3. **X36.** Children now **copy each card's number**. They have learned to write 0 to 10, and they write missing numbers earlier on day 36. Having an adult write them does not fit: that is ninety numbers for thirty children, and the teacher is observing for 4.5 of the 8 minutes. Copying replaces outlining the cards in the same two minutes. I judged that it fits, but have not timed it.
   - **Directions:** the stem is unchanged and still asks only for the order. In class and at home, the adult then says, "Outline each tower. Copy its number beside it." In class, cards are not outlined.
   - **Scoring:** the answer, samples, error M and code are unchanged. The score is still the pairing and order. How a number is formed is not scored, and a readable reversed number counts. If a number can't be read, its pairing is not yet seen, not M. If needed, an adult copies the number the child points to and records the help.
   - **Where:** the row steps, d036.md (class and home), the key and u02-5.md changed. The ticket, tower-pieces.md and its materials note already match. X36 is version 4, and day 36 is draft 3.
4. **A44-F2.** Day 44 says, "If day 23 was missed, Gm23/Ge23 stays not yet seen." No makeup minutes were added. The Shape note's "alongside the fewer exit" is gone. It now says "s02-X23 does not count here" and gives the day 23 rule. u02-2.md also says X23 does not count toward A44-F2. The answer and samples are unchanged. A44-F2 is version 5, and day 44 is draft 3.
5. **F4.** The number stems are now read square, triangle, circle (four, six, two). That is neither fewest to most nor most to fewest, and it matches the mats' shuffled start. I changed day 42 (class and home), category-record.md, the plan wording in s02.md and u02-7.md, and `n`, the order the items are asked in. `n` is now square 4, triangle 5 and circle 6. Ids, stems, answers and item versions are unchanged, because no task, answer, step or sample changed. Day 42 is draft 2. The private teacher key keeps its old order.
6. **E25.** u02-3.md now says "one fish", not "one leaf".

## Second pass: choosing nine and ten

Day 26 stays within ten. Its drawing repairs model 5/6 and 5/4. X22 uses 6/7, O36 uses 7/8 and K36-2 compares 8/9. I also found no 3/4 comparison, but many children can see that difference at a glance, so it would not test spacing well.

In the unit 2 rows and plans I searched, no task compares two groups of nine and ten. **The numbers do appear together elsewhere.** Day 36 has an ordered 8/9/10 tower row. F1 adds a tenth tab to nine. P30-6 and P32-8 correct a nine-square drawing for the numeral 10. These are different tasks, so I treated them as reused numbers, not repeated cases. If the lead counts them as repeats, 3/4 is the other choice. The X29 samples allow four flowers beside its three.

## Second pass: checked as one set

- **X26:** copying the "same" result from O26 or K26-1 no longer earns credit, and neither does choosing the longer column. A child can still guess. The ten close mugs are small, with a narrow gap, but the page image shows each one clearly. **Limit:** a child who mixes up "more" and "fewer" could also ring the spread-out column. The paper alone can't separate that from B.
- **X36:** the directions now ask for the pairing the key scores. The ticket still has no numbers. A child could still order the towers by height and the cards by number without counting. That was true before.
- **F2 and A44-F2:** each stem matches one group and one box. The scored items and answers agree, and X23 is not included.
- **F4 and A44-F4:** the reading order, record, mats and reader block agree.

## Second pass: left for the lead

- **Day 42's student page prints only the circle number stem**, as it did before. Square is now read first, so the page does not match the first number prompt. Adding the other two stems would take it from 54 words past the 60-word cap. Printing only the square stem would leave the circle item off the student page, and I expect that to be a new failing line (not tested). One option is for the lead to approve removing all three from the student page, because the teacher reads them. That also needs a gate decision. The order on this page does not give away the answer.
- **Ledger, which replaces the first pass's E26 and E36 changes:**
  - **E26, u02-3, day 26 and no-day rows:** rename the case "E26 nine spread-out and ten close-together mugs". Replace the sevens, links and "same" notes with: nine on the left, ten on the right; only the close-together column ringed; links optional. In the no-day row, also use the current stem.
  - **E36, u02-5, no-day row:** make the first pass's card change. After the stem, add: Then say, "Outline each tower. Copy its number beside it." Replace "outlined on paper" with "each number copied beside its outlined tower".
  - **F4, u02-7, no-day row ("F4 fresh circle-square-triangle categories"):** add the reading order: square, triangle, circle. Keep the answer order.
  - The first pass's two E24 changes still apply. Then run `ledger.py check math`.
- **Refresh the generated skeletons.** My search for some of the changed ids found section skeletons u02-3, u02-5, u02-6 and u02-7, and day skeletons d026, d027, d036, d037, d040, d042, d043 and d044. Also refresh u02-2, d024 and d025, as listed in the first pass.
- No files need to be deleted or archived.

## Second pass: ids a new reader must solve (45)

- **Changed or corrected in either pass (14):** s02-X23, s02-X24, s02-X26, s02-X36, s02-F2uleft, s02-F2uright, s02-F2eleft, s02-F2eright, s02-A44-F2, s02-F4a, s02-F4-square, s02-F4-triangle, s02-F4-circle, s02-F4order. The five F4 items are here because their page and reading order changed.
- **Still unsolved from recheck 1 (31):** s02-M1a-34, s02-M1b-34, s02-M1c-34, s02-M1d-34, s02-M1a-35, s02-M1b-35, s02-M1c-35, s02-M1d-35, s02-M1a-36, s02-M1b-36, s02-M1c-36, s02-M1d-36, s02-M1a-37, s02-M1b-37, s02-M1c-37, s02-M1d-37, s02-M1a-38, s02-M1b-38, s02-M1c-38, s02-M1d-38, s02-M1a-39, s02-M1b-39, s02-M1c-39, s02-M1d-39, s02-F2reason-40, s02-F2reason-41, s02-F2reason-42, s02-A44-M1, s02-A44-M3, s02-A44-F1, s02-A44-F4.
- The reader also needs the pages for every other scored item in the block. Those items are not in this count.

## Second pass: gate

- **Before the second pass:** exit 0, with 0 new failures and 9 new notes against the saved baseline.
- **First run after the edits:** exit 1, with two new failures, both mine. Day 40's home directions had 173 words (cap 170), and day 44's teacher page had 503 (cap 500). I shortened only sentences I had added. They now have 166 and 500 words, and no rule was dropped. This run's output file was overwritten by the next run.
- **After the last course, plan and data edit:** exit 0, with the same total of 280 failing lines, 0 new failures and 12 new notes. The baseline is still from 577a271e9. HEAD is now 2978b112b, from commits I did not make.
- Student words: day 26 has 59, day 36 has 27, day 40 has 59, day 42 has 54 and day 44 has 45. Output: `gate2-before.txt` and `gate2-after.txt` in the helper folder. This report and the reader file were finished after the last run. They are not course files.

## Second pass: not checked

- I viewed page images of the X26 ticket, both matching records, category-record.md and the day 40 and 42 student pages. In this pass I did not view the X36 ticket, the keys, or the teacher and home pages as images.
- I did not print or cut anything, or test ringing, copying, timing or the space beside the towers. No child, teacher or new reader has used this work.
- The search for pairs covered rows and plan text. I did not count every unit 2 picture. The ledger searches for "mug" and "spread" printed only kindergarten rows in the part I saw (the first 40 lines).
- I did not run `ledger.py check`, the read tool or the pre-commit checks.

## Second pass: rules

- **My mistake:** I ran `plan.py tables --help` to read its help, but that command rewrites generated tables. It reported "0 file(s) changed". I used no other `plan.py` command except its general help.
- Two long commands failed on shell quoting errors before they ran, so they changed nothing. I saved their contents as files instead. The edit script had a dry run before it wrote anything.
- All CSV changes went through `rows.py`. I used no git in this pass, started no agents, never used `--baseline` and did not run keyread.py. I listed the file names in `_scratch/keyread/`. The only file I wrote there is the reader file the lead asked for.
- To view the day 40 and 42 pages, I read the copies the gate had printed in the Windows temp folder. The helper folder also has `orig2/`, with copies of the files I edited, made before this pass.

## Lead check (November 30, 2026)

Accepted. I compared the changed item rows with the version before this job and read the directions. The directions
give no answers.

- **X26 keeps nine and ten.** No other task compares two groups of nine and ten. The numbers themselves appear
  elsewhere, and number reuse waits for the owner.
- **Day 42's student page prints only the circle stem.** Left as it is. The teacher reads every stem aloud, and the page
  does not give the answer away. It stays open.
- The ledger, the section and day skeletons and the Day list are updated.
- **Next reader:** the 45 ids listed above, s02-F2umore, s02-Gm23 and s02-Ge23, and any other unread item.
- Still open: classroom timing, printing and cutting.
