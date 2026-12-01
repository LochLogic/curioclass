# Key read, recheck 3: social studies kindergarten unit 2 (2026-12-01)

Run: social-studies-kindergarten-u02-20261201-4. Items: 4 (s02-E1, s02-E4, s02-E5, s02-E6). Solved cold: 4. Exposed: 0. Unsolved: 0.
Directions file: _scratch/keyread/directions-social-studies-kindergarten-u02.md (sample class records for Child A).

Result: fail. Two items keep a blocking fault (s02-E4, s02-E5).

## Exposure

None. No page shown before reveal printed an answer, and reveal listed no held pages.

Project files opened before reveal: docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv, and these pages through `keyread.py view`:
- u02-4/d018.md (`--for s02-E1,s02-E4,s02-E5,s02-E6`)
- u02-4/readaloud-puppet-basket.md (`--for s02-E4,s02-E5,s02-E6`)
- u02-4/cards-response-rows.md (`--for none`, then `--for s02-E4,s02-E5`)
- u02-4/d017.md, u02-4/pictures-rhythm-sticks.md, u02-1/cards-class-jobs.md, u02-1/d011.md, u02-1/d012.md, u02-2/d013.md, u02-2/d014.md, u02-3/d015.md, u02-3/d016.md, u02-4/d019.md (all `--for none`)

The helper folder was not used. The script that saved answers.csv lived in the session scratchpad, outside the project.

After reveal: reveal.md, AGENTS.md, and line searches of data/plans/social-studies-kindergarten/items.csv (rows 42 to 49), courses/social-studies-kindergarten/u02-4/cards-response-rows.md and courses/social-studies-kindergarten/u02-4/d018.md.

## Item by item

### s02-E1 (class job, observed): match, small faults only
My answer: J1 (day 13) and J2 (day 16) are two finished, respectful occasions inside days 13 to 17. Day 12 is practice. Spoken: names the paint cups job, who counts on it, what finished looks like. This matches the key's three steps.
- Small (data, items.csv line 42, answer column): the answer says "with access supports recorded", but no step scores it and the stem does not ask for it. Change "Dated notes of the job finished on two occasions, done respectfully, with access supports recorded." to "Dated notes of the job finished on two occasions, done respectfully."
- Small (data, items.csv line 42, stem): the stem ends with an internal note, "The library shelf example is scored separately (s02-E1b, s02-E1c), not here: a child agrees to put the borrowed class library books back on the low shelf." Item ids and a second job's example in the teacher's stem can be misread as part of the task. Delete that sentence; the separate items already carry it.
- Note: the sample gave no record of Child A's spoken answers. I wrote what a strong child would say, as the open-task rule allows. The spoken step was not checked against sample records.

### s02-E4 (fair, caring, responsible, in charge, putting right): answers match, BLOCKING fault in scoring evidence
My scenes: fair 3, caring 2, responsible 5, in charge 1, putting right 3, with scene 4 (Bo) as another caring answer. The key accepts the same, and its "a different actor ... also counts" covers my alternates.
- **Blocking (page, courses/social-studies-kindergarten/u02-4/cards-response-rows.md line 14; data, items.csv line 47 steps).** The stem asks "Who is fair?" and "Who puts an unfair thing right?", but d018.md line 27 records only a token on a scene, collected and marked later. Scene 3 shows Pat, who stepped to the front out of turn, as well as Mo, who sets it right. A child who means Pat (wrong) puts the token on scene 3 and earns the step for both rows. Scene 4 (Pat and Bo) has the same problem. Line 14's claim that "a mark on a scene shows which actor the child means" is true only for scene 2. A wrong answer is marked right.
  Replace line 14's last sentence with: "Scenes 1, 3 and 4 show more than one child. When a child marks one of these, ask "Who?" and write the first letter of the name the child says beside the token." Then change the step in items.csv line 47 from "marks a fitting scene in the fair row and in the putting-right row (Mo, scene 3, meets both)" to "marks scene 3 in the fair row and in the putting-right row and names Mo (Pat does not count)". Also change the sentence "The teacher writes the child's name in the top corner, and the sheet carries nothing else." on line 12 so that it allows the letter.
- Small (data, items.csv line 47): the fair row and the putting-right row have the same answer (Mo, scene 3). It is scored once, so nothing is scored twice, but the fair row adds no evidence. It could point to a separate fair act in a later version of the story.

### s02-E5 (rule made, rule followed): answers match, BLOCKING give-away
My answer: scene 6, the class agrees; scene 7, Kim follows. This matches the key.
- **Blocking (data, items.csv line 48, stem).** "Using the last two story pictures, ask" tells the teacher to narrow the choice to scenes 6 and 7, but the response sheet (cards-response-rows.md line 10) and d018.md line 27 have the child choose from all seven scenes. That gives two printed forms of one item, and the stem form leaves only a two-way choice for two rows, which gives the answer away. Replace with: "Using the response sheet, ask one row at a time: Where is a rule made? Where is it followed? Who does each?"
- **Blocking (page, cards-response-rows.md line 10).** The row 6 prompt picture is "two hands raised together (a rule made)", and scene 6 is the only scene drawn as "children on the rug, hands raised". A child can match the pictures without knowing what a rule is. Change "two hands raised together (a rule made)" to "a speech bubble over a small group with a tick (a rule made)".
- Small (data, items.csv line 48): with all seven scenes in play, scene 1 (Teacher Lena says where the stage goes, then Pat does it in scene 4) is a direction from the person in charge, not a class rule. That reading fits the key. If the team wants a teacher's direction to count as a rule at kindergarten, the key needs to say so. I left this as small.

### s02-E6 (spoken claim): matches with one small gap
My answer gave a claim and supporting evidence, but no spoken "because" link. The key's third step is "because linking them". d018.md line 70 prints the frame "I think ___, because ___." and line 62 says "Expect: a claim and a because", so the routine asks for the link. The stem itself does not.
- Small (data, items.csv line 49, stem): change "Ask: How can each of us help our class? Show something in a story or on our chart that supports your answer." to "Ask: How can each of us help our class? Say "We can ___, because ___," and show something in a story or on our chart that supports it."
- Small (data, items.csv line 49): the code "~D4.1.K-2" has a leading tilde. Check that this form is intended.
- Note: d018.md line 39 has each child answer only one of s02-E1b/E1c, s02-E2 or s02-E6. Not every child is asked s02-E6 on day 18. This read did not check whether that is intended.

## My own errors, unsolved items, what I did not check

- My s02-E6 answer left out the "because" link (see the small fault above). No other errors. Nothing unsolved.
- Not checked: source rows and facts (not a full read), ledger reuse (rule 4), wrongs.csv beyond what reveal showed, the day 19 retry pages, and the pictures themselves (none are drawn yet; I judged from the art notes).
- No rule broken. No command was denied.
