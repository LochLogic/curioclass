STATUS: FAIL
Line: unit physical-education-grades-k-to-2 11

I read s11.md in full with its generated facts, the grade 1 frame and scope, the ten day records, the relevant progression rows and the PE planning requirements. The unit failed as found. Five faults could be fixed in its teaching and assessment directions. Three remain in the supplied facts. The locations below refer to the revised plan. For generated text, the location is the heading where the text appears.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s11.md:6 | FIRM | Indicator ownership | The generated field says kindness is begun here and owned later. The frame assigns SHAPE.S3.2.5 to unit 10, and day 118 reviews it. | Render the tilde code as “reviewed here, owned in unit 10” for this unit. Keep the code and the conduct item. |
| s11.md:121 | FIRM | Day 122 record | The respond row names a calm-step group and lists g1-calm-steps in its skills, but its codes name only the two motor indicators. Its note also drops the emotions guidance carried on the preceding days. The copied row matches the CSV exactly. | Add SHAPE.S4.2.9 to the day 122 codes and carry forward the emotions and sensitivity sentences from day 121. Refresh the day list from the corrected row. |
| s11.md:88 | FIRM | Supplies in generated facts | The generated field says no tools or supplies are named, including in notes and goals. Day 113 names playground balls, cloth-covered balloons and soft balls in its note. A teacher needs those objects or their stated substitutes to observe the skills. | Distinguish empty dedicated columns from supplies named in notes. List the bouncing balls and light soft balls or cloth-covered balloons from the notes. |
| s11.md:12 | FIRM | Practice before assessment | The 64-session path drops both the wall-return practice on day 114 and the partner-hit practice on day 117. Their first explicit practice was on day 120, the same day both performances were recorded. | Demonstrate both variations before the day 119 circuit, watch the first tries and give a private cue for a retry. Keep the folded practice and closure watch on day 120. |
| s11.md:78 | FIRM | Closure timing | Both timetables put the day 120 closure watch before cool-down. Simply reversing the two in the 20-minute plan leaves only 1 + 2 + 2 = 5 minutes for the start, warm-up and active practice before cool-down. | Use adjacent lanes so one teacher can watch a pair. Place cool-down before the watch. In 20 minutes, allow 10 minutes to move and practice, 2 to cool down and 8 for 15 paired watches of 32 seconds each. |
| s11.md:39 | FIRM | Hand-strike prompts | Neither the solo nor partner prompt specified the hand. A child could keep the ball up with the forearm or steer it to the partner with a foot and satisfy the spoken direction while missing the flat-hand criterion. | Specify hand contacts in both prompts. Leave hand shape and stroke direction for the child to demonstrate. |
| s11.md:44 | FIRM | Reused assessment case | The recorded conduct turn repeated the opening lost-ball problem and the missed-bounce practice. Reversing station order changed the route but left the hard moment the same. | Reserve a switch away from a favorite station for the observed turn. Ask the child to show a calming action and use the same event in the day 119 exit. |
| s11.md:43 | FIRM | Error key | The knowledge sample described fetching a ball. Error D describes immediately restarting, which that answer never said the child would do. | Use an answer that explicitly retrieves the ball and starts bouncing again right away. Keep error D for that response. |
| s11.md:10 | SOFT | Tracking cue | “Flat hand, hit up” matches the frame. The demonstration could make the progression's change in gaze from bouncing to striking easier to see. | On day 116, model looking at the ball as the hand meets it. |
| s11.md:32 | SOFT | Timing label | The generated field gives “three minutes” without saying who gets that time. The day 121 note and the written rotation supply the missing context. | Render “two to three minutes per group of five” for the day 121 visit. |

Counts: 8 FIRM, 2 SOFT.

For the layer above: In days.csv, add SHAPE.S4.2.9 and the day 121 emotions and sensitivity sentences to day 122. In the shared facts generator, identify unit 10 as the owner of the reviewed kindness code and show the equipment named in the day notes. The generated check-time label could also specify that its minutes are per group. The frame, scope and progression support the intended instruction as written.

For the layers below: none

Checked:

- All ten printed day rows matched the CSV word for word. Section 11.1 owns days 113 to 122 and all eight assessment rows. Checked the kinds, goals, skill and code assignments, retrieval on 113, 115 and 116, the day 113 baseline and the day 122 response.
- Checked the three owned progression skills, the kindergarten handoffs, the unit 10 review, the SEL and health links, grade 2 reuse and the four named standard codes. The mid-year check carries unit 11 unscored. The year-end check samples the bounce, keep-up and calm step.
- Traced solo practice through partner or wall work to the circuit. Checked card withdrawal, both fixed-spot tasks per motor skill, knowledge and conduct prompts, sample performances, error letters, private feedback and response groups.
- Timed 30 children. Day 120 allows 15 pairs × 40 seconds = 10 minutes, or 15 × 32 seconds = 8 minutes in a short period. Day 121 allows 6 groups × 3 minutes = 18 minutes. In a short period the two knowledge prompts, bounce turns and switch use 30 + 30 + 50 + 10 = 120 seconds per group. The full and short schedules each fit their periods.
- Checked clear lanes, partner spacing, stray-ball retrieval, covered balloons, latex-free substitutes, heat, shade, water breaks, wet weather, low equipment and a cleared room. Checked injury and rest roles, privacy, optional resets, the counselor reference and the bilingual family note. The unit uses dry-land tasks and introduces no named game, sport or dance.
- The course unit-plan checker printed PASS for s11.md and no u11 section-file lines. The verdict also accounts for the three discrepancies the checker did not flag.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 2 gives the shortened path a watched wall return and partner hit on day 119 before the recorded day 120 turns.
2. Field 7 places day 120's closure after cool-down and budgets one paired watch per turn for both period lengths.
3. Field 5 specifies hand contact in both striking prompts while leaving the assessed cues unaided.
4. Field 5 uses a new station-change event for the observed calm step and its day 119 exit.
5. Field 5 gives the calm-step knowledge item a wrong answer that demonstrates error D.

unitplan.py check: 0 failures on s11.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:11": {"docs/courses/physical-education-grades-k-to-2/s11.md": "16364e4f4e1d151e"}} -->
