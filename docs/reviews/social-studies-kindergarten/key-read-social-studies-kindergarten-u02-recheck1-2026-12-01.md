# Key read recheck 1: social studies kindergarten, unit 2 (2026-12-01)

- Run: social-studies-kindergarten-u02-20261201-2
- Brief: docs/pipeline/briefs/key-read.md, Part 1 and Part 2 (recheck, named items).
- Directions: _scratch/keyread/directions-social-studies-kindergarten-u02.md (sample class data for Child A).
- Items: 17 (s02-R11, X11, X11b, X12, X12b, X13, X14, X15, X16, X16b, X16c, X16d, E1, E3, E4, E5, E6).
- Solved cold: 14. Exposed: 2 (X11 full, X12 partial). Unsolved: 1 (X14, drawing part).
- Every locked answer agrees with its key. The faults below are in the keys, steps and pages, not in my answers.

## Exposure

- **s02-X11.** `view courses/social-studies-kindergarten/u02-1/cards-paintbrush-helper.md` (first run with `--for none`,
  then again with `--for s02-X11,s02-X11b`) printed the card's "Points" list, lines 14 to 17, with scoring notes:
  line 15 "The empty napkin basket (the job still needs doing)". I read it before solving X11.
- **s02-X12 (partial).** `view .../u02-1/cards-sorting-cards.md` printed line 16 "Picture C (not respectful)". It did
  not name the right picture, but it ruled out one of the three. Listed as exposed to be safe.

Project files opened before reveal: docs/pipeline/briefs/key-read.md; the run's packet.md and answers.csv; the
directions file (inside packet.md); and through `view`: u02-1 d011, d012, cards-class-jobs, cards-paintbrush-helper,
cards-sorting-cards, readaloud-job-left-unfinished; u02-2 d013, d014, cards-cushions-problem, pictures-cushion-puppets,
cards-count-plan-step, cards-class-problem-spots, pictures-paper-box-puppets; u02-3 d015, d016, cards-spare-apron,
pictures-class-book, readaloud-lion-and-mouse, readaloud-paper-workshop; u02-4 d017, d018, d019, cards-response-rows,
readaloud-puppet-basket, pictures-rhythm-sticks. I also checked that the helper path
_scratch/l87/tmp/social-studies-kindergarten-read-u2-r2/ did not exist, then made it.

After reveal I read AGENTS.md and reveal.md, and searched (grep, named files only) d011, d012, d014, d016, d017, d018,
cards-paintbrush-helper.md, cards-sorting-cards.md and data/plans/social-studies-kindergarten/items.csv (rows s02-E1,
E1b, E1c, and line numbers), to settle differences. I listed the u02-2 and u02-4 folders and data/plans/social-studies-kindergarten/.

## Blocking faults

1. **s02-X16 (data).** data/plans/social-studies-kindergarten/items.csv line 36, steps: "marks Teacher Okoro and says
   deciding for the group is the job". The stem only says "Mark: circle who is in charge", and d016.md line 49 asks for
   four marks with no "why" ("Right: Teacher Okoro is in charge"). A child who circles Teacher Okoro and says nothing
   would fail the step. Replace the step with: "marks Teacher Okoro". (Or, if the reason is wanted, add to the stem and
   to d016.md line 49: "Spoken: How do you know?")
2. **s02-X12b (page).** courses/social-studies-kindergarten/u02-1/d012.md line 43: "Right: every card put away, asks
   first, envelope ready." The key allows "asking or taking turns" and its full-credit sample is a child who takes turns
   saying "Your turn." A teacher following the page would mark that child wrong. Replace with: "Right: every card put
   away, the child asks, waits or takes turns and never grabs, envelope ready."
3. **s02-E1 (data).** items.csv line 42, step "dated notes show respectful treatment, such as asking before taking".
   The stem says two occasions "treating others respectfully" but the step does not say whether respect must be noted
   on both. With the sample, Child A has respect noted on day 16 only (day 13 note is silent), so two teachers could
   score Child A differently. My choice: replace with "dated notes show respectful treatment on each of the two
   occasions, such as asking before taking; a note that nothing disrespectful was seen counts".
4. **s02-E4 (data).** items.csv line 47, steps: "marks a scene that shows fairness or putting an unfair thing right |
   marks a scene that shows caring or responsibility | marks who is in charge". The stem asks five separate rows, but
   the "or" steps read as if one of two rows is enough. A child right on caring and wrong on responsible could get the
   step from one teacher and not another. Replace with: "marks a fitting scene in the fair row and in the
   putting-right row (Mo, scene 3, meets both) | marks a fitting scene in the caring row and in the responsible row |
   marks who is in charge". If one row of each pair is meant to be enough, say so in the step instead.

## Small faults

- **s02-X11 (page).** cards-paintbrush-helper.md holds "Exit card 11: the snack helper"; the file name and d012.md
  line 6 ("the paintbrush helper card from day 11") do not match the card (d012.md line 23 says "snack helper card").
  Rename to cards-snack-helper.md and change d012.md line 6 to "the snack helper card from day 11". Lines 15 to 17 put
  scoring notes in the card source; move "(the job still needs doing)" and the two "does not meet" notes to the key.
- **s02-X12 (data).** The key covers only Picture A; a token on Picture C (card taken without asking) is not addressed.
  Add a step: "not the picture where a card is taken" (cards-sorting-cards.md line 20 already says the token goes on B).
- **s02-X12b (data).** Stem setup "(a child who does not want to be reached for keeps theirs in a closed envelope)" is
  hard to read. Replace with: "a child who does not want a partner reaching past them may keep their own cards in a
  closed envelope".
- **s02-X13 (data).** items.csv line 33: the answer gives only the spoken part. Add "Mark: circles the cushions card." at
  the start of the answer.
- **s02-X15 (data).** Wrong-answer sample "She is caring because her apron is pretty" does not fit the card: the girl
  has no apron (cards-spare-apron.md). Use "She is caring because her shirt is pretty." (matches circle choice 3).
- **s02-X16 to X16d (page).** d016.md line 49 "four marks each (s02-X16 to s02-X16d)": X16b is spoken. Use "three marks
  and one spoken answer each".
- **s02-E1 (data).** Sample "The cloth goes back on the hook." does not fit the paint-cup job; drop it. Stem "A fictional
  example is not scored" sits beside s02-E1b and E1c, which score that example: use "The library shelf example is scored
  separately (s02-E1b, s02-E1c), not here." The answer's "with access supports recorded" is not asked or scored.
- **s02-E3 (data).** items.csv line 46 stem "(days 13 and 14 are practice)", but day 14 is the class's real vote and
  first step (d014.md line 41; s02-X14). Use "(days 13 and 14 do not count for this item)".
- **s02-E5 (page).** d018.md line 31 asks "Where is a rule made? Where is it followed?" but not the stem's "Who does
  each?". The token on scene 6 or 7 shows the actor, so the score holds; add "Who does each?" for one printed form.
- **s02-E6 (data).** Step "because linking them" while the stem never asks for "because" (the day 18 family line 62
  does). Add to the stem: "Say it with because."

## Notes on the directions file (lead's sample, not a course fault)

- The sample places the vote and the basket move on day 17, but the course takes the vote and first step on day 14
  (d014.md lines 35 to 49), with day 17 a keep-or-change vote. So X14's drawing had no day 14 action to judge.

## My errors, unsolved items, what I did not check, rules

- Unsolved: **s02-X14**, drawing part only (no sample action on day 14). The mark part matched the key.
- E1 and E3: the sample gives no spoken answers from Child A; I solved what full credit needs, which matches the keys.
- My answers had no errors against the keys. My E4 and E5 notes on second right answers are covered by E4's "a
  different actor with a pictured action that fits the quality also counts".
- Not checked: step 6 (full reads only), sources, ledger reuse, wrongs.csv beyond what reveal showed, items outside the
  17 named. No rule broken that I know of; I viewed one card with `--for none` before linking it to its items.
