# Key read recheck 4: social studies kindergarten unit 2 (2026-12-01)

- Run: social-studies-kindergarten-u02-20261201-5
- Items: 2 (s02-E4, s02-E5). Solved cold: 2. Unsolved: 0.
- Directions file: _scratch/keyread/directions-social-studies-kindergarten-u02.md
- Result: fail (two items keep a blocking fault).

## Exposure

None. Files opened before reveal: docs/pipeline/briefs/key-read.md, the directions file above, the run's packet.md
and answers.csv, and through `view --for s02-E4,s02-E5`: courses/social-studies-kindergarten/u02-4/cards-response-rows.md
and courses/social-studies-kindergarten/u02-4/readaloud-puppet-basket.md. CLAUDE.md was loaded by the session itself.
No helper folder was made.

## Comparison

- s02-E4: my cold answer matches the key in every row (fair Mo, scene 3; caring Rae, scene 2; responsible Jo, scene 5,
  with Pat and Kim allowed by the key's "a different actor ... also counts"; in charge Teacher Lena, scene 1; putting
  right Mo, scene 3).
- s02-E5: my cold answer matches the key (made: the class, scene 6; followed: Kim, scene 7). I also noted scene 1 and
  scene 3 as possible second answers; see fault 3.

## Faults

### 1. Blocking, s02-E4: the in-charge row records no name, and its scene holds two actors

The stem says to ask "Who?" for each row. The response sheet asks "Who?" only in the fair, caring, responsible and
putting-right rows, and the day page asks it in no row. Scene 1 shows Teacher Lena and Pat together, so a token on
scene 1 from a child who means Pat (told to set up the stage, not in charge) is scored as right. A teacher reading the
three printed forms gets three different instructions. Stage: page (sheet and day page).

- courses/social-studies-kindergarten/u02-4/cards-response-rows.md line 10: replace
  `In the fair, caring, responsible and putting-right rows, the teacher asks "Who?" and writes the first letter of the name the child gives beside the token.`
  with
  `In every row, the teacher asks "Who?" and writes the first letter of the name the child gives beside the token (C for the class).`
- courses/social-studies-kindergarten/u02-4/d018.md line 31: replace
  `Ask: Who is fair? Caring? Responsible? In charge? Who puts an unfair thing right? Then [[s02-E5]]: Where is a rule made? Where is it followed?`
  with
  `Ask: Who is fair? Caring? Responsible? In charge? Who puts an unfair thing right? After each, ask "Who?" and write the first letter of the name beside the token. Then [[s02-E5]]: Where is a rule made? Where is it followed? Who does each? Write the first letter beside each token (C for the class).`

### 2. Blocking, s02-E5: the "names who does each" step has no prompt on the day page and no record on the sheet

The key's third step is "names who does each". The day page (d018.md line 31) never asks "Who does each?", and the
sheet (line 10) keeps no name in the two rule rows, while marks are judged later from the sheets. The step rests on
nothing the teacher is told to ask or keep. The same two replacements as fault 1 fix it. Stage: page.

### 3. Blocking (unsure, so blocking), s02-E5: the key has no rule for a second fitting scene

Unlike s02-E4, the E5 key accepts only scenes 6 and 7. Scene 3 shows a standing rule ("The turn line moves up one
place each show") being followed when the line turns so Sam goes next, and scene 1 shows Teacher Lena setting where
the stage goes and who sets it up. A child who points to scene 3 for "followed" and says the line moves on could be
marked wrong. Stage: data (items.csv).

- data/plans/social-studies-kindergarten/items.csv line 48, s02-E5 answer: replace
  `The class agrees to put the puppets back. Kim does that. Both moments and actors identified, by pointing or explanation.`
  with
  `The class agrees to put the puppets back (scene 6). Kim does that (scene 7). Both moments and actors identified, by pointing or explanation. Scene 3 also counts for followed if the child says the turn line moves so Sam goes next. Scene 1 does not count for made: the teacher tells one child a job; the class does not agree a rule.`

  (If the lead prefers to accept scene 1 for "made", say so in the key instead; either way the key must decide.)

### 4. Small, s02-E4: two rows share one answer

The fair row and the putting-right row both land on Mo in scene 3, the only fairness scene. The key scores them as one
step, so nothing is scored twice, but the two rows test one judgment. No change required; a later story could give the
fair row its own scene. Stage: unit plan.

## Own errors, unchecked points, rules

- No errors of my own found against the key.
- Not checked: the pictures themselves (none were in the packet; I worked from the art notes), sources for the story
  (invented by Curio Class), the ledger and rule 4 (recheck, not a full read), and the other unit pages.
- After reveal I opened AGENTS.md, reveal.md, and searched d018.md, cards-response-rows.md and items.csv only for the
  lines named above. No rule broken.
