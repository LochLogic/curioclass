# Answer key recheck: grade 1 ELA, unit 2 (2026-12-22, second read)

Run `english-language-arts-grade-1-u02-20261222-6`. 10 named items. Read cold by Claude Opus 5.6.

Result: 4 solved cold (s02-A48, s02-A56, s02-A63v2, s02-A65v2), 6 unsolved, 0 exposed. No blocking fault found in the four solved items.

## Solved items

All four answers agree with the key. The key for s02-A65v2 now takes knee-deep or water, which were my two cold answers. The key for s02-A63v2 now takes the why of the tale as well as a lesson, which I also gave. s02-A56 scores what the stem asks for. s02-A48 matches card E.

## Unsolved

- **s02-P47-F, s02-P48-F, s02-P71-F, s02-P73-F, s02-P74-F.** The directions say to `view` a day page and use the sentence after the word Dictate. `view` prints only the student page of a day page, which has a blank line. The teacher's sentence was not shown, so there was nothing to solve. This is the second run to fail this way. It is a gap in the read setup, not a fault in the key.
- **s02-X62b.** The stem asks for a sentence "that uses the source line". That line is read in s02-X62a, which was not in this run, and the directions do not give it. It is "We see sunlight reflected by the moon." Also a gap in the read setup.

After reveal, not blind: the teacher sentences on day pages 47, 48, 71, 73 and 74 match the five keys word for word. The s02-X62b key now needs the source line, as its stem and steps do. These checks are not a pass for the six items.

What the next read needs: the five dictated sentences in its directions, and either s02-X62a in the run or its draft and source line in the directions. `keyread.py` turns away a directions file that prints a full answer of 5 words or more, and all five sentences are 5 words or longer. The lead has to decide how a dictated sentence may be given to a reader.

## Small

- **s02-A65v2** (item stage): fish, gate and door on page 4 are also things a child could touch, and the key does not say how to mark them. Suggested new stem words: `Put the hand on the word that tells what the Sun could feel on his legs, and say it.` Logged only: the listed answers are fair.

## Exposure and files opened

None exposed. Opened before reveal: KEYDELTA.md, KEYREAD-JOB.md, READER.md, the key-read brief, the directions, the packet, answers.csv, and the first 150 lines of AGENTS.md. Through `view`: texts/g1-u2-03; u02-4/d047 and d048; u02-7/d062 and topic-card-day62; u02-9/d071; u02-10/d073, d074 and d075. `view` refused u02-10/caption-card-e-day72. I read it after reveal: it has the unfixed lines only and gives nothing away.

## Not checked

The full-read checks (step 6), sources, art, and every item outside this run.

## My own slips

- I opened AGENTS.md (first 150 lines) and READER.md before reveal. The brief says to wait. Neither showed an answer.
- I read some files with `cat` in place of the Read tool, listed the run's files once, and put several `view` calls in one command.
- After reveal I used grep on the day pages and on scripts/keyread.py.
