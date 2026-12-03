STATUS: PASS
Line: prog computer-science 6,7,8
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/computer-science.csv, the grade 6 to 8 rows, with the grade 3 to 5 rows they build on and the grade 9 rows that receive them; the grade 6 to 8 standards each row owns; data/progressions/computer-science-edges.md; `progression.py check computer-science` (0 failures); the latest Codex read v79 and the fixes merged since (PR 428).

Verdict: Every grade 6 to 8 standard has one owner in its grade. PR 428 fixed the row faults v79 found: the packet act-out clears routes and offers a seated router; the network-failure, AI-code, cyber-attack and biased-decision rows now state what the standard asks (both consequences of a biased decision); the systems comparison names an ethical effect; attribution says why; the computing-eras row compares eras; the precision row ties metadata to accuracy; and the training-data row names the data change. The band-crossing list now hands the packet-strip to g10-network-of-networks. No row states something false or unsafe. Eleven SOFT items remain.

Earlier findings: v79 listed its FIRM items and 13 SOFT. The row FIRMs were fixed by PR 428; the rest cited course pages and are listed for the lower layers. Of the SOFT, ten still apply to the rows; one (the edges list) is fixed; one (g7-improve-training-data readiness) is a course item. One SOFT is new.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/computer-science.csv:109 | g6-packets | SOFT | content | "send again" is listed as a way to lessen loss; resending recovers a lost packet, it does not make loss less likely | "one way to lessen it (take another route, a less crowded link) and how the receiver recovers a lost packet (asks for it again)" | grade 6 network day |
| data/progressions/computer-science.csv:101 | g6-variable-types | SOFT | wording | "a typed value and a number" blurs typing at a keyboard with the data type of the value | name the types: "a text value and a number value" | grade 6 variables day |
| data/progressions/computer-science.csv:106 | g6-careers-ct | SOFT | model | students write pseudocode but model_in is empty, though pseudocode is introduced earlier in grade 6 | set model_in to "pseudocode" | none |
| data/progressions/computer-science.csv:111 | g7-design-with-variables | SOFT | lean | the math lean (m7-proportional-tables) tests whether a relationship is proportional; the converter is given a unit rate and the quiz needs neither | point the lean at a unit-rate row, or drop it | grade 7 cross-subject note |
| data/progressions/computer-science.csv:115 | g7-viz-choices | SOFT | lean | the math lean is random sampling, but the row uses the whole table and makes no inference about a population | point the lean at a data-display row, or drop it | grade 7 cross-subject note |
| data/progressions/computer-science.csv:116 | g7-personal-data | SOFT | sensitive ground | "two views" does not say what is open to debate in a tribal data case | "two views on a decision about the data (who may use it and for what), with the community's own rights stated as fact" | grade 7 data day |
| data/progressions/computer-science.csv:117 | g7-analyze-code | SOFT | model | "one line at a time, in order" can leave a novice reading straight down past a branch, a loop end or a procedure call | "follow the order the computer runs the lines, including jumps at a branch, a loop and a procedure call" | grade 7 code-reading day |
| data/progressions/computer-science.csv:119 | g7-test-refine | SOFT | wording | the parenthesis narrows the recheck to an old bug coming back; a change can break any behavior that worked | "After each fix, rerun the tests that passed before; a change can break something that worked" | grade 7 testing day |
| data/progressions/computer-science.csv:131 | g8-ml-evaluate | SOFT | handoff | the grade 9 receiving note says a model's output "differs and errs"; a fixed classifier can be wrong the same way every time | the grade 9 note says "can be wrong, sometimes the same way every time"; the grade 8 row needs no change | grade 9 receiving row |
| data/progressions/computer-science.csv:139 | g8-emerging-design | SOFT | sensitive ground | the row keeps the dated source but not the two perspectives the subject approach asks for in cases about exclusion | add "with two perspectives from people the design leaves out or serves" | grade 8 emerging-tech day |
| data/progressions/computer-science.csv:147 | g8-career-sketch | SOFT | standards | MS-SOC-CE-44 asks students to name the computational thinking in a career; the row sketches skills and automation but names no computational-thinking step | add "and one place the work uses computational thinking (breaking a problem into parts, a pattern, a model, a test)" | grade 8 career day |

For the lower layers:
- Grade 7 and grade 8 scope and sequence: the unit skill-list counts do not match the rows they list.
- Grade 8 day 26: refine-for-users is placed where its user test data is not yet gathered.
- Grade 8 frame:60: the school leave-out route lacks a bridge for the skipped unit.
- Grade 6 day 37: carries more than one day's load.
- Grade 8 choose-a-system day: the requirements list is not in the course text.
- Grade 6 hcd-evaluate: the leave-out route drops retrievals the later days need.
- Grade 8 emerging-debate: the data-center question needs a dated source.
- Grade 6 to 8 frames: the school leave-out paragraphs name a family note in grades 6 and 7 but not 8 (frame.md:161).
- Grade 7 unit 4 readiness: names the classifier and cleaning rows but not DC-21 to DC-23, which g7-improve-training-data assumes.
- g6-packets "send again" wording reaches docs/courses/computer-science-grade-6/frame.md:266.

Counts: FIRM 0. SOFT 11. Lower-layer items 10.

<!-- read-hashes {"prog:computer-science:6": {"data/progressions/computer-science.csv#6": "fb7706f3ee6f1c99"}, "prog:computer-science:7": {"data/progressions/computer-science.csv#7": "85801b870cda7d97"}, "prog:computer-science:8": {"data/progressions/computer-science.csv#8": "9efd4fcf20f5229c"}} -->
