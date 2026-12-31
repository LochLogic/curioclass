# Computer science grade 3, second sample, part b, December 30, 2026

**Verdict: PASS.** No FIRM fault on the NEW days (2, 7, 15, 22, 31): 0. No FIRM fault on the REPAIRED days (8, 18, 27, 30): 0.

SOFT: 4 on NEW days, 4 on REPAIRED days. TEMPLATE: 0. Wrong keys: 0. Each day was read in full with the day before it, its plan block, its pieces and its item, return and wrong-answer rows. The reader's own list was written before the repair change or any earlier sample was opened.

## Days read

Files are under courses/computer-science-grade-3/.

| Day file | Set | Kind | Verdict |
|---|---|---|---|
| u01-1/d002.md | NEW | teaching | Runs in 40 and 30 minutes. The relay teaches every link the exit asks for, in a new setting. |
| u02-1/d007.md | NEW | teaching | Sound and in time. The solo sort repeats the set the class has just sorted. |
| u03-1/d015.md | NEW | build | The build checks fit the period, and the key accepts a first run that works. |
| u04-1/d022.md | NEW | teaching | Each decision in the exit is taught, and the bean case is separate from it. |
| u05-1/d031.md | NEW | unit check | Three unseen items, notes away, and all three skills taught on days 28 to 30. |
| u02-1/d008.md | REPAIRED | teaching | The repair holds. The heavy and light box case makes the child build both paths again. |
| u03-1/d018.md | REPAIRED | teaching | The repair holds. The cat and door case is new, and all traces come out as keyed. |
| u04-1/d027.md | REPAIRED | respond | The repair holds. The opening minute adds up, the build result has a place, and unflagged children have work. |
| u05-1/d030.md | REPAIRED | teaching | The repair holds. The key asks for the hands-free need and the account detail separately. |

## Findings, most serious first

| Day | Severity | Kind | What is wrong | Exact fix | Stage | Gate |
|---|---|---|---|---|---|---|
| 30 REPAIRED | SOFT | rule4 | d030.md:52 tells the class that a person carrying flowers can ask aloud without touching a screen. The last part of s05-X30 (line 74) is a baker with floury hands, also using a voice helper. The person and reason differ, and the other two scenes use other needs, so it still counts. It is a near match. | At line 52 use a different barrier: "A person who cannot see the small print can ask aloud." Leave the exit as it is. | day | no |
| 7 NEW | SOFT | other | d007.md:58, s02-P7-9. Solo practice sorts the same paper, key and spoon on the same tree that the class has just sorted, and traces the same two mornings. A child can repeat the shared result. A child's own object comes only if time is left. | Give a new set first, such as a paper clip, a coin and a leaf, with stops worked out in the key. Keep the old set as the check for children who missed it. | day and data | no |
| 27 REPAIRED | SOFT | timing | d027.md:53. Panel 3 asks for three separate fixes (errors D, E and J) in one minute. Most children are practicing, and the teacher guides only the common miss, so it runs, but a child flagged for all three will not finish. | Add: "A child flagged for more than one does the starred fix now and the others in the first unassigned round." | day | no |
| 2 NEW | SOFT | other | d002.md:21 and 65. The scene and field labels are on the back of the slip the child draws on, so the child must keep turning it over. The plan (u01-1.md:29) prints the labels beside the blank space. | Print the three field labels on the drawing side. Leave the scene on the back. | day | no |
| 31 NEW | SOFT | words | s05-E1 (items.csv:245) says "Label each row Tool and Skill," but the printed chart already carries those labels. A child may write the words again in the boxes. | Change it to "Fill in Tool and Skill for each worker." | data | no |
| 8 REPAIRED | SOFT | handoff | handbacks.csv:21 still describes the old repair, "Cover the unused action and run both weathers." The day now adds a new box case. | "Cover the unused action for one minute, then sketch both paths for the box case." | data | no |
| 18 REPAIRED | SOFT | handoff | handbacks.csv:37 says only "Cover and restore Open." The day now uses that as a one-minute reminder before the cat and door case. | "Cover Open for a one-minute reminder, then explain the cat and door case alone." | data | no |
| 2 NEW | SOFT | other | The relay and the no-copies path use scrap paper, but the materials line (d002.md:19) leaves it out. | Add "scrap paper". | day | yes |

## Keys and times worked by hand

- Day 2 exit: laptop, router, joined networks, scientist, chosen use. Right.
- Day 7 exit: fold the paper. Right. Day 8: one move per case, then the shared last step. Right.
- Day 15: event, order, repeat count and choice agree with the coded sets.
- Day 18: 3, 8, 8, 9 and 3, 3, 8, 9 on the two paths, then 3, 8, 8, 7. Exit 6, 8, 8. Right.
- Day 22: P for both, Q asked for both, R's count left open. Right.
- Day 27: two far tries of six in both groups, 7, 12, 10, 14, and the gold test. The insect guess path (2 against 1, then 2 against 4) is right.
- Day 30: gain of three (5 to 8). Trips in 2001 then 2023. Right.
- Day 31: 1982, 2002, 2022. Seven decisions for 30 papers at 15 seconds is 52.5 minutes, plus 7.5 to group, which is the 60 stated.
- All nine days add up to 40 minutes, and the 30-minute versions add up too.

## Ladder

- Router, network, internet and browser are new in grade 3, and days 1 and 2 teach them before any exit uses them.
- Hardware comes from grades 1 and 2 and algorithm from kindergarten. Both are used as review.
- Variable is new on day 18. Grade 2 taught the named box (its days 13 and 14), and the idea builds on that.
- The grade gap caused no fault on these days.

## Counts

| Day | Set | FIRM | SOFT | TEMPLATE |
|---|---|---|---|---|
| 2 | NEW | 0 | 2 | 0 |
| 7 | NEW | 0 | 1 | 0 |
| 15 | NEW | 0 | 0 | 0 |
| 22 | NEW | 0 | 0 | 0 |
| 31 | NEW | 0 | 1 | 0 |
| 8 | REPAIRED | 0 | 1 | 0 |
| 18 | REPAIRED | 0 | 1 | 0 |
| 27 | REPAIRED | 0 | 1 | 0 |
| 30 | REPAIRED | 0 | 1 | 0 |
| All | NEW | 0 | 4 | 0 |
| All | REPAIRED | 0 | 4 | 0 |

## Checked and judged

Checked by hand or in the repository: exit and end keys, minutes, dates in print order, lower-grade terms in the ledger. Only judged: outside facts and dates in the source lines (no web page was opened), the printed layout (no page was printed or rendered) and how long children take. No gate was run.

## For the layer above

Nothing needed.
