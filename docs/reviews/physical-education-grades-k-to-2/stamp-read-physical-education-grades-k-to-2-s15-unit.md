STATUS: FAIL
Line: unit physical-education-grades-k-to-2 15

Unit 15, Circuit sequences, was read cold against the PE frame, scope and sequence, ten day rows, two grade 2 progression rows and their immediate handoffs. The starter preserved the day list but left the teaching, assessment and response fields blank. Seven faults were fixed in the written plan. Two statements in the generated read view still contradict the course records. The contributor verdict remains FAIL.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s15.md:69 as read, field 8 generated block | FIRM | Required equipment | The block says no supplies are named, including in notes and goals. All ten notes name mats, cones and tape lines. The frame requires a soft surface for hands-down work. | Change the shared supply summary to include the supplies in these notes or point readers to the notes when there are no structured supply columns. The written plan now names the equipment. The generated contradiction remains. |
| s15.md:71 as read | FIRM | Safe access | The supplies field gives no runnable route for 30 children in a wet-weather room or for a child without a safe surface or permission to jump. Standing practice alone cannot demonstrate the required hands-down shift or jump. | Field 8 now gives lane and turn arrangements, surface checks, standing practice, a later safe observation, and injury and heat adaptations. Field 10 names the safety source to check. |
| s15.md:46 as read | FIRM | End-of-unit assessment | All four item cells are blank. A teacher cannot distinguish the three observations of one performance, test the stretch reason or carry the practice conduct mark. | Field 5 now gives one fresh circuit, three observable components, one private knowledge prompt and a conduct observation from practice. Each has a look-for, a meeting sample and a missed sample. |
| s15.md:8 as read, field 2 generated block | FIRM | Standards ownership | The read view says all six tilde-marked indicators begin here and are owned later. The frame and progression place their owners in kindergarten or grade 1. | Have the shared standards summary distinguish an earlier owner from a later one. Use unit 8 for S1.2.1, unit 1 for S1.2.2, unit 2 for S1.2.5, unit 9 for S1.2.3, unit 6 for S2.2.6 and unit 1 for S3.2.3. Field 2 now gives those owners, but the conflicting block remains. |
| s15.md:10 as read | FIRM | Skill progression | The hook, first watched try, baseline, changes of setting and withdrawal of the card are all writer prompts. The day 169 independent circuit has no teaching sequence to support it. | Field 2 now moves from the teacher's demonstration and watched solo try to changes of pace and direction, the partner-drawn circuit and the unaided finish. The cue card goes away on day 168. |
| s15.md:35 as read | FIRM | Retrieval and handoffs | The three instant activities lack prompts, evidence or a response to a miss. The plan also leaves its grade-to-grade handoffs blank. | Fields 3 and 4 now connect the earlier cues to the next use and specify retrieval and an immediate retry on days 161, 162 and 164, including bridges for omitted units. |
| s15.md:53 as read | FIRM | Daily evidence | The goal map is an instruction to the writer. No teaching day has an exit that a teacher can give. | Field 5 now gives one exit for each day 161 to 168, its practice case, the cue or reason to watch for and two contrasting sample performances or answers. |
| s15.md:59 and 67 as read | FIRM | Marking and response | With no cue register, marking allocation or group tasks, the plan cannot turn day 169 observations into the prescribed day 170 practice. | Fields 6 and 7 now link six observed errors to six repairs, budget the individual marking turns and give a one-child retry. Conduct is marked once during practice. |
| s15.md:75 as read | FIRM | Required family note | Field 9 is empty in both languages despite the PE approach requirement for an English and Spanish home activity. The checker also flags the missing Spanish field. | Field 9 now gives the same short active break and after-warm-up stretch in English and Spanish. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: The frame, scope, day rows and progression require no edits. The lead needs two shared rendering fixes in scripts/unit_skeleton.py. At line 1772, use the indicator's actual owner when labeling a tilde code. At lines 1025 to 1030, include supplies in the day notes or explicitly direct the reader there when the structured columns are absent. Re-render and re-read fields 2 and 8.

For the layers below: none.

Checked:

- Matched all ten printed day rows word for word to the CSV. Section 15.1 owns days 161 to 170. Day 169 is the only end check and day 170 is the response. The three retrieval days, short-path folds, seven indicator descriptions, grade 3 handoffs and grade 2 mid-year check agree with the named sources.
- Preserved the day 169 goal, “skill task, a three-part sequence (travel, jump, balance) with a soft landing and a held finish; knowledge prompt: one reason to stretch.” The frame calls for “conduct: shares the mats with words, S3.2.3 review.” The motor cues are marked from one performance and the conduct mark comes from practice.
- Checked the 30-minute assessment on paper. Five individual turns of 30 seconds plus a 30-second change give 3 minutes per group. Six groups take 18 minutes. Setup, warm-up, cool-down, closure and put-away use the other 12. Day 170 has its own 30 minutes.
- Reviewed PE STANDARD, the PE lens, PE APPROACH, UNIT-PLAN and the repository's hard-fault and upward-alignment rules. The course has no DEFAULTS.md. Checked mat access, personal space, noncontact partner work, warm-weather water and shade, hard-floor substitutions, private pulse choices, restricted movement and the room without equipment. The unit takes place on dry land.
- Initial unitplan.py diagnostics on s15.md: rendered lines 31 to 34 and 37 reported TODO(writer) left, line 38 summarized 20 more, and line 119 reported the missing Spanish family note. The separate exit-kind diagnostic reported a missing goal map. Final output: PASS docs/courses/physical-education-grades-k-to-2/s15.md. No u15 section file was named.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Field 8 now specifies safe surfaces, routes, adaptations and deferred evidence. Field 10 identifies the supporting guidance and the mat safety read.
2. Field 5 now contains the complete skill and knowledge check, the conduct observation and accessible response choices.
3. Field 2 now teaches the circuit and stretch cues, rehearses them in new settings and withdraws the card before the check.
4. Fields 3 and 4 now supply the grade transitions, retrieval prompts and immediate responses to misses.
5. Field 5 now maps eight teaching days to eight new exit cases.
6. Fields 6 and 7 now connect observations to errors and response practice within separate 30-minute sessions.
7. Field 9 now includes the English and Spanish family note.

unitplan.py check: 0 failures on s15.md. Result after fixes: FAIL. Two generated statements remain incorrect.
<!-- read-hashes {"unit:physical-education-grades-k-to-2:15": {"docs/courses/physical-education-grades-k-to-2/s15.md": "fcb68a34572795dd"}} -->
