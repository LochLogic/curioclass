# Key read: social-studies-kindergarten unit 5, recheck r3 (Claude, 2026-12-08)

- Run: social-studies-kindergarten-u05-20261208-3
- Items: 12 (s05-X51a to s05-X51j, s05-E6, s05-E8). This is a named-item recheck, not a full read.
- Solved cold: 12 of 12. Unsolved: none. Exposed: none.
- Reader: Claude subagent. I did not write, read, review or fix any part of this unit before this job.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: the job file (/tmp/ss-sec/key3-social-studies-kindergarten-u5.md), packet.md,
answers.csv, and these pages through `keyread.py view`:

- u05-3/cards-day51-fresh-tries.md (--for X51a to X51j)
- u05-2/pages-assessment-symbols.md (--for E6, E8)
- u05-1/cards-day41-holiday-board.md (--for X51a, X51b)
- u05-1/readaloud-a-thank-you-wall.md (--for X51a)
- u05-1/cards-day44-holidays-strip.md (--for X51a, X51b)
- u05-3/readaloud-two-celebrations.md (--for X51j)
- u05-3/d051.md (--for none)

`view` refused u05-2/readaloud-symbols-we-ask-about.md before reveal ("the page may print an answer"). I also listed
the exact helper paths _scratch/l87/tmp/social-studies-kindergarten-read-u5 and -u5-2 (each held a fill.py from an
earlier read; I opened neither) and used -u5-3.

After reveal I opened reveal.md, AGENTS.md (first part) and readaloud-symbols-we-ask-about.md.

## Results

Every answer matched its key in substance. X51e, X51f, X51g and E8 were solved from general history, since the
teaching page was held; my answers named Congress, 1931 and Charles Thomson's 1782 seal colors, which agree with the
key's "leaders", "a law in 1931" and "the law gave no reason; people say what colors mean".

## Faults

### Blocking

1. **s05-X51e: a step scores something not asked.** The stem asks only "What did the old flag law say about the
   colors?" The steps also score "later people give meanings". A child who says "The law gave no reason" has fully
   answered the question and could be marked shown with help.
   Change: either drop step 2 (keep it as a teacher note), or add to the stem: "What do people say about the colors?"
   Stage: data (item steps) / section plan.
2. **s05-X51a: a step scores something not asked.** The task is to put a token on one notice. Step 2 "Veterans Day
   thanks everyone who served" is never asked, and the key's own right sample ("A token on the folded flag.") does
   not show it.
   Change: steps become just "token on the Memorial Day notice"; move the Veterans Day line to the answer as a note.
   Or add the spoken question "What does the thank-you poster do?" Stage: data (item steps).
3. **s05-X51h: steps and samples disagree.** Steps are "not fair | fair for everyone | saying is a choice", but the
   right sample "No, everyone may be line leader." shows no "saying is a choice". A teacher cannot tell whether a
   child who gives that sample is shown or shown with help.
   Change: steps "says it is not fair | gives a fairness reason: fair for everyone, or saying the Pledge is a choice
   (either one)". Stage: data (item steps).

### Small

4. **s05-X51c:** the key says "Points to the stars", but the fresh page also has the *states now* sticker and the read
   sentence "one for each state". The step "points to the page evidence" covers them; the answer line should say so.
   Change: answer "Points to the stars, the *states now* sticker or the read sentence." Stage: data.
5. **s05-X51d:** step 2 "says first states" is supplied by the question itself; a child saying "all the stripes" has
   answered. Change: add "answering 'all the stripes' meets both steps", or drop step 2. Stage: data.
6. **s05-X51i (also X51g, X51h):** the fresh try reuses the day 47 puppet line almost word for word ("I can say it
   fast, so I know what it means" is identical; the anthem and line-leader lines change only the setting). A fresh
   try is meant to change the view. Change: a new puppet line for X51i, e.g. "It has big words, so it must mean
   something hard." Stage: section plan / page (cards-day51-fresh-tries.md).
7. **s05-X51e / s05-E8:** the X51e puppet says "white means being pure" and the key's right sample repeats "people say
   white is pure", while the read-aloud and the E8 key say only red is taught and white and blue are not. Change: make
   the puppet line about red ("the old flag law said red means brave"), matching the taught sort and E8's wrong answer
   J. Stage: page / data.
8. **Held page:** reveal lists readaloud-symbols-we-ask-about.md as held for X51i. It is a child-facing teaching page
   (read aloud on days 45 to 47, before the day 51 check), so holding it is expected for a recall item and gives no
   answer early; it is not a teacher or key page. I list it because the brief asks for every child-facing held page.
   No change suggested.

## Facts

From the read-aloud's stated sources I judged, without opening them: 1777 thirteen stripes, 1818 a star for each new
state, 1782 eagle for the Great Seal, 1814 Key, 1931 anthem law, 1943 Supreme Court ruling. Each agrees with what I
know. The Juneteenth card text (June 19, 1865, Galveston) agrees too. I opened no source or ledger rows.

## My own errors, unchecked parts and rules

- I linked X51a and X51b to the day 41 and day 44 cards, which they turned out not to need. I did not view or link the
  pages that teach Memorial Day and Juneteenth (I solved those from the fresh-tries card and general knowledge), so a
  later change to those pages will not send X51a/X51b back.
- Not checked (recheck, not a full read): UNIT-PLAN rule 4 ledger reuse, source rows, day pages printing held content
  early, the rest of the unit.
- No rule broken that I know of. No git, no edits outside this report.
