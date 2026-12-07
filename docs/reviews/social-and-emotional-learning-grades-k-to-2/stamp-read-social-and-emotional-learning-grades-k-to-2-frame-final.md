STATUS: PASS
Line: frame social-and-emotional-learning-grades-k-to-2 (trusted final read)

I read docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md in full, cold. I judged it against its frames.csv and course-list rows, all 120 K, 1 and 2 rows of data/progressions/sel.csv (and the 40 grade 3 rows its handoffs name), the SEL lens, STANDARD, APPROACH, sel-edges "For the kindergarten frame", data/standards/casel-5.txt, and the health and PE K to 2 frames and the PE scope where the frame states facts about them. The arithmetic, unit placement, ownership, standards, handoffs and safety and sensitivity controls all hold. As found, the read failed on five FIRMs. Two lines contradict the frame's own opening length. Health grade 1's refusal words were misquoted with grade 2's second-push step, which the SEL row itself says waits for grade 2. A source path was cited that does not exist. PE grade 1 was said to replay Ampe when its frame and scope now avoid it. PE kindergarten's "pick one" step was put in the wrong PE unit and weeks. All five are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:147, 150 | FIRM | internal contradiction | Units 4 and 7 say "the five-minute opening(s)", but "Inside the 20 minutes" (line 9) sets one opening of about 4 minutes (4 + 13 + 3 = 20) | "the session opening" / "the session openings" (done) |
| frame.md:152, 222 | FIRM | wrong fact, against the row | Unit 9 and the Health table say health grade 1 unit 7's refusal is "say stop, say it again, move away, tell". Health G1 unit 7 (g1-s-unsafe-feels-wrong) is "say stop, move away, tell, keep telling", and g1-rel-say-no says saying no again under a second push waits for grade 2 | "say stop, move away, tell" in both places (done) |
| frame.md:214, 232 | FIRM | wrong source | It cites "docs/plans/CALENDAR.md", which does not exist; the calendar is docs/courses/CALENDAR.md | Path corrected in both places (done) |
| frame.md:238, 251 | FIRM | wrong fact | The PE table and For the lead 5 say PE G1 unit 14 plays Ampe and should swap it. The PE frame (unit 14) and PE scope (days 151 to 160) play Mugunghwa (Korea) and Doña Blanca (Mexico), and they avoid Ampe and acchi muite hoi | PE row: "(games from many places: Mugunghwa from Korea, Doña Blanca from Mexico) \| No game repeats: PE's picks avoid Ampe and acchi muite hoi"; For the lead 5: "PE G1 unit 14 plays games from Korea and Mexico, so Ampe does not repeat (done);" |
| frame.md:149, 236 | FIRM | wrong fact | PE's kindergarten "pick one" goal step is placed in PE K unit 6, weeks 24 to 27. The PE frame's model table puts it in unit 5 ("pick one station to try today"), and the PE scope runs unit 5 in weeks 19 to 24. Unit 6 is fitness and body changes | "PE kindergarten unit 5 (weeks 19 to 24)" and "PE K unit 5, weeks 19 to 24 (pick one station to try today)" (done; "PE first" still holds) |
| frame.md:147 | SOFT | layer above wording | Unit 4 says "drawn pictures of invented children"; k-soc-read-feelings says "photos of invented children" (the frame's reading is the workable one) | See For the layer above |
| frame.md:148 | SOFT | safety control thinner than the row | k-rel-different-ways' teacher note (each partner on their own marked spot, jump and land on it, no touching) appears only as "jumping kept to a marked spot" in Check set adds; the safety cell says only cleared space, soft shoes, no pushing | Add "each partner on their own marked spot, no touching" to unit 5's movement-game line |
| frame.md:150 | SOFT | safety control thinner than the row | g1-rel-teamwork's note (precut strips, or cut on the table before a partner holds them) is reduced to "Child-safe scissors only" | Add the precut-strips option |
| frame.md:153, 155 | SOFT | safety control thinner than the row | Unit 10 leaves out the row's "view the crossing sign from inside the grounds or use a picture". Unit 12 leaves out "no cleaning chemicals" and the indoor alternative (line 22 does carry the chemicals rule) | Add the missing clause to each unit's teacher notes |
| frame.md:212 | SOFT | precision | The core check weeks given (kindergarten 14 to 18; grade 2 14 to 20 and 28 to 32) are wider than `frame.py calendar` (kindergarten 14 to 17 and 29 to 32; grade 2 14 to 16, 18 to 20, 28, 29, 31, 32). The SEL check weeks are clear either way | Quote the calendar's weeks |
| frame.md:160 | SOFT | wording | Unit 17 says health grade 2 unit 15 (weeks 19 to 22) runs "just before"; the two overlap in weeks 21 and 22 | "just before and alongside" |
| frame.md:9 | SOFT | completeness | Units that take set-up from the 13 minutes are listed as 1, 5, 7, 12 and 18; unit 10's school walk is not listed | Add unit 10 |
| frame.md:132 | SOFT | completeness | Models carried leaves out unit 5's retrieval of the feelings faces | Add unit 5 to "Used again here" |

Counts: 5 FIRM, 8 SOFT.

For the layer above:
- data/progressions/sel.csv k-soc-read-feelings notes (SOFT): "in photos of invented children" should become "in drawn pictures of invented children" (a photo needs a real child, and the frame already says drawn).

For the layers below:
- The scope and sequence and unit plans should use health grade 1's refusal words as "say stop, move away, tell" (not the grade 2 second push) and PE K unit 5 for the "pick one" retrieval. I did not open them to check whether they repeat the old wording.

Checked:
- frames.csv: 18 units, 192 days, 20 minutes, 2 per week, 96 weeks (3 x 32), year. Course-list rows: grade:K|1|2. Each year is 60 unit sessions plus 4 check sessions = 64.
- Unit days: K 8+12+8+8+12+12; grade 1 8+8+11+11+11+11; grade 2 8+11+11+8+11+11. Every unit's session range and week range agrees at 2 sessions a week. Check sessions: K 21/22 (week 11) and 51/52 (week 26); grade 1 17/18 (week 9) and 52 (week 26)/53 (week 27); grade 2 20 (week 10)/21 (week 11) and 52/53 (weeks 26 and 27). Leave-out day refs (23, 26, 31, 21) fall inside their units.
- Short path: K 4+6+4+4+6+6+2 = 32; grades 1 and 2 4+5+5+5+5+6+2 = 32. Mid-year check in session 10 and year-end in session 26, both off health's week 11 checks.
- Groups: every unit's group counts sum to its sub-skill count, at most three new per Understanding, and unit 2 group 3 (four) takes the twelfth session.
- All 120 owned rows are placed exactly once, in the right year, matching the STANDARD section 3 grid. There are no intra-grade assumes. Every model_in (talk turn card, feelings faces, calm-down, stop-think-choose, goal steps, meter, I-statement) is made earlier or earlier in the same unit.
- Inside the band: all 40 three-year chains match. Handed on: all 40 g3 rows assume the named g2 row, and the grade 3 unit numbers match the g3 notes.
- Standards: every CASEL code named exists in casel-5.txt. Owned standards cells equal the non-~ codes of each unit's rows (plus AASL.V.D.1, V.D.2 and III.D.2 in units 14, 17 and 18). "Begun here" lists equal the ~ codes.
- Costs: printing per year K $57, grade 1 $59, grade 2 $58, plus $15 and $6 one-time = $21.
- Cross-subject ids exist in the ela, social-studies, math and health progressions. Health K to 2 unit numbers and weeks (K units 2, 3, 4; G1 units 7, 9, 11; G2 units 14, 15) and health check weeks match the health frame. PE G1 unit 11 (weeks 14 to 17), G1 unit 14 (weeks 29 to 32) and G2 unit 16 (weeks 5 to 8) match the PE frame and scope.
- Sensitivity and safety controls match the rows and STANDARD section 5: invented cases, the teacher or a card plays the pressure, health's disclosure steps, no clinical words, SA7 and SA9 never recorded, SA6 on a neutral trait, SO6 playground only, families of every kind. The CPSC handbook URL is publication 325. Acchi muite hoi follows jan-ken.

Not checked: scope and sequence, days.csv, unit plans, days. I did not reopen the Ampe or Japan Foundation web sources.

## Fixed and re-checked
1. Opening length (lines 147, 150): unit 4 now reads "open the unit in the session opening." and unit 7 reads "\"I saw you ___\" in the session openings."
2. Health grade 1 refusal words (lines 152, 222): now "the refusal opens with its \"say stop, move away, tell\" as retrieval" and "SEL opens with its help-steps and \"say stop, move away, tell\" and adds sizing and the I-statement".
3. Calendar path (lines 214, 232): "docs/courses/CALENDAR.md".
4. PE world games (lines 238, 251): the PE row now reads "PE G1 unit 14, weeks 29 to 32 (games from many places: Mugunghwa from Korea, Doña Blanca from Mexico) | No game repeats: PE's picks avoid Ampe and acchi muite hoi". For the lead 5 now reads "PE G1 unit 14 plays games from Korea and Mexico, so Ampe does not repeat (done);".
5. PE kindergarten pick step (lines 149, 236): "PE kindergarten unit 5 (weeks 19 to 24) have already had children pick one thing to work on" and "PE K unit 5, weeks 19 to 24 (pick one station to try today)".
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:social-and-emotional-learning-grades-k-to-2": {"docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md": "03f53372b6fe235c"}} -->
