STATUS: PASS
Line: unit library-and-research-skills-grade-1 1

The Unit 1 plan passes the contributor read. I read the plan with its data-rendered facts, the corresponding frame, scope and sequence and six day rows, the two grade 1 progression rows and their handoffs, and the library standard, approach and lens. The teaching sequence gives students practice and feedback on the two-box sheet and book choice, then an independent try without the skill card before the unfamiliar snail assessment.

| File and line | FIRM or SOFT | Kind | What is wrong | Exact fix |
|---|---|---|---|---|
| Unit 1 plan | | | No findings in the written plan. | |

Counts: 0 FIRM, 0 SOFT.

For the layer above:

- `docs/courses/library-and-research-skills-grade-1/frame.md:167` puts retrieval and the host cycle in the same day 2 clause. The unit row in the same frame and the day ledger put the card retrieval on day 2 and the inquiry cycle on day 4. Suggested wording for the Models carried cell: “Day 2 retrieves the four pictures in order. Day 4 runs the cycle on the host or stand-alone question.”
- The mechanical field 2 note rendered from `scripts/unit_skeleton.py` calls `~AASL.V.C.1` begun here and owned later. The frame's unit row and `k-wonder` in `data/progressions/library.csv` identify it as kindergarten-owned. The written plan treats it as review. In the renderer, distinguish a carried code with an owner in an earlier grade from one with an owner in a later grade.

For the layers below:

- The source set and other print pieces are specified for production. Credit the text and art, keep the detailed picture and both covers out of view until the assessment sheets are collected, and keep the lesson cases closed on paper. The sensitivity read still needs the finished cases and materials.

## Late leans

- `g1-story-or-fact-book` to `ela:e1-stories-and-information`, week 7. A just-in-time model is already on day 3. The teacher compares the two sunflower books before the child chooses on day 4.
- `g1-what-i-know` to `ela:e1-shared-research`, week 7. A just-in-time model is already on day 1. The teacher introduces the oral and drawn know and wonder sheet before practice on day 2.
- `g1-what-i-know` to `science:s1-parent-offspring`, week 24. The frame's bridge stands. Unit 1 uses shadows, trees or the closed sunflower set. The parents-and-young topic is available later for unit 4.

Checked:

- The generated Day list matches the starter's rows. The plan is UTF-8 with LF line endings and no starter markers. Day 1 holds the hook and model, days 2 and 3 retrieve kindergarten skills, and day 4 runs the inquiry without the skill card.
- For the snail sheet, the plain outline gives no creditable hidden fact. The two prompts elicit a fact and a question separately. On the cover strip, the guessable point carries one mark and the teacher separately looks for a reason linking the source to the question. Each miss example matches its error letter.
- Day 4 fits the 19 working minutes with 4 for the boxes, 2 for the choice, 4 for reading, 4 to check and draw, 3 for sharing and 2 for reflection. Day 5 uses 3 + 8 + 1 + 2 + 8 + 3 minutes, including a 30-child whisper walk at 15 seconds each. Day 6 uses 3 + 5 + 12 + 2 + 3 minutes and gives a parallel seated task during reteaching.
- The safety steps cover days 1 to 6. The sources are closed print cases, the chart is unnamed, corrections are private, and the note gives the adult's stop and disclosure steps.
- Checked the three standards cells, sunflower height, garden snail movement and trail, changing shadows and root anchorage at source. No factual teaching claim relies on memory. The revised continuum's exact grade 1 cells remain a browser check. Its online overview opened, and the frame records the earlier read of the band file. [Band file](https://slsa-nys.libguides.com/ld.php?content_id=48182680) · [Overview](https://nycdoe.libguides.com/c.php?g=895467&p=7009946).
- `python -X utf8 scripts/check_safety.py` passed. The runner owns the course gate.

Not checked: section plans, lessons and item files.

The read found 0 FIRM in the written plan. No fixes were needed after the final read.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS. The command exits 1 on the separate s02.md starter, outside this read.

<!-- read-hashes {"unit:library-and-research-skills-grade-1:1": {"docs/courses/library-and-research-skills-grade-1/s01.md": "813abc19aded9a6b"}} -->
