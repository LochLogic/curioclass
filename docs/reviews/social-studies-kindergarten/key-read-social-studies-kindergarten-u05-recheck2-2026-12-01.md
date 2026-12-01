# Key read recheck 2: social studies kindergarten, unit 5 (2026-12-01)

Curio Class cold key read, following docs/pipeline/briefs/key-read.md Parts 1 and 2.

- Run: social-studies-kindergarten-u05-20261201-3
- Items: 2 (s05-X45b, s05-X46b), both exit checks, spoken
- Solved cold: 2. Exposed: 0. Unsolved: 0.
- Result: fail (2 blocking faults, below)

## Exposure

None. No page showed me an answer before reveal.

Project files opened before reveal: docs/pipeline/briefs/key-read.md; the run's packet.md and answers.csv; through `view`: courses/social-studies-kindergarten/u05-2/cards-exit-45-47.md (--for both), d045.md student page (--for s05-X45b), d046.md student page (--for s05-X46b), pages-assessment-symbols.md (--for both), sheet-sort-bins.md (first --for none, then relinked --for both). `view` refused readaloud-symbols-we-ask-about.md as "may print an answer"; that is the taught read-aloud book, so I answered from the other pages and from what a kindergarten class would have been taught. I did not use the helper folder.

After reveal: reveal.md, AGENTS.md, and d045.md lines 30 to 60 and d046.md lines 28 to 60 (teacher directions) to settle the differences below.

## Item by item

### s05-X45b (day 45): "Does the old flag law say that?"

My cold answer: No; the 1777 law says only how the flag looks and gives no meaning for the colors; blue for fairness is what people say. This matches the key ("No. The old flag law gave no reason for the colors"). The key is right and the fact is taught (d045.md teaching: "The old law gave no reason for the colors").

**Blocking: the key scores a reason the question never asks for.** The key's steps are "says no | the old law gave no reason for the colors". The question is a bare yes or no question, so a child who says only "No" has fully answered what was asked, yet a teacher following the steps would mark that child short of "shown". It also lets a coin-flip "no" stand in for understanding unless the teacher prompts. Stage: page (exit card and day page wording).
- courses/social-studies-kindergarten/u05-2/cards-exit-45-47.md line 14: replace `"Does the old flag law say that?"` with `"Does the old flag law say that? How do you know?"`
- courses/social-studies-kindergarten/u05-2/d045.md line 43: replace `Ask the six, "Does the old flag law say that?" ([[s05-X45b]])` with `Ask the six, "Does the old flag law say that? How do you know?" ([[s05-X45b]])`
- Matching stem in the item data: `... Spoken, rotating group: Does the old flag law say that? How do you know?`

Small: d045.md "At home" lists [[s05-X45b]] under "Exit ticket" but the home steps never set up the puppet's claim. The stem carries the claim, so a parent reading the card can still ask it. Suggest adding to the home exit line: `For [[s05-X45b]], say first: "A puppet says blue stands for fairness because the old flag law says so."` Small because the exit card text supplies it.

### s05-X46b (day 46): "Why can this bird stand for the United States?"

My cold answer: leaders (Congress) picked the bald eagle for the Great Seal long ago, in 1782; I also offered "strong and free" as a possible second right answer. The key accepts "leaders picked it for the Great Seal" or "it lives only in North America", and rejects "big, fast or strong" (wrong answer D). My first answer matches; my second one is my error, since day 46 teaches explicitly (Moss, error D) that a trait is not why the eagle became our bird, and sorts "people say the eagle shows strength" into the speech bubble bin. My "lives only here in North America" matches the key's second reason.

**Blocking: the day page gives the answer right before the item is heard, and runs it outside the exit.** d046.md line 37 (Supported work) has Moss say "Eagles fly high, so one became our bird." then the teacher line "Answer: the page says leaders picked it (error D)." and then, at once, "Hear the six ... 'Why can this bird stand for the United States?' ([[s05-X46b]])". The child can repeat the sentence the teacher just said. The item is filed as an exit check and the exit card (cards-exit-45-47.md line 18) prints it as an exit prompt, but the Exit section (d046.md line 41) asks only [[s05-X46a]], so the page and card disagree on where it is asked. Stage: page. Suggested fix that keeps the timing (six children at 60 seconds will not fit a 2 minute exit), d046.md line 37, replace from `Moss says "Eagles fly high, so one became our bird." Answer: the page says leaders picked it (error D). Hear the six,` through `Mark: shown, shown with help, not yet seen.` with:
`Hear the six, 60 seconds each: "Why can this bird stand for the United States?" ([[s05-X46b]]) and "What is one question about this bird that our book page could answer? Point to the page." ([[s05-X46c]]). Mark: shown, shown with help, not yet seen. Then Moss says "Eagles fly high, so one became our bird." Answer: the page says leaders picked it (error D).`
and in cards-exit-45-47.md line 18 replace `**Spoken 1, rotating group:**` with `**Spoken 1, rotating group (heard in supported work, before Moss):**`. If the lead would rather keep it in the Exit section, the item's check column and the Exit section must say so instead; either way one placement only.

Small: the key rejects "strong", but the class sorted "people say the eagle shows strength" as a taught speech-bubble statement, so a child may offer it. The key does say "not only that it is big, fast or strong", which handles it; suggest adding to the key answer: `A child who says only that people say it shows strength is asked "Who picked this bird?" and marked shown with help if they then say leaders.` Small because the key already excludes it and the lesson teaches why.

## Withheld page

reveal.md held back readaloud-symbols-we-ask-about.md for s05-X51i. That is the taught read-aloud book, which children hear; it is not one of my items and I did not check s05-X51i or whether that hold is right.

## What I did not check, and rules

- Full-read checks in step 6 (ledger reuse, source rows, held passages) were not run: this is a recheck of two items.
- I did not open the read-aloud book, the record sheet, items.csv or wrongs.csv beyond what reveal.md printed. I did not check s05-X45a, s05-X46a or s05-X46c, though X46c shares the fix above.
- My errors: on X46b I offered "strong and free" as a second right answer; the lesson teaches against it.
- I broke no rule. No command was denied.
