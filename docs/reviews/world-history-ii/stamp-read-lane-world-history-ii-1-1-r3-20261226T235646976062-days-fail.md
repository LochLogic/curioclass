STATUS: FAIL
Line: days world-history-ii 1

I read Day 1 in full against section 1.1, all seven supporting pieces, the unit plan, the relevant course rules and CSV rows, and the receiving Day 2 hand-offs. The lesson retrieves prior learning, uses a genuine source comparison and provides an independent transfer ticket. One FIRM remains. The day redistributes the section plan's guided minutes in a way that loses the prescribed source-check repair. It needs correction before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/world-history-ii/u01-1/d001.md:60-78,109` | FIRM | engine | `u01-1.md:57,75-76` requires ten minutes Together, with the last five available for modeling the source checks on Hunt's heading, followed by a five-minute independent retry. `s01.md:49,55,63` requires five minutes modeling and five trying a different example. The day gives Together five minutes total. Its arithmetic is one minute on de Gouges, one modeling Hunt's heading and three guiding the causes and question. The other five minutes have become Partners after independent work. Calling all five guided minutes repair does not supply the prescribed model. The 45-minute path removes Partners and retains the same deficiency. | Restore ten minutes Together on the full path. Use five for the de Gouges check, Hunt comparison and seated exchange, then five for modeling all five checks on Hunt's heading and scanning fresh marks, with the planned group split. Retain the independent five-minute 1B retry and eight-minute claim. On the short path use 10 Warm-up, 5 Teach, 7 Together, 13 On your own and 10 Exit ticket. Omit the exchange, give two minutes to the guided mark and comparison and five to the repair model. Specify the shortened Teach steps. |
| `courses/world-history-ii/u01-1/d001.md:52-56,64-68` | SOFT | content | The two planned questions in `u01-1.md:84` become teacher explanations or implied tasks. Students have less opportunity to articulate the difference between declaring a principle and observing access. The underlying distinction is taught. | During guided comparison, ask what the declaration's form permits its authors to do and whose actions would test its promise. Expect a statement of principle and a named group's exercise of a right. Record the prompts as practice rows if students answer them separately. |
| `courses/world-history-ii/u01-1/d001.md:94-99` | SOFT | ladder | The home route reaches E1 without the classroom review of hereditary rule and political participation at line 58. Both are earlier learning, and the accounts themselves supply considerable support, so this is a weaker retrieval opportunity rather than a missing prerequisite. | Add a brief parent cue before the ticket, such as “Recall family succession and taking part in government.” Keep the voting case reserved. |

**Counts:** 1 FIRM, 2 SOFT. Day 1: 1 FIRM, 2 SOFT.

**Data fixes for the lead:** None required for the FIRM. If the two planned oral questions become separate practice items, add corresponding `items.csv` rows with their look-fors and samples.

**For the layer above:** None. The existing section plan provides the necessary repair window.

**Checked / not checked:**

- Both requested `dayshape.py report` runs found no fault naming Day 1 or section 1.1. Eight plan findings concern other sections. `frame.py check world-history-ii` returned zero failures.
- The filtered full `lesson.py check` stopped because the sandbox had no writable temporary directory. The scoped `lesson_course.py world-history-ii 1 1` check with printing disabled returned zero failures across the day and seven pieces. Printed page and ticket fit remain unverified.
- I1 is present at lines 42-46. I2 has an allowed mark, a scan and a corrective move at lines 62-64. I3 has 13 genuine independent minutes at lines 70-74. I4 has individual collection and a two-sided return at lines 80-82 and 115-117, picked up in `u01-2/d002.md:27,33,51`. There is no preceding exit on the first course day.
- The printed schedules total 50 and 45 minutes. Home totals 35. For 30 students, the organizer checks take 270 seconds. With \(r\) retry writers, the first five minutes use \(9r\) seconds and the next eight use \(5r+9(30-r)+60+150=480-4r\) seconds. Both fit the stated budgets. Marking takes \(30\times40=1,200\) seconds, or 20 minutes, as declared. These are paper estimates, untested with students.
- The longest reading path counts 421 words using `lesson.py`'s `words()`, including all practice prompts, the three sheets, replacement accounts and exit prompt, before deducting teacher-read text. The course cap is 450.
- **E1(a).** Lines 54 and 68 teach identifying what both interpretations must explain. The two reserved accounts at lines 32-36 express the common restriction differently. Students must identify the agreement. The original single-paragraph E1 is explicitly covered.
- **E1(b).** Lines 52-58 teach different tests of evidence and distinguish inherited office from participation. The ticket supplies each historian's criterion. Students must explain its consequence for the promise.
- **E1(c).** Lines 46, 56, 68 and 113 teach making a supporting question. Lines 54 and 58 supply the contrasting interpretations and tests. Neither the classroom model nor the home materials provide the council question and its paired answers. The key permits supported convergence.
- Checked the student page, teacher talk, folder, declarations, teaching summaries, reserved slip and home version for answer disclosure. No additional same-question giveaway found. No unsafe activity, compelled personal disclosure or factually conflicting picture found.
- Verified both translated openings against the [1789 declaration, article 1](https://www.elysee.fr/la-presidence/la-declaration-des-droits-de-l-homme-et-du-citoyen) and [de Gouges's 1791 declaration, article 1](https://www.assemblee-nationale.fr/dyn/histoire-et-patrimoine/revolution-francaise/declaration-des-droits-de-la-femme-et-de-la-citoyenne-olympe-de-gouges). The teaching summaries agree with [Lynn Hunt's 2003 presidential address](https://www.historians.org/presidential-address/lynn-hunt/), which opened successfully during this read. No historical finding rests on memory. The anticipated misconceptions remain the unit plan's memory-based hypotheses.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-ii:1": {"courses/world-history-ii/u01-1/d001.md": "4a0b9e752c4eaaf3"}} -->
