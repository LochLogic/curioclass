# Key read recheck: social studies kindergarten, unit 2 (recheck 5), 2026-12-01

Run: social-studies-kindergarten-u02-20261201-6. Items: 2 (s02-E4, s02-E5). Solved cold: 2. Exposed: 0. Unsolved: 0.

Reader: a new Claude worker that has not written, read, reviewed or fixed any part of this unit.

## Exposure

None. Files opened before reveal:
- docs/pipeline/briefs/key-read.md (the brief)
- CLAUDE.md (shown by the session, two lines pointing to AGENTS.md and the handoff; AGENTS.md itself read only after reveal)
- _scratch/keyread/directions-social-studies-kindergarten-u02.md
- _scratch/keyread/social-studies-kindergarten-u02-20261201-6/packet.md and answers.csv
- `view ... courses/social-studies-kindergarten/u02-4/cards-response-rows.md --for s02-E4,s02-E5`
- `view ... courses/social-studies-kindergarten/u02-4/readaloud-puppet-basket.md --for s02-E4,s02-E5`

Helper folder _scratch/l87/tmp/social-studies-kindergarten-read-u2-r6/ was made and left empty.

After reveal I opened reveal.md, AGENTS.md, the day 18 page (courses/social-studies-kindergarten/u02-4/d018.md, through `view --for none` and then directly for the teacher page), a grep for "rule" in docs/courses/social-studies-kindergarten/s02.md, and rows 47 and 48 of data/plans/social-studies-kindergarten/items.csv (to give line numbers).

## Results by item

### s02-E4 (qualities): matches the key

My cold answer: fair, Mo (scene 3); caring, Rae (scene 2); responsible, Jo (scene 5); in charge, Teacher Lena (scene 1); puts an unfair thing right, Mo (scene 3). The key gives the same, and its closing line ("A different actor with a pictured action that fits the quality also counts") covers the second answers I noted cold (Bo holding the curtain for caring; Pat setting up as told, or Kim putting puppets back, for responsible). Wrong answer D and the samples fit. A teacher following the key would mark my work right.

### s02-E5 (rules): matches the key

My cold answer: rule made, scene 6, the class; rule followed, scene 7, Kim. The key gives the same and also accepts scene 3 for followed. Wrong answer E fits.

## Faults

No blocking faults.

1. **Small (s02-E5, key).** Scene 1 ("Teacher Lena says where the puppet stage goes ... She says who sets it up: Pat") can be read as a rule made by the person in charge, with scene 4 (Pat sets up the stage) as it being followed. The key neither accepts nor rules this out, so two teachers could mark it differently. I list it as small because the unit teaches the teacher's organizing as the in-charge quality and class agreement as rule making (s02.md, day 15 and 16 notes), the sheet's row picture is a speech bubble over a group, and the E4 row already takes Lena as in charge; I am not sure enough to call it a right answer. Stage: section plan / data. Change, data/plans/social-studies-kindergarten/items.csv line 48, answer column: append "Scene 1 (Teacher Lena says where the stage goes) is the in-charge moment, not a rule the group made: it does not count for made, and scene 4 does not count for followed."

2. **Small (s02-E4, key).** The first scoring step reads "names Mo for the fair row and for the putting-right row (Pat does not count)", while the answer ends "A different actor with a pictured action that fits the quality also counts." The two disagree for the fair row. No other scene pictures a fair act, so I see no score that changes, hence small. Stage: data. Change, items.csv line 47, answer column: replace "A different actor with a pictured action that fits the quality also counts." with "In the caring and responsible rows, a different actor with a pictured action that fits the quality also counts."

3. **Small (s02-E4 and s02-E5, day page, At home).** courses/social-studies-kindergarten/u02-4/d018.md lines 57 and 58: the at-home form tells the story and asks only "Who is responsible? Who is in charge? Where is a rule made?". Fair, caring, putting an unfair thing right and where a rule is followed are never asked, and the telling drops "Pat was first yesterday", so fairness cannot be seen. Those parts stay "not yet observed" and go to day 19, so no score is wrong, but there are two printed forms of the items. Stage: page. Change line 57 "Mo asks that Sam go first;" to "Pat goes to the front again, though Pat was first yesterday, and Mo asks that Sam go first;" and line 58 to: **Say.** "Who is fair? Caring? Responsible? In charge? Who puts an unfair thing right? Where is a rule made? Where is it followed? Who does each?" Expect: Mo; Rae; Jo; Lena; Mo; the class agreeing; Kim doing it.

4. **Small (s02-E4).** The fair row and the putting-right row rest on the same scene and act (Mo, scene 3), so the fair row adds no separate evidence. They are scored as one step, so nothing is scored twice. Stage: unit plan. No change required; a later story could give fairness its own scene.

## Checks

- Withheld pages: reveal listed none. The read-aloud is marked withheld until day 18 and is read to children that day, which is its use.
- The directions file holds class sample data for other unit 2 items (jobs, decisions); E4 and E5 do not use it. It prints no answer for these items.
- Day goal and standard: both items test MA.K.T1.3 parts as the section plan names them; words and length suit kindergarten (spoken, token on a picture).

## Own errors, not checked, rules

- No errors of my own found against the key.
- Not checked: other unit 2 items, the record sheet, the student page sketch side, sources and ledger (recheck only, so step 6 does not apply).
- Rule note: the brief says an unsure fault is blocking; the lead's job told me to list a fault I am unsure of as small with my reason. I followed the job for fault 1 and say so here. No command was denied. I ran no git and did not run record, settle or accept.
