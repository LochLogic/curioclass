STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 118-120

I read all three days in order, including their headers, home versions, student pages, referenced pieces and item records. Each regular lesson runs the people-skill engine in substance and provides an individual exit. Day 118 has one FIRM discrepancy between its declared print count and the materials each child receives. Days 119 and 120 pass individually.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d118.md:10,18,22 | FIRM | content | The header declares two new printed items per child. The print instructions require a double-sided chart/private page, a printed bridge slip and a freshly copied loose-shapes set for every child. `materials.csv:550` makes that third set on day 118, per student. That is three new items against the two-item ceiling in `voice.txt:7`. | Keep the double-sided sheet and the individual bridge slip. Prepare the neutral movable shapes from unprinted scrap, using `shapes.md` as the teacher's pattern, with blank pieces children can assign meanings to. State this in Print and the materials note. Preserve the private alternative and the same exit. |
| d118.md:45-49 | SOFT | engine | The teacher checks everyone's choice of row or helper, but the page does not identify the two response cards each child uses. The tower and try sets are supplied per pair. The individual loose shapes could support this check. | Designate a rectangular piece for the row and a person piece for the helper. Have every child raise one simultaneously. Scan and restack as written. |
| d119.md:22,69-71 | SOFT | handoff | The returned Pip slip has a generated name line and the folders are numbered, but the regular path never says to put the matching number on the slip before collection. The once-weekly plan explicitly does this. The exit already spends 30 + 120 + 30 = 180 seconds. | Number each Pip slip while filling the numbered folders before class. Keep the full drawing and collection intervals. |
| d120.md:22,37 | SOFT | handoff | The outgoing instructions correctly reserve at most four quick rechecks for day 121. The receiving page, `u12-2/d121.md:37`, permits six. Six at ten seconds plus the promised 20 seconds to open require 80 seconds in the first 60. The remaining one-minute replay and three-minute retrieval fill the rest of the five minutes. | Keep day 120's four-recheck limit and 20-second opening. In the receiving section, change six to four on `d121.md:37` and `u12-2.md:61`. Retain day 120's extra-look provision. This is a receiving-page discrepancy outside the assigned days. |

Counts: 1 FIRM, 3 SOFT

- Day 118: 1 FIRM, 1 SOFT.
- Day 119: 0 FIRM, 1 SOFT.
- Day 120: 0 FIRM, 1 SOFT, concerning the receiving page.

Data fixes for the lead: In `materials.csv:550`, retain the material, days, storage, per-student allocation and scoring flag. Change the note to “courses/social-and-emotional-learning-grades-k-to-2/u12-1/shapes.md Teacher pattern. Stack-cut neutral shapes from unprinted scrap before class. Include a rectangle, a person shape and blanks per child. Children may assign any meaning or draw their own. Reset after each turn.” Keep `new_print: 2` after that correction.

For the layer above: The section's shortened partner-turn allocations and home disclosure instructions require the changes in the section report. The receiving day should honor the existing four-recheck handback. No change to the skill goals, assessed items or unit plan is needed.

Checked / not checked:

- **Day 118.** I1 retrieves Bo's first move and helper at lines 35-39. I2 checks every card at lines 45-49. I3 gives three minutes of stroke and interest work, with a one-minute fan group at lines 63-67. I4 gives everyone the bridge exit at lines 69-71 and sends missing actions or help to day 119 at line 99. The day 117 absence provision is carried in Print.
- **Day 119.** I1 retrieves Ren's start and helper before the feedback reveal at lines 37-41. I2 checks the support under the cup at lines 45-49. I3 gives three one-minute rounds with the bridge group at lines 61-65. I4 collects every chart at lines 67-71 and sends the return to day 120 at line 97.
- **Day 120.** I1 returns the chart and retrieves Kit's choice at lines 37-41. I2 checks each first move and retries misses at lines 45-49. I3 gives three minutes of private work with the chart group at lines 61-63. I4 gives everyone the bag exit at lines 65-69 and names day 121 at line 95.
- **Regular and shortened timing.** Day 118 totals 4 + 4 + 4 + 2 + 3 + 3 = 20 minutes. Day 119 totals 5 + 3 + 4 + 2 + 3 + 3 = 20. Day 120 totals 5 + 2 + 4 + 2 + 3 + 4 = 20. Dropping each named two-minute repeat leaves 18 minutes and preserves the opening, individual work and exit. The regular omission path on day 118 totals 10 + 2 + 2 + 3 + 3 = 20.
- **One adult.** Day 118's exit uses 20 + 120 + 5 × 7 + 5 = 180 seconds, with 25 × 7 = 175 seconds for later first looks. Day 119's chart marking takes 30 × 20 = 600 seconds. Day 120's exit uses 120 + 115 + 5 = 240 seconds, with 16 × 7 = 112 seconds inside the 115-second interval and 14 × 7 = 98 seconds afterward. Unclear answers and additional rechecks have separate work-time provisions. These are paper calculations, not measured classroom times.
- **s12-X118.** Two workable actions in order and a helper are taught at `d118.md:45-57`. Checked the fan, tower, goal card, student frames, loose shapes, home prompts and `viewx118.md:7-13`. None supplies the cloth-bridge repair.
- **s12-X119.** Recording an attempt is taught at `d118.md:51,65`. Giving and trying actionable advice is taught at `d119.md:55-65`. Checked the live suggestions, chart, student frames, home prompts and `viewx119.md:7-13`. Pip's observed attempt is the stimulus. The child still supplies advice for the open letter.
- **s12-X120.** The ordered plan and helper are taught at `d118.md:45-57`, rehearsed at `d119.md:41-53` and transferred to the photo at `d120.md:45-55`. Checked the picture cards, loose symbols, private-page directions, home prompts and `viewx120.md:7-11`. No bag repair is supplied.
- Checked the item stems, wrong-answer letters, step criteria, chart privacy, physical materials, adult-only disclosure response, and absence and feedback routes. All three pages direct the adult to read or sign the text. Student frames count 26, 26 and 29 words respectively. The current Kit 21 teacher-prose ceiling is 480 words, which all three meet.
- Both required day-shape reports returned no finding for days 118-120. The course frame and Kit 21 checks reported zero failures. The full filtered lesson check stopped for lack of a writable temporary directory. The non-rendering `lesson_course.py` check reported zero failures, with informational notes on days 118 and 120. Printed fit remains unverified.
- No files changed. No independent blind key read, rendered-art review or classroom trial was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:118": {"courses/social-and-emotional-learning-grades-k-to-2/u12-1/d118.md": "18716d4189f46ac2"}, "day:social-and-emotional-learning-grades-k-to-2:119": {"courses/social-and-emotional-learning-grades-k-to-2/u12-1/d119.md": "453e5ce8fd196225"}, "day:social-and-emotional-learning-grades-k-to-2:120": {"courses/social-and-emotional-learning-grades-k-to-2/u12-1/d120.md": "45d03c6bc1b35089"}} -->
