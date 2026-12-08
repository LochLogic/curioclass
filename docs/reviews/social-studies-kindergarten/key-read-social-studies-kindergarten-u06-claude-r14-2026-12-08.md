# Key read: social-studies-kindergarten unit 6, items s06-E19, s06-E20, s06-E20b (Claude, r14, 2026-12-08)

Run: social-studies-kindergarten-u06-20261208-15. Items: 3, read as one set (scored together). Solved cold: 3 of 3.
Directions file: none. This is a named-item read, not a full read, so the step 6 checks (ledger reuse, source rows,
held passages) were not run.

## Exposure

None. Before reveal I opened only the job file, packet.md, answers.csv and these pages through `keyread.py view`:

- u06-3/d060.md (student page), with --for all three items
- u06-3/photo-bakers-fsa-8b23599.jpg, with --for none (my items do not use it)
- u06-3/pages-day59-source-cards.md, with --for all three
- u06-3/d059.md (student page), with --for all three
- u06-1/readaloud-work-around-us.md, with --for all three
- u06-2/readaloud-jobs-book-stall-and-ride.md, with --for all three
- u06-1/pages-jobs-book-davi-mina.md, with --for all three
- u06-3/sheet-station-sheets-and-store-record.md, with --for all three
- u06-3/d058.md and u06-3/d057.md (student pages), with --for none, looking for the wonder wall

No page was held back. AGENTS.md was read after reveal.

## Comparison

- **s06-E19.** Match. My answer (a claim giving a reason: earning money to buy things, or helping others; no credit
  for "people work because they work") agrees with the key (helping, caring, earning or making something people need).
- **s06-E20.** Match. Any one of the three pictures, by name or pointing; "my card" alone is not yet. The key also
  accepts the child's own day 59 drawing of a picture, which I did not list; that is my omission, and the key is right
  (the day 59 card has the child draw the picked picture).
- **s06-E20b.** Match on the content: one true detail from the picture or its story. Two differences, both settled by
  the key in the key's favor or logged as small below:
  - I said a detail should tie to the claim. The key judges E20b apart from E19 and E20, which avoids scoring one
    error twice. See small fault 1.
  - I said an answer given after the "Pick one" prompt might be "shown with help". The key says the prompt names no
    answer, so it lowers nothing. That is a reasoned choice: the child failing to name a picture is already scored in
    E20, so lowering E20b too would score it twice. My error, not the key's.

No blocking fault found. No second right answer is refused; no listed wrong answer (H rows) can earn credit; nothing
is scored twice; every scored step rests on something the teacher asks aloud and scribes or marks.

## Faults

1. **Small. s06-E20b (key, scoring notes).** Because E20b is judged apart from the claim, a child can claim "people
   work to earn money", then give a true detail from Mr. Tran's unpaid cooking, and meet all three items. The claim
   frame ("I think people work ___, because the ___ shows ___") teaches that the picture backs the claim, but no item
   checks that link. This is a design choice to avoid double scoring, so it does not change a fair score. Suggested
   change: add to the E20b steps one sentence for the teacher's notes, such as "Note whether the detail backs the
   child's claim; it does not change the mark." Stage: section plan (items data).
2. **Small. s06-E20b (data vs page).** Two printed forms of the stem: the items data says "If no picture was named",
   the day 60 assessment page says "If no picture on the card was named". The page form is clearer (naming the bakery
   photograph also triggers the prompt, which the E20 key states). Suggested change: make the items data stem match
   the page ("If no picture on the card was named"). Stage: data.
3. **Small. s06-E20b (data).** The packet lists no "printed on" page for E20b, while E19 and E20 name
   u06-3/pages-day60-assessment.md and E20b prints there as well. If the tool sends items back on page change by this
   field, a change to that page might not send E20b back. Suggested change: set E20b's printed-on page to
   courses/social-studies-kindergarten/u06-3/pages-day60-assessment.md. Stage: data.

## Open points from the job

The job's open slot gives three notes, each framed as already known: the wonder wall holds only children's questions
(teacher pages say so), the day 60 goal line comes from days.csv and is logged there, and the Work Around Us "never as
an exit case" line is about exit tickets. I did not see the wonder wall (only teacher pages describe it, and those were
not shown) and rely on the job's note; I do not report it as unchecked. The day 60 goal line (which does not mention a
claim about why people work) is not reported, as the job says. The Work Around Us pictures used as evidence on the
source card are allowed, as the job says. I did not pass these to `--open`, since the job frames them as settled; the
lead should add them if they are meant to hold the pass.

## Own errors, unsolved, not checked, rules

- Own errors: missed the child's own drawing as an E20 answer; proposed "shown with help" for the E20b prompt (wrong).
- Unsolved: none.
- Not checked: teacher pages for days 59 and 60, the wonder wall itself, key pages, wrongs beyond what reveal showed,
  step 6 full-read checks.
- Rules: per the lead's instruction I filled answers.csv with the Edit tool instead of Python's csv module, and wrote
  no helper files, so no _scratch/l87 folder was made. No other rule broken.
