# Key read: social-studies-grade-1, unit 2 (full read)

Reader: Claude (blind key reader, cloud), 2026-12-08. Run: social-studies-grade-1-u02-20261208-1.

Items: 19. Solved cold: 19. Unsolved: 0. Exposed: 0.

## Exposure

None. Before reveal I opened only: my job file (/tmp/ss-sec/g1-key-u2.md), packet.md, answers.csv, and these pages
through `keyread.py view`: u02-1/cards-exits-11-13.md (--for X11, X12, X12b, X13), u02-1/pages-month-and-year-strip.md
(--for X11, X13, X19a, E1, E3, E3b, X12), u02-2/d018.md (--for E1 to E5b), u02-2/cards-kinds.md (--for X14, X19b, E4,
E5b, X17, X17b), u02-1/photo-johnston-dog.md (--for E4), u02-1/d011.md, d012.md, d013.md, u02-2/d014.md, d015.md,
d016.md, d017.md, d019.md (each --for its day's exits). I also checked that the helper path
_scratch/l87/tmp/social-studies-grade-1-read-u2/ did not exist; I made no helper files there.

## Result by item

All 19 of my answers match the keys in substance. No key error found.

## Faults

### Blocking

1. **s02-X15b (with s02-X15): one error scored twice.** X15b asks "What could the source you chose show us about our
   school's yard long ago?" after the child marks X15. The key and steps only credit what the old photographs could
   show. A child who circled the lunch menu in X15 loses X15 and then has no way to earn X15b, so one wrong choice is
   scored twice. Suggested change: make X15b stand alone: "What could old photographs of our yard show us about our
   school's yard long ago?" (cards-exits-14-19.md day 15, d015.md and the item stem). Stage: section plan / data (item
   stem) and page.
2. **s02-E3: the label "first assembly" is a lure in an ordering question.** The child is asked to put three events
   "earliest first", and one card is read as "first assembly, September 15". A first grader can take "first" as the
   answer, or reason by the school year (September starts school), and either way would be marked wrong though the
   confusion comes from the label, not from month order. The key's wrongs (F) list only read-order and day-number
   errors, so this one is not planned for. I am not sure it confuses children, so per the brief it is blocking.
   Suggested change: rename the card "an assembly, September 15" or another event without an order word (for
   example "a class play, September 15") in cards-day18-packet.md, d018.md and the item stem. Stage: section plan /
   page.

### Small

3. **s02-X17:** the stem and key say "a dated photograph of its gate", but the card page describes "a drawing of a
   school gate ... and a date in the corner" with no camera mark or "photograph" word. The answer is still clear (the
   gate card), so it cannot change a score. Suggested change: add the camera picture and the word "photograph" to the
   left card in cards-exits-14-19.md. Stage: page.
4. **s02-E4:** the packet and student page have two paper parts the stem and key do not mention: "draw one thing the
   photograph shows" (the stem says points to or names) and a "real / pretend" circle for the letter, which comes
   right before the spoken bell question and cues it. Nothing extra is scored, so no score changes. Suggested change:
   name both paper parts in the stem, or drop the real/pretend circle. Stage: data (stem) / page.
5. **s02-E1:** the paper part has the child circle a pattern card ("every week" / "every day"); the key's steps do not
   score or mention it. Suggested change: name the circle in the stem as the way to show "what repeats", or say it is
   practice only. Stage: data / page.
6. **Rule 4 note (not reuse):** the invented name "Cedar" (Cedar School, day 17) appears later in the course as
   Cedar Park (u05-1) and Cedar Town (u06-4). These are different invented cases, not a reused case; listed only so a
   later unit can pick another name if it wants.

## Rule 4, sources and held passages (full read checks)

- Ledger searched with filters for: Cedar, Johnston, leaf, bell, wind, book swap, spelling bee, front sign, paper
  boat. No reused case, picture, numbers or story found. The Johnston dog photograph is reused from day 11 to days 14
  to 17 by plan (ledger marks it as review); the day 18 photograph is a different Johnston print.
- Source rows opened: data/plans/social-studies-grade-1/sources.csv rows 11A (Johnston dog print) and 18A (Grade
  school children posed in classroom, about 1899, reserved for day 18). The caption, date and neutral description on
  the day 18 packet match row 18A's notes. All other facts in this unit are invented practice cards or calendar
  arithmetic, which I judged without a source.
- Held picture: a search of the unit folders found the 18A caption only in d018.md and cards-day18-packet.md, so no
  earlier day prints it. I did not see the image itself.

## What I did not check

- The actual images of both Johnston photographs (no PNG in the packet; loc.gov is noted as refusing automated reads).
  Browser check: that the 18A print shows no bell and matches the neutral description.
- Whether the drawn cards, once drawn, match their descriptions (no pictures were drawn for this run).
- Pages not needed by any item: cards-day19-fresh-tries, cards-questions-sources, cards-repairs, cards-room4,
  cards-actions-strip, the sheets and summary-webster-bus.

## Rules I bent

- I filled answers.csv with the Write tool (one whole-file write) rather than the Edit tool, and checked the save with
  a one-line Python read (no script file). Answers came from solving each item separately.
- After reveal I used grep on d014 to d017, d018 and u02-1/record.md to settle whether E2's "sentences revised on days
  14 to 17" rest on kept evidence. They do: record.md keeps a column for each group's heard and revised dates, so this
  is not a fault.
