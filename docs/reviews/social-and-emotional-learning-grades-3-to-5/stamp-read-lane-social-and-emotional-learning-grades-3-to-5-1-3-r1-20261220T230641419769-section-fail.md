STATUS: FAIL
Line: section social-and-emotional-learning-grades-3-to-5 1.3

I read the complete section plan and its sole piece, `opener.md`, against the unit plan, applicable course rules, progression, day records, ledger and day engines. Two FIRM findings remain. Day 7 leaves the required comparison of classmates to the teacher, and the day 9 feedback strip supplies a possible answer before students independently weigh the recess choice. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/social-and-emotional-learning-grades-3-to-5/u01-3/opener.md:36` and `u01-3.md:83,89` | FIRM | key | The preprinted direction “Name who else might wait” supplies a consequence of going outside. The meeting sample in `s01.md:83` explicitly gives the indoor partner waiting to finish. Every student can see that consequence before producing the independent four-cell response. | Replace the printed direction with “Add a result for someone else.” Replace “Name who waits” in field 7 with “Tell what could happen to another person.” Keep the four cells, independent choice, individual feedback and revision schedule. |
| `docs/courses/social-and-emotional-learning-grades-3-to-5/u01-3.md:61-63` | FIRM | lost | The teacher identifies what the first messenger did. Students identify the next step for the second messenger and then switch to ropes. No student has to compare the two messengers. `s01.md:103` requires comparing two characters, and `data/progressions/sel.csv:126` explicitly assigns that comparison to the student. | In Together, retain the fingers check, then have every student mark which messenger considered the delay and sketch or write one difference in the results. Scan the responses and replay a missed contrast. Reserve the last minute of the existing three minutes for this simultaneous comparison. |
| `u01-3.md:64,74` | SOFT | other | The solo team-sign and class-news cases are absent from the planned section ledger, although the other practice cases are recorded. A later writer cannot reliably discover these uses. | Add the two planned case rows listed below through the ledger script. |
| `u01-3.md:83` | SOFT | content | The instruction to print the complete recess case gives no sentence-splitting direction. The case in `s01.md:83` contains a 21-word sentence, above the course's 15-word student limit. | Print “A player can finish an indoor game with a partner. Or the player can go outside to play with a classmate who is alone.” Keep both choices and all four required effects. |
| `u01-3.md:31` | SOFT | key | E9's wording can sound as though each person needs both a gain and a cost. The key correctly accepts one gain and one cost that together cover both parties. | Ask “Which spot should Ada pick? In one sentence, show one gain and one cost. Include Ada and the readers.” Keep both acceptable choices and the existing look-fors. |

Counts: 2 FIRM, 3 SOFT.

**Data fixes for the lead:** Add these two `ledger.csv` rows through `scripts/ledger.py`. No change to `days.csv`.

```csv
course,where,day,kind,entry,note,stage,student_word
social-and-emotional-learning-grades-3-to-5,u01-3,,case,team sign,Draw alone or share the drawing with teammates.,planned,
social-and-emotional-learning-grades-3-to-5,u01-3,,case,class news,Read now or wait for late listeners.,planned,
```

**For the layer above:** In `s01.md:81-82`, change the opening of the unseen Sol cue to “At the crowded art table, a folder bends Sol's picture.” The quoted scene currently omits the crowding that the tool-fit criterion assumes. Include the same setting detail in the unseen card so the no-copy reading and printed performance give students the same information. Retain the existing performance and comparison requirements.

**For the layers below:** None. No day files were present in the section folder. The day-level checks of actual teaching pages, student pages and Tomorrow hand-offs remain outstanding.

**Checked / not checked:**

- Read `u01-3.md`, `opener.md`, `s01.md`, the specified framework and engine rules, the applicable frame and scope lines, and all columns of days 7 to 9. Checked adjacent hand-offs and the section's ledger rows. The course data folder contains only `days.csv` and `ledger.csv`.
- Verified the three unit day-list entries against `days.csv` word for word. Checked the quoted standard verbs against `data/standards/casel-5.txt`.
- Both requested `dayshape.py report` runs completed with no finding for section 1.3 or days 7 to 9. The course reports 43 other plans off their engine. `frame.py check` returned zero failures.
- The original `lesson.py check` stopped because the sandbox had no usable temporary directory. The rerun without browser rendering reported `opener.md` at 855 words and zero failures. The repository-wide command exited 1 with no failure in the requested folder.
- Day 7 totals 5 + 4 + 3 + 8 + 5 + 5 = 30 minutes. The opening divides into two calm minutes and three retrieval minutes. Fifteen simultaneous pairs need 2 × 45 = 90 seconds for one turn each. Hearing six students costs 270 of the 480 partner seconds, concurrent with pair work. The five-minute solo floor holds.
- Day 8 totals 5 + 5 + 10 + 5 + 5 = 30 minutes. Two scenes × two speakers × 45 seconds = 180 seconds per pair. A complete retry adds 180 seconds and the two home-setting responses add 90, leaving 150 of 600 seconds for feedback, movement and putting cards away. The E7 repair group has named work alongside the independent reporter task.
- Day 9 totals 2 + 3 + 9 + 14 + 2 = 30 minutes. Thirty notes × 10 seconds = 300 seconds, fitting minutes four through eight with minute nine reserved. Seven pairs × 120 seconds = 840 seconds. Two 45-second performances leave 30 seconds per pair for the cue, recording and changeover. Pairs one through three can draft E9 during minutes 2 to 7, 4 to 9 and 6 to 11 respectively, measured from the start of Partners. All remaining pairs can draft during minutes 0 to 5. No observation overlaps its pair's draft window. Each watched pair retains seven minutes for separate rehearsal, and each unwatched pair retains nine. The final two minutes serve individual correction, submission and cleanup. These are planning calculations, untested in a classroom.
- Checked retrieval, all-student Show moves, teacher responses, card withdrawal, independent work, exit evidence, error routing, privacy, disclosure provisions, movement controls and the revision schedule. The plan explains the reversed day 9 partner order. No additional timing or safety FIRM found.
- Checked original cases and the relevant assessment look-fors against the supplied repository sources. No outside source was required for these invented scenarios. The error hypotheses are marked from memory in the plan. No external factual claim in this verdict rests on memory.
- No rendered figures were present. Print pagination, actual classroom operation, a full blind key read and day-file implementation were not checked.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:social-and-emotional-learning-grades-3-to-5:1.3": {"courses/social-and-emotional-learning-grades-3-to-5/u01-3/opener.md": "e31b7b678d08c983", "docs/courses/social-and-emotional-learning-grades-3-to-5/u01-3.md": "c9ec1ae39390f2b9"}} -->
