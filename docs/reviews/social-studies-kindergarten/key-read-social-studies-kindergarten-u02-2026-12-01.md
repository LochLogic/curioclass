# Key read: social studies kindergarten unit 2 (2026-12-01)

Run: social-studies-kindergarten-u02-20261201-1. Named-items read (not a full read), 22 items, with the directions
file _scratch/keyread/directions-social-studies-kindergarten-u02.md (sample class data for Child A).

Result: fail. Solved cold: 18. Exposed: 3 (s02-X11, s02-X12, s02-X13). Unsolved: 1 (s02-R11).

## Exposure

- s02-X11: courses/social-studies-kindergarten/u02-1/cards-paintbrush-helper.md, point 1, says "This is the right
  mark" beside the empty napkin basket. I read it before answering. I would have chosen the same from the stem.
- s02-X12: courses/social-studies-kindergarten/u02-1/cards-sorting-cards.md headings name "Picture B (finished)" and
  "Picture A (not finished)".
- s02-X13 (spoken part): courses/social-studies-kindergarten/u02-2/pictures-cushion-puppets.md page 6 note reads
  "Right answers: hear each reason, look for a way both can accept, vote if they still disagree."
- Not counted as exposed: readaloud-paper-workshop.md marks "Key picture for" caring, fair, in charge and the rule.
  That is a different story from the one s02-E4 and s02-E5 use, so it shows the pattern, not their answers.

Pack printed "0 pages shown, 0 pages held back", so no page was withheld; the card and story files above are the
pages `view` served. They are teacher-facing description files, so children never see the notes, but they expose any
blind reader. Pipeline note (small): pack should hold back card files that state the right mark.

Files opened before reveal: docs/pipeline/briefs/key-read.md, the packet, answers.csv, and through `view` d011,
d012, d013, d014, d015, d016, d017, d018, d019, cards-class-jobs, readaloud-job-left-unfinished,
cards-paintbrush-helper, cards-sorting-cards, cards-class-problem-spots, cards-cushions-problem,
pictures-cushion-puppets, pictures-paper-box-puppets, cards-count-plan-step, cards-spare-apron,
readaloud-lion-and-mouse, pictures-class-book, readaloud-paper-workshop, pictures-rhythm-sticks, cards-response-rows,
readaloud-puppet-basket. Helper: _scratch/l87/tmp/social-studies-kindergarten-read-u2-r1/fill.py.

## Blocking faults

1. s02-X12b (data, data/plans/social-studies-kindergarten/items.csv line 32). The answer and steps are copied from
   s02-X12 ("A token on the picture ..."), but X12b is the action "Show how to finish while respecting your partner".
   A teacher following the key scores the token a second time and never scores the action or the respect.
   Replace answer with: "Puts the cards from the tray into the envelope with the partner until every card is in,
   asking or taking turns and never taking a card from the partner." Replace steps with: "finishes the job: every
   card in the envelope | respects the partner: asks, waits or takes turns, never grabs". Stage: section plan.
2. s02-X15 (page, courses/social-studies-kindergarten/u02-3/cards-spare-apron.md line 12). The girl is "already
   holding out one of her two brushes toward him" and "Each child is lending something", so choice 3 (circled on
   the girl) marks a second caring action that the key calls wrong (looks). Replace "she is already holding out one
   of her two brushes toward him" with "her hands are empty and she looks at the empty apron hook", and delete
   "Each child is lending something." Stage: page.
3. s02-X14 (page and data). The three cards carry the labels "count", "plan" and "do"
   (u02-2/cards-count-plan-step.md lines 12, 14, 16), and the item asks for "counting": a child who reads the word
   needs no understanding. Delete each `Label: "..."` and write "No label." Also the key (items.csv line 34) scores
   only the drawing; the mark has no answer or step. Add to answer: "Mark: circles the counting card (tally marks
   on the tickets)." and to steps: "circles the counting card, not plan or do |". Stage: page, section plan.
4. s02-E1 (data, items.csv line 42). The child is asked for the job, who counts on it, and what finished looks
   like, but the steps score "finishes it | treats others respectfully, asking before taking", which the question
   never asks and the item never tells the teacher where to find; "what finished looks like" is asked but not
   scored. Replace answer with: "Names the job, who counts on it and what finished looks like, such as I put the
   paint cups on the shelf after art; the class counts on it; finished is every cup upright on the shelf. Finishing
   and respect are read from the dated job notes." Replace steps with: "names the job | names who counts on it |
   says what finished looks like | dated job notes show it finished and done respectfully". Stage: section plan.
5. s02-E3 (data, items.csv line 46). The question asks what the child did, whether it helped and what shows it,
   but the steps score "listens and responds to a reason | seeks agreement and votes once", which belong to s02-E2
   and s02-X14 (scored twice) and are not asked. Replace steps with: "names a real step the child did to carry out
   the decision, matching the record | judges whether it helped | names a seen detail, either way". Replace answer
   with: "I helped move the basket. It helped: our new drawing shows a clear path. A reasoned finding that the
   change did not help also meets." Stage: section plan.

## Small faults

- s02-X12 key (items.csv line 31) says "the envelope is closed"; Picture B (cards-sorting-cards.md line 14) shows
  the cards "inside the open envelope". Change key to "every card is back in the envelope".
- s02-X16b wrong (wrongs.csv line 383) calls Teacher Okoro "she"; pictures-class-book.md draws "a man with a short
  beard". Change "because she is in charge" to "because he is in charge".
- readaloud-puppet-basket.md line 16: Bo is "a girl with a headband ... with arms at his sides". Change "his" to
  "her".
- cards-response-rows.md line 14 says "Scene 1 shows only Teacher Lena", but the story picture shows "A child stands
  beside her". Change to "Scene 1 shows Teacher Lena pointing, with Pat beside her".
- s02-E1b and s02-E1c both carry n 2 (items.csv lines 43, 44). Number E1c as 3 if n must be unique.
- Card and story files state right answers in teacher notes (see Exposure); this exposes blind readers only.

## Matches

s02-X11, X11b, X12, X13, X16, X16b, X16c, X16d, X17 (key accepts either verdict, as I noted), X19, E1b, E1c, E2,
E4 (key also accepts another fitting actor, which covers Pat in scene 4 as responsible), E5, E6.

## My errors, unsolved, not checked

- s02-R11 unsolved: Our Class Charter is in no page I was given. Readiness, no score.
- s02-X19: no day 18 record says what Child A missed, so I solved all four parts rather than one.
- s02-X14: the directions sample dates the basket move to day 15, while the day 14 goal includes the first step.
  That is a directions issue, not a course fault.
- Not checked: ledger reuse, sources and held-passage timing (step 6 is for full reads only); the day pages beyond
  their student sheets. No rule broken.
