# Key read: social studies grade 2, unit 7, item s07-E19 (desk 3)

Reader: Claude, 2026-12-08. Cold key read of one named item. I did not write, read, review or fix any part of this unit before.

## Run

- Run: social-studies-grade-2-u07-20261208-7
- Items: 1 (s07-E19). Solved cold: 1. Unsolved: 0.
- Directions file: docs/pipeline/directions/social-studies-grade-2-u07.md (with a made-up sample entry, labeled as a sample for checking keys only).

## Exposure

None. Project files opened before reveal: the job file, packet.md, answers.csv, and, through `keyread.py view --for s07-E19`,
courses/social-studies-grade-2/u07-1/packet-norway.md, courses/social-studies-grade-2/u07-4/d092.md,
courses/social-studies-grade-2/u07-3/blank-display-sheet.md and courses/social-studies-grade-2/u07-3/blank-claim-frame.md.
AGENTS.md was read after reveal.

## My answer and the key

My answer (as the sample child): one change, "Fact 1 is not what my page says; change it to: Fish come from the water," with
the other boxes judged right against the Norway packet, Land and Work page. The key accepts either "right" or one thing to
change, judged by the teacher, with "I watched Mo's screen" as the wrong answer. My answer earns credit under the key. Saying
"right" would also earn credit, and that is fair too: the directions say the child gave each box in their own words, so
"Many people fish in the sea" may be what this child said from their card. No mismatch between my answer and the key.

## Faults

No blocking faults.

Small faults:

1. **No reference for "right."** Item s07-E19. The key's answer line describes the evidence (the child's own entry, checked
   on the rotation sheet) but not what the child checks against. A child who says "right" to a screen the adult mistyped
   earns the same credit as one who catches it. Small, not blocking: the item scores the child's presenting check (D4.3),
   the teacher judges it at the device, and no printed answer is marked wrong. Suggested change: add to the steps
   "checks each box against their claim card" so the teacher knows what a real check looks like. Stage: data (items.csv
   key or steps).
2. **Key and teacher page describe the day 92 turn differently.** Item s07-E19. The key says the fourteen day 91 children
   are scored on "their next entry, made in a second short turn on day 92"; the teacher's words (quoted in the directions)
   say the second turn is to "check their own entry, say right or direct one change." Suggested change: make the key say
   "their own entry, checked again in a second short turn on day 92." Stage: data (key wording).
3. **Fifteen seconds is tight.** Item s07-E19. A grade 2 child reading five boxes (one a full claim sentence) and deciding
   in about 15 seconds is a squeeze. It does not stop the task, since the adult can read the boxes aloud, but the
   directions do not say the adult does. Suggested change: in the day 92 teacher page, say the adult reads the boxes aloud
   if the child asks. Stage: page (d092 teacher page).
4. **Sample answer leaves out the label box.** The sample "Right, that is my claim and my two facts." skips the source
   label. Wording only. Suggested change: "Right, that is my claim, my two facts and where they came from." Stage: data.

## What I did not check

- Step 6 checks (reuse ledger, source rows, held passages) are for full reads only; this was a named-item recheck.
- I did not see the child's claim card (not part of the sample), so I judged the sample entry against the source page.
- I did not log the small faults with `plan.py defect`: my job file lets me run only keyread.py commands, so the lead
  logs them.

## Rules broken

None that I know of.
