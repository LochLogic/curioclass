# Key read recheck 1: social studies kindergarten, unit 3 (2026-12-01)

Reader: a fresh, blind Claude worker that had not written, read, reviewed or fixed any part of this unit. Brief: docs/pipeline/briefs/key-read.md, Parts 1 and 2. This is a recheck, so step 6 (full reads only) was not done.

## Run

- Run: social-studies-kindergarten-u03-20261201-2
- Items: 34 (s03-X20, X21, X21b, X24, X24b, X25, X25b, X25c, X25d, X26, X27, X28, X28b, X28c, X30, X30a to X30e, E1, E2, E2b to E2e, E3, E3b, E4, E4c, E4b, E5, E6, E7)
- Directions file: _scratch/keyread/directions-social-studies-kindergarten-u03.md (sample class records for Child A, labeled "Sample for checking keys only. Not class results.")
- Solved cold: 34 of 34. E3, E4, E4c, E4b and E6 were solved from the directions' sample records only, as the brief allows.
- Unsolved: none.

## Exposure

None. No page showed an answer before reveal. The `view` of response-rows.md stopped at Row 7; I learned only after reveal (while finding line numbers) that the file holds a "## Key (teacher)" section, so I did not see it before my answers were locked.

Project files opened before reveal: docs/pipeline/briefs/key-read.md; the run's packet.md, answers.csv and a listing of the run folder (packet.md, answers.csv, run.json); and through `keyread.py view` only: u03-1/cards-exit-20-21.md (--for X20, X21, X21b), u03-3/cards-exit-24-26.md (--for X24 to X26), u03-4/cards-exit-27-28-30.md (--for X27 to X30e), u03-4/school-garden.md (--for E1, E3b), u03-4/response-rows.md (--for all E items), u03-2/two-world-maps.md (--for E2 to E2e), u03-4/maps-state-and-street.md (--for E6). Helper folder: _scratch/l87/tmp/social-studies-kindergarten-read-u3-r2/ (one fill script). CLAUDE.md was shown to me by the session, not opened.

After reveal: reveal.md, AGENTS.md, grep of data/plans/social-studies-kindergarten/items.csv for the faulted rows, and greps of u03-4/cards-exit-27-28-30.md, d027.md, d028.md, d029.md and response-rows.md to settle differences and find line numbers.

## Blocking faults

1. **s03-E2c (data, items.csv line 87; page, response-rows.md line 46).** The question asks "What can you see on the flat map that the globe does not show at the same time?", which asks for something seen. The key accepts only a property: "The globe is round and must be turned; the flat map shows all the land at once", step "round and turned, or flat and all at once". The plainest right answer, naming or pointing to land or water on the flat map that is on the hidden side of the globe turned to Africa (for example the land across the ocean), is not in the key, so a teacher following the steps could mark it wrong. "The globe is round and must be turned" also does not answer the question as asked.
   - items.csv line 87 answer, replace with: "Names or points to land or water on the flat map that is on the far side of the globe and hidden now, or says the flat map shows all the land at once while the globe must be turned."
   - steps, replace with: "names or shows something on the flat map that the globe hides on its far side, or says the flat map shows it all at once"
   - response-rows.md line 46, Row 2, after "spread out from the round one;" add: "the flat map shows land and water that are on the globe's far side, all at once;"
   - Stage: data (key) and page key.

## Small faults

2. **s03-X27 (page, cards-exit-27-28-30.md line 16).** Two printed forms: the card says "**Mark:** circle the street, then the state", while the stem, the key and d027.md line 37 say a token on each strip. Scoring is unlikely to change, since a circled strip is still the right strip, so small. Replace with: "**Mark:** put a token on the street strip, then on the state strip." Stage: page.
3. **s03-X20 (data, items.csv line 62).** "Circles the child in the striped shirt, in the middle" and the step "circles the child in the middle": with four things in a row, the striped child is third, not in the middle. Replace the answer's first sentence with "Circles the child in the striped shirt, between the drum and the easel." and the step with "circles the striped-shirt child, between the drum and the easel". Stage: data.
4. **s03-X25b (data, items.csv line 70).** "The block is where the tree is, beside the window": every block is beside the window, so "beside the window" does not tell the tree's block apart. The step ("says the block is where the tree is") still scores fairly. Replace the answer's first sentence with "The block is in the tree's place, at the left, where the tree is in the window view." and the first sample with "That block is the tree because it is at the left, where the tree is." Stage: data.
5. **s03-E4b (data, items.csv line 94).** The step "a labeled place with no marks for zero, said to mean none counted" reads as always required, but the stem asks it only "If a place has no marks". A class whose graph has no zero row could lose a step it was never asked. Replace with "if the record has an empty labeled place, says it means none were counted". Unsure it would change a real score, so small. Stage: data.
6. **s03-E5 (data, items.csv line 95; page, response-rows.md line 34).** The key scores "shown with help" when the child sees a picture of the state's outline, but Row 5 supplies no outline picture. Add to Row 5, after "rereads on request.": "Have a picture of Ohio's outline ready for a child still learning the state's name; pointing to it while you say the name is shown with help." Stage: page.
7. **s03-E6 (data, items.csv line 96).** Three printed forms of the help: the stem says "if a reduced set of labeled locations is offered, record that help", while the key and response-rows.md line 38 say the child points to the state's name card as the teacher says it. Replace the stem's last sentence with "Read the labels. A child still learning the state's name may point to its name card as you say it: record shown with help." Stage: data.
8. **s03-E7 (data, items.csv line 97).** The step "because linking them" could fail a full reason joined by "so" (my own answer used "so"). Replace with "because, or so, linking them". Stage: data.
9. **response-rows.md lines 44 to 46 ("## Key (teacher)").** The key for rows 1 to 7 sits in the same file as the per-child response rows, and d029.md line 6 hands "response rows (rows 1, 2, 5 and 6 of response-rows)" to each child. If the printed child copy carries this section, it gives away E1, E2 to E2c, E5 and E6. `view` hid it, so the build may also drop it; I did not check the build, so small and unsure. Suggest moving the section to a teacher-only file, as with key-exits-24-26.md, for example `key-response-rows.md`. Stage: page.
10. **s03-E3 (data, items.csv line 90).** The wrong sample "The triangle is a real school building" is about School Garden, not the child's own map. Replace with "The little picture on my map is the real place, you can go inside it." (matches wrong answer C). Stage: data.
11. **s03-E4 and s03-E4c.** E4's step "placed where it was seen" and E4c's "how the drawing matches the model and the place" both mark down a misplaced feature, so one error may cost two steps. Small: consider E4c scoring only the child's spoken match. Stage: data.

## Mismatches that were my error

- s03-E7: my sample answer linked claim and detail with "so", not "because" (see fault 8).
- No other mismatch with a key; every other answer matched its key and steps.

## Not checked and rules

- Step 6 (rule 4 reuse, source rows, held passages) was not done, since this is a recheck.
- I did not check whether `lesson.py build` drops the "## Key (teacher)" section of response-rows.md (fault 9).
- No sources opened.
- Conflict noted: the brief says an unsure fault is blocking; the lead's job told me to list an unsure fault as small with its reason. I followed the lead's job for faults 5 and 9.
- No rule broken that I know of. No git, no record, settle or accept, no edits outside the run files, the helper folder and this report.
