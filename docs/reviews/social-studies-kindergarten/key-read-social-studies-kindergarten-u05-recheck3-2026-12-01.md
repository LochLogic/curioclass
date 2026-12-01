# Key read, recheck 3: social studies kindergarten unit 5 (2026-12-01)

Run: social-studies-kindergarten-u05-20261201-4. Brief: docs/pipeline/briefs/key-read.md, Part 1 and Part 2.
Items: 7 (s05-X45a, s05-X45b, s05-X46a, s05-X46b, s05-X46c, s05-X47a, s05-X47b). Solved cold: 7. Unsolved: 0.
Reader: a new worker who had not seen this unit before.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: CLAUDE.md (loaded by the session), docs/pipeline/briefs/key-read.md, the run's
packet.md and answers.csv, and through `view`: u05-2/cards-exit-45-47.md (--for all seven), u05-2/d045.md
(--for X45a,X45b; view showed the student page only), u05-2/d046.md (--for X46a,X46b,X46c; student page only),
u05-2/d047.md (--for X47a,X47b; student page only), u05-2/pages-assessment-symbols.md (--for none).
`view` refused u05-2/readaloud-symbols-we-ask-about.md as "may print an answer": that is the taught read-aloud
book, so I answered from the other pages and from what a kindergarten class would have been taught. Helper folder:
_scratch/l87/tmp/social-studies-kindergarten-read-u5-r4/ (fill.py, which saved answers.csv).

After reveal I opened AGENTS.md, reveal.md, and searched or read d045.md, d046.md, d047.md and the read-aloud.

## Item by item

- **s05-X45a** (token on the part for one state today). Match: a star, not a stripe.
- **s05-X45b** (what the old flag law says about the colors). Match: the law gave no reason for the colors. d045
  line 33 teaches exactly this. See small fault 1.
- **s05-X46a** (circle the bird on the seal). Match.
- **s05-X46b** (why can this bird stand for the United States). Partial mismatch, my error: I credited "strong and
  free" on its own; the key credits only the taught reasons (leaders picked it for the Great Seal; it lives only in
  North America) and rejects "big, fast or strong" alone. The key follows the day goal and d046 line 33, which sorts
  "people say the eagle shows strength" as a people-say statement. See small fault 2.
- **s05-X46c** (a question the book page could answer, and point). Match in substance: any question the page answers,
  plus a point. I could not see page 2 before reveal; the key's sample "Who picked it?" fits it.
- **s05-X47a** (circle the picture fair for everyone). Match: the picture where every child gets a turn.
- **s05-X47b** (how did the anthem get its words). Match: Francis Scott Key, or a man, watched a battle, saw the flag
  still flying and wrote words; the 1931 law is extra and not needed. See small faults 3 and 4.

Every listed wrong answer (C, J, D, B, I, L, E, K) fails under its key, and no right method I found is refused,
apart from the edge case in small fault 2. Nothing is scored twice. Every step rests on something the child is asked.

## Faults

No blocking faults.

Small (each is a wording or placement point, or one I am not sure would change a mark; reasons given):

1. **s05-X45b, key (data stage).** The stem asks what the law *says*; a child who answers literally, "it said thirteen
   stripes, red and white," is right but does not name "no reason," which key step 1 needs. The puppet frame and the
   taught sort make the intended answer clear, so I think a teacher would prompt, not mark wrong. Change the answer
   text to add: "A child who says the law only named the colors, such as thirteen stripes, red and white, and so did
   not say blue means fairness, meets."
2. **s05-X46b, key (data stage).** "People say it shows strength" was taught on d046 line 33 as a people-say statement;
   the key only rejects "big, fast or strong" as a guess. Add to the answer: "People say it shows strength alone is
   shown with help: ask what the page says."
3. **s05-X47b, d047.md line 37 (page stage).** Pairs answer the example page question "Who wrote the words?" just
   before the six are asked how the anthem got its words, so the name is said aloud seconds before the item. It covers
   only part of step 1 and was taught minutes earlier, so I list it as small, but it is close to a give-away. Replace
   `Pairs answer a page question, such as "Who wrote the words?", and say what fair for everyone means.` with
   `Pairs answer a page 4 question, such as "What does fair treatment mean?", and say what fair for everyone means.`
4. **s05-X46b, s05-X46c, s05-X47b: two printed forms (page stage).** cards-exit-45-47.md lists these spoken items under
   the exit (Day 46 "Spoken 1 ... Spoken 2"; Day 47 with the puppet holding the anthem page), but d046.md line 37 and
   d047.md line 37 hear them in supported work, and d047 drops the puppet frame. In cards-exit-45-47.md, change
   "**Spoken 1, rotating group:**" to "**Spoken 1, rotating group, heard in supported work:**" (and the same for Day
   47's "**Spoken, rotating group:**"), and in d047.md line 37 change `Hear the six, 60 seconds each: "How did our
   national anthem get its words?"` to `Hear the six, 60 seconds each: Moss holds up the anthem page and says it does
   not know where the song came from. "How did our national anthem get its words?"`.
5. **d046.md line 37, order (page stage).** "Pairs sort the two eagle statements. First hear the six" is unclear on
   whether the six are heard before or after the pairs sort "Leaders picked it for the seal." Change to "First hear
   the six, 60 seconds each: ... Then pairs sort the two eagle statements."

Note on the held page: reveal held readaloud-symbols-we-ask-about.md for s05-X51i. Children do see that book (it is
read aloud and hung), so withholding it is the tool guarding X51i, not a fault in this run's items. I did not judge X51i.

## My own errors, what I did not check, rules

- My error: s05-X46b, crediting "strong and free" alone.
- The packet listed no pages under "Pages the items print on" though [[ids]] for all seven print in d045, d046, d047.
  This is a tool listing point, not an item fault.
- Not checked: step 6 (recheck), source rows, the ledger, the gate. I opened no source page.
- No rule broken; no command denied.
