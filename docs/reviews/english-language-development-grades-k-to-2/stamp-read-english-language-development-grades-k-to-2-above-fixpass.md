STATUS: PASS
Line: delta for frame and ss english-language-development-grades-k-to-2, prog english-language-development 1 (layer-above fix from the unit 10 final read)

Why: the unit 10 final read (docs/reviews/english-language-development-grades-k-to-2/stamp-read-english-language-development-grades-k-to-2-s10-unit-final.md, FIRM "layer above, unfixed") found that days.csv 229, 234, 243 and 244, the frame's unit 10 row and the g1-sc-explain progression note describe a "make the drum louder" test and "rice jumping on the drum". The host, science grade 1 (days 31 and 32, s1-sound-vibrates), runs a different pair: a drum top tapped and left free or gently held (does holding it still stop the sound?) and sealed rice over a covered speaker. The ELD plan already used the host's tests; the layers above now say the same.

## Changes (exact string replacements, nothing else touched; quoting and column order kept)
- days.csv 229 goal: question now ("Does holding it still stop the sound?"); observations now (the drum top left free or gently held; rice on the covered speaker).
- days.csv 234 goal: "Compare the drum tapped and left free with the drum tapped and gently held, and say which kept sounding." (quoted, since it now holds a comma).
- days.csv 243 goal: photo pair now "(a drum top free or held after a tap; a toy seen and unseen in a box)".
- days.csv 244 goal: "say which try kept sounding" in place of "say which way worked better".
- frame.md unit 10 row: "(the drum top left free or gently held after a tap; opening the flap or shining a flashlight through a hole)" and "(a drum top free or held after a tap; a toy seen and unseen in a box)".
- data/progressions/eld.csv g1-sc-explain notes: "the drum top left free or gently held after a tap" in place of "two ways to make the drum louder". Notes only; what the row requires (standard, models, words, cross-subject) is unchanged.
- s10.md Day list rows 229, 234, 243 and 244 copied word for word from the new days.csv goals.

Checked: kindergarten unit 4 rows (days 98, 99, 106, 108, 112) and the frame's unit 4 row also say "worked better" about the K push and shade tries; those are right for their host and were left as they are. No other row of days.csv, the frame or eld.csv names the drum-louder test. The frame row keeps "to say which worked better" as its general description of comparing two tries (it also covers flap versus flashlight); not a fault. days.csv parses (11 cells per row); unitplan.py check: 0 failures over all 20 ELD K-2 units; chain lock: 0 refused.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| none | | | | |

Counts: 0 FIRM, 0 SOFT.

RIPPLE: yes. Unit 10 (s10.md Day list) follows the new goals and is filed with its own fix pass and re-check. Section plans and day pages for days 229 to 244 are not written yet; they follow the new goals when written.

<!-- read-hashes {"frame:english-language-development-grades-k-to-2": {"docs/courses/english-language-development-grades-k-to-2/frame.md": "776615ac4a5d04bc"}, "ss:english-language-development-grades-k-to-2": {"data/plans/english-language-development-grades-k-to-2/days.csv": "7b6dff465664d6bb", "docs/courses/english-language-development-grades-k-to-2/scope-and-sequence.md": "00427f4e43653254"}, "prog:english-language-development:1": {"data/progressions/eld.csv#1": "380ba3d3daa6cc14"}} -->
<!-- read-kind delta -->
