STATUS: PASS
Line: unit social-and-emotional-learning-grades-k-to-2 2

I read the rendered Unit 2 plan against the kindergarten progression, the grade 1 handoffs, the course frame and scope and sequence, days 9 to 20, the midyear check, and the SEL standard, approach and lens. The unit teaches and checks all eight kindergarten sub-skills at the pictured, one- or two-step depth. The rehearsal and read-aloud page use invented cases. The timed blocks fit 30 children in the 20-minute sessions.

| File and line | FIRM or SOFT | Kind | What is wrong | Exact fix |
|---|---|---|---|---|
| s02.md, day 18 Goal map | SOFT | Exit coverage | The exit draws out a start move. The center itself gives practice on working, tidying and voting. | In the section plan keep the center routines and add a brief exit about a different center's tidy or choice step if that is the step that needs more evidence. |

Counts: 0 FIRM, 1 SOFT.

For the layer above:

- In days.csv day 12, change “about 4 minutes with the retrieval item” to “about 4 minutes for the first model and practice.” Day 12 and all other Unit 2 rows have empty `retrieves` cells. The Unit 2 scope expressly says no retrieval from earlier in the course. The plan uses the four minutes for the new routine and brings it back within the unit after teaching it.
- The grade 1 days.csv rows for days 76, 83 and 94 name Unit 2 rows in `retrieves` but omit the branch for a school that left out kindergarten Unit 2. The bridge on day 73 covers the faces and calm cue. It does not introduce the work cue, tidy routine, choice phrase, start cue or feeling-to-event frame. Add a short substitute at each modeled step: on day 76 show the work cue, the two tidy pictures and a job choice; on day 83 show the one start signal; on day 94 give one pictured feeling and its cause. Where the earlier unit ran, keep the retrieval. Where it was omitted, leave the kindergarten skills unclaimed, as SEL STANDARD section 5.6 requires.

For the layers below: none beyond the optional exit change above.

Checked:

- Days 9 to 20, four Understanding, three Fluency, three Application, one Check and one Respond. The generated day list matches the starter byte for byte after line-ending normalization.
- Eight begun codes and their kindergarten limits. The day 19 page has eight prompts. The one calm-down rehearsal record spans days 18 and 19 and supplies the calm-down evidence for day 21, with disposal after day 22.
- Day 18 uses 4 + 2 + 6 + 5 + 3 minutes. Five groups of five fit the six-minute center block. Day 19 uses 4 + 3 + 10 + 3 minutes, including the remaining rehearsal group. Day 20 uses 4 + 13 + 3 minutes, including up to four three-minute response groups.
- Skill cues and withdrawal, adult-held upset roles, disclosure route, no personal prompts, access options, safe body routine, and family note in both languages. Finished illustrations, local reporting procedures and an independent translation check were unavailable at this layer.
- Checked the framework examples and reuse terms, the balloon image in the breathing reference, and the disclosure references. A federal reporting PDF opened and supports the reporting reference. The error examples are marked from memory. The plan relies on no source marked browser check.
- `unitplan.py check` passed s02.md. `check_safety.py` reported all tools clean. The runner owns the course gate.

Not checked: section plans, day pages, item pages or classroom trials.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none required by the contributor read. The draft checks had already caught the word cap and the missing look-fors label, both corrected before this read.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:2":{"docs/courses/social-and-emotional-learning-grades-k-to-2/s02.md":"ca5352b1f1d5bf25"}} -->
