STATUS: PASS
RIPPLE: none
Line: delta frame:social-and-emotional-learning-grades-3-to-5

Read docs/courses/social-and-emotional-learning-grades-3-to-5/frame.md in full (326 lines) against the current grade 3, 4 and 5 rows of data/progressions/sel.csv (all 120 rows: id, grade, standard, assumes, hands_on, model_in/out, cross_subject, notes), plus the grade 2 rows it picks up and the grade 6 rows it hands on to. stamp.py returned an empty parent_diff, so every row was checked as it stands now. Every row the frame places exists with the id, grade and standard stated (grades 3 and 4 begun with ~, grade 5 owning the codes, AASL.V.D.1/V.D.2/III.D.2 on g5-sm-stay-on-task, g5-sa-skills-grow and g5-rel-teamwork, named in units 14 and 17's Owned standards). Every unit's Skills cell matches the unit the row notes name (grade 4 Unit 1 to 6 = units 7 to 12, grade 5 = 13 to 18), and no row was added or dropped. The unit texts match the current notes, including the recently reworded ones: the value step in the think-feel-do chains (g3/g4/g5-sa-feel-think-link), g5-sm-big-feelings' two listed responses, the rehearsed repair, help and upstander talks (g3/g4/g5 rel rows), g4-rds-check-facts' announcement against a dated schedule, g5-rel-friendships' step-back case with the teacher alone playing the excluding friend, and g5-rds-solve-problems' paper plan, checked grounds, gloves and field-trip rule. Limits, teacher notes, disclosure, sensitivity and health/PE splits do not contradict any row. Every cross_subject id on a row is in the Cross-subject tables. Session sums (64 a year; grade 4 10/10/10/11/11/12, grade 5 10/10/10/11/12/11), session-to-week positions, check weeks, short-path totals (32) and tracker lengths (two-, three- and four-week) all still fit. Verdict: PASS, no FIRM; a few incomplete lists, all SOFT.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| frame.md:203, 204, 207, 208, 209 | SOFT | The "Retrieval: the grade N rows (units ...)" lists leave out a unit that one of the unit's rows assumes: unit 11 leaves out grade 3 unit 6 (g4-sm-have-a-say assumes g3-sm-have-a-say); unit 12 leaves out unit 1 (g4-rds-good-for-us assumes g3-rds-good-for-us); unit 15 leaves out grade 4 unit 10 (g5-soc-why-rules); unit 16 leaves out unit 9 (g5-soc-their-view); unit 17 leaves out unit 8 (g5-sm-step-forward) | Unit 11 "(units 4, 5 and 6)"; unit 12 "(units 1, 2, 5 and 6)"; unit 15 "(units 7, 8, 9, 10 and 12)"; unit 16 "(units 7, 9, 10 and 11)"; unit 17 "(units 7, 8, 9, 10 and 11)" |
| frame.md:177 | SOFT | Models carried, stop-think-choose: "Used again here" leaves out unit 11, though g4-rel-say-no has stop-think-choose in model_in and model_out (unit 11's Tools list also leaves it out, line 203) | Add 11 to the list ("Units 2, 3, 5, 7, 8, 9, 11, 12, 15, 16, 18") and stop-think-choose to unit 11's Tools |
| frame.md:193, 205 | SOFT | g3-sm-calm-down and g5-sm-calm-down end "Students may choose breathing or counting instead"; units 1 and 13's teacher notes give the stretch's room rule but not this choice (unit 10 has it) | Add "a student may choose breathing or counting instead" after the stretch line in units 1 and 13 |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the layers below: the scope's retrieval columns and opening items should use the full assumes lists (the SOFT in row 1), whatever the frame's shorthand says.
The read found 0 FIRM. Fixed in the frame and re-checked: none

<!-- read-hashes {"frame:social-and-emotional-learning-grades-3-to-5": {"docs/courses/social-and-emotional-learning-grades-3-to-5/frame.md": "a598620985819b46"}} -->
<!-- read-kind delta -->
