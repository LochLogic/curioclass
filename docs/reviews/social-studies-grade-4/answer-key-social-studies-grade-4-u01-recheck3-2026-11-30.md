# Cold recheck 3: social-studies-grade-4 unit 1, seven items (November 30, 2026)

- Run: social-studies-grade-4-u01-20261130-4.
- Items: 7. All 7 were solved before reveal. For s01-A4b and s01-A4c-interpretation, I first solved the items they score. Those solutions are model answers, not student work.
- Four items matched with no fault: s01-X10, s01-A2b-county, s01-A4b, s01-A4c-interpretation. Three items have faults: s01-A4a, s01-A4c, s01-A2b-province.

## Exposure

None.

The command output for d010 was too long, so it was saved to a file. I read that saved copy with a filter that hid the long outline data. I saw Side 2's index, which the item tells students to use. It is not the key.

Opened before reveal:

- the brief (RECHECK.md), packet.md and answers.csv. CLAUDE.md was loaded for me automatically. I did not open AGENTS.md or any other document.
- using `view`: u01-3/d010.md, and in u01-4: assessment-c.md, assessment-d.md, assessment-inset-card.md, assessment-location-index.md and assessment-e-f-g.md
- all eight pictures on those sheets: four on d010, and one each on the C, D, location-index and E/F/G sheets. The inset card has no picture.
- my own fill script, _scratch/l87/tmp/social-studies-grade-4-recheck-u01/fill.py

I first viewed two sheets with `--for none`. E/F/G was only a look, and no item here uses it. The location index prints as "D supplement". I viewed it again for A4a, A4b, A4c and A4c-interpretation, because a student may take a detail from it. My answers do not use it.

After reveal I opened reveal.md and parts of two day pages. On d015.md I read the timing and setup, to judge A4c's time and suggest a change. On d010.md I ran one search for X10 and the word "minute".

## Faults

### s01-A4c (three faults)

1. **Not enough time.** An average grade 4 student could not do this in two minutes. They must read three sentences, choose a reader, make up a question, check a map and write about 25 words. The key's sample is about that long. At 8 to 12 words a minute, writing it takes two to three minutes before any thinking time. That rate is my estimate. I did not test it or look it up.
   **Space:** three lines just hold the key's sample. My own answer is about 40 words and would probably not fit. A student with large handwriting needs a fourth line.
   **Change:** give it five minutes and four lines. Day 15's 40 assessment minutes are all used, and A4a's eight minutes are already tight for the key's answer of more than 50 words. So move s01-A4c and s01-A4c-interpretation to the start of day 16, with sources C and D. Taking the time from A4a would hurt A4a. I did not read day 16, so the lead must check that it has room and that students get A4c before any feedback. If the items stay on day 15, take the three extra minutes from somewhere other than A4a.
2. **The key's answer does not answer its own question.** The researcher asks where the desert is. The answer says only, "Map C's dots show where it is." A student who wrote that would not have said where.
   **Change:** in the answer and the matching sample, use: "Map C's dots show it is southwest of the Appalachian Mountains." On Map C, label 5 is southwest of label 4. The other sentences can stay.
3. **The scoring asks for something the stem does not.** The step says "Names a needed map and its relevant detail." The stem asks for a detail from Map C or D, but never asks the student to name the map.
   **Change:** make the step "Answers the question with a relevant detail from Map C or D. The student does not have to name the map." In wrong answer M's note, change "needed map" to "relevant map detail".

### s01-A2b-province (two faults)

1. **The key describes something Map D does not show.** It says "D's gray province area lies inside Canada's country boundary." The gray shape is in its own box, inset a. Only dot a is inside Canada on the main map.
   **Change:** make the answer "Manitoba is a province, not a country. Map D shows inset a in gray, which means province. Dot a is inside Canada."
2. **The scoring can be read as needing Canada, but the stem does not ask for it.** "It is a province because D shows it in gray" answers the stem. The step scores "the mapped Manitoba division within Canada", and both the answer and the full-credit sample name Canada. A teacher could mark the shorter answer down.
   **Change:** make the step "Says Manitoba is a province and gives one Map D reason: gray means province, or dot a is inside Canada. Either reason is enough. Accept equivalent wording."

The full-credit sample is more than 90 characters and is unlikely to fit on the one line given. A short gray-only answer should fit. If Canada stays required, the stem must ask for it and the student needs a second line.

### s01-A4a (scoring overlaps s01-A4b)

A4a scores "the claim about the visitor's use, the reasoning and the limit." A4b scores the details and how both are linked to the claim. Those links are the reasoning the stem asks for. A student who gives a claim, two details and a limit, but no explanation, could lose credit in both rows. The steps say not to double count, but they never say what reasoning A4a scores apart from those links.

**Change:** make A4a's first step "Score only the claim about the visitor's use and the limit here. Score the details and how they support the claim in A4b." Make the same change to wrong answer N's note. Move wrong answer H ("no mapped evidence") to A4b. On day 15, change "Score claim/reasoning once and multiple-source support once" to "Score the claim and limit once (A4a), and the details with their links once (A4b)." The stem can stay. A4b's own step already fits this split. If the lead wants A4a to keep reasoning, its step must say how that differs from A4b's links.

## Notes that are not faults

- **s01-X10:** my answer matches the key. S is in northwest Mexico, and B is at the east side of the inset. The letters are the first letters of the names, so a student could circle the right dots without the index. The main map also has a U dot, but the inset has only B. The item still tests locating, which is the day's goal, and it scores no categories. Side 1's goal line also mentions categories, but this exit does not test them.
- **s01-A2b-county:** my answer matches the key. The key needs only what the inset shows. Its two-sentence answer may run past the one line. "It is part of a state, like Dane County" should fit.
- **s01-A4b:** my answer matches the key. The A4a stem asks for both details and both explanations.
- **s01-A4c-interpretation:** my answer matches the key. The teacher compares the two uses, so the student does not write a comparison. A student who runs out of time on A4c also loses this row. Fixing A4c's time fixes that.

## My errors, unsolved items and limits

- My own wrong answers: none. Unsolved: none.
- **How I filled in answers.csv:** the brief says to fill it in one item at a time. I wrote a separate answer for each item, but one script with Python's csv module saved all seven in one run, one row at a time. This did not follow the one-at-a-time step as written. I wrote A4a and A4c before the two rows that score them.
- **Other broken rules:** none that I know of. The permission check blocked no commands. My first try at saving this report failed on a shell quoting error, so I saved it another way. That failed command wrote nothing and did not run `close`.
- **Not checked:** printed page size or real line width (I judged space from the page code and answer lengths), day 16, key-15.md, the other items on day 15, the rest of unit 1, sources, reuse, the gate, and the sensitivity read for the Hualapai lands inset (s01-X3b). I did not check the content of Card H, which shares a sheet with the Madison inset.

## Lead check (November 30, 2026)

- **A2b-province:** the answer now gives two map reasons, and either one is enough.
- **A4a and A4b:** A4a scores the claim and limit. A4b scores the details and how they support the claim. Wrong answer H
  moved to A4b, and both versions are raised.
- **A4c:** now asks for a question C or D can answer, its reader and why the answer matters. It has three minutes. Q1 is
  now 10 minutes and Q4 is 11. Nobody has timed this. A4c-interpretation's answer now says "to find a desert".
- The unit plan still had A4c's old task and two minutes. It now matches.
- A new reader must solve A2b-province, A4a, A4b, A4c and A4c-interpretation. A4b must be named, because keyread does
  not list it as unread.
- **Open:** the Hualapai lands inset (s01-X3b) still needs its sensitivity read. The unit cannot pass until that is done.
