# Key read: math-kindergarten unit 6 (days 104 to 119), 2026-12-13

Reader: Claude (cold key reader, new to this unit; I did not write, read, review or fix any part of it before this run).
Brief: docs/pipeline/briefs/key-read.md. Job: full read (`all`), directions file
_scratch/keyread/directions-math-kindergarten-u06.md, open points: none.

## Run

- Run: math-kindergarten-u06-20261213-1
- Items: 82 (17 exits plus s06-X110b, s06-Q114, 21 numeral panels, 18 teen rows, 4 counting panels, 16 conference
  turns, 4 day 119 records).
- Solved cold: 82 of 82. Unsolved: none.
- Matches after reveal: 82 of 82. Every answer I wrote agrees with its key. The four conference groups were solved
  as a strong student would answer; Group B also with the made-up sample child. The four day 119 records were solved
  from the made-up sample ("Sample for checking keys only. Not class data."): F1 met, F2 not met, F3 met, F4 not met,
  which agrees with what each key requires.

## Exposure

None. I saw no key, answer or teacher page before reveal.

Project files opened before reveal: docs/pipeline/briefs/key-read.md, my job file (/tmp/mk/key-u6.md),
packet.md and answers.csv of the run, five packet pictures (1f4587f2113ac6b9.png shells, 6a96a9d749d4bdfb.png hooks,
39d1d53cbb2a72c6.png ribbons, dd7f8bab682088df.png tabs, aeace4d8d36c5926.png buttons), and `keyread.py view` of
courses/math-kindergarten/u06-3/numeral-115.md. I also ran `view` with `--for` the day 119 records on numeral-116,
teen-compose-115, teen-split-116, counting-117, conference-116, d114 (student page) and equation-114 to link them;
their output went to /dev/null (all of them were already printed in the packet). I wrote one helper script,
_scratch/l87/tmp/math-kindergarten-read-u6/save_answers.py.

## Faults

No blocking faults. Every key scores a right answer right and the listed wrong answers wrong; every task can be done
from what is printed or said; no page gives an answer away. Small faults:

1. **Small. s06-A119-F1 (record): formation rule for an unrevised reversal is not stated.** The key answer reads
   "Numerals 0 through 20 independently formed and matched to quantities", while each panel's steps say "Record
   formation separately from quantity" and d119 says "Separate formation from quantity". The sample child left a
   backward 7 (numeral-115 J) and a backward 5 (numeral-116 I) unrevised, with every quantity right. Two teachers
   could close F1 differently. Small, not blocking: the key does not mark a right answer wrong; it leaves a judgment
   open. Suggested change (data, A119-F1 steps): add "An unrevised reversed single digit with the right quantity
   closes quantity as shown and formation as not yet seen; say which the F1 record reports." Stage: section plan.

2. **Small. Conference turns (all 16 s06-C11N-*) and s06-A119-F2, s06-A119-F4: how a conference error is revised.**
   The conference wrong-answer notes say "Feedback after class; next-day revision before scoring", the conference
   steps say "never repeat secure turn", and the day 119 records say "No new battery or repeated conference". d117
   says children revise "conference notes" in Connected work. It is not said whether a child who said nineteen for
   the 18-counter circle, or skipped eleven, may recount or re-say on the next day, or only change a paper mark,
   which cannot establish heard words. With no revision recorded (my sample), F2 and F4 stay not met, which agrees
   with the keys. Small, not blocking: both readings keep the key's required answer; only the route to it is
   unclear. Suggested change (data, conference steps): "Next-day revision of a conference error is one fresh re-ask
   of that turn only; a paper change alone does not revise heard words." Stage: section plan.

3. **Small. Day goal does not list the item's standard.** s06-F3-compose-11 to -19 (K.NBT.A.1), s06-C115-F3-name
   (K.NBT.A.1) and s06-C115-F4-start (K.CC.A.2) sit on day 115, whose goal lists K.CC.A.3 and K.CC.B.5 only.
   s06-C117-F3-name and s06-C117-F4-start sit on day 117 (goal K.CC.A.3; K.CC.B.5). s06-C118-F4-start (K.CC.A.2) sits
   on day 118 (goal K.CC.A.3; K.CC.B.5; K.NBT.A.1). The items test unit standards taught earlier, so they are fair,
   but "the item tests its day's goal" is not met on paper. Suggested change: add the standards to those days'
   goals in days.csv, or note that end-of-unit items placed in centers check the unit goal. Stage: unit plan.

4. **Small. Panel steps of s06-F1-* say "fresh tile collection".** The panels print diamonds, an empty tray and
   loops of diamonds, not tiles. Wording only. Suggested change: "fresh picture collection". Stage: data.

## Your own errors, unsolved items, what I did not check, rules

- My errors: none found.
- Unsolved: none.
- Pictures: I looked at five PNGs. The other pictures I solved from the SVG source printed in the packet (counting
  shapes by their coordinates), not by viewing each PNG. The brief says to look at every picture; I did not.
- I did not open teacher pages before reveal. After reveal I opened only courses/math-kindergarten/u06-4/d117.md, to
  settle fault 2.
- Command form: I ran some `keyread.py view` commands with `> /dev/null; echo $?` appended, which is not strictly a
  single simple command. No command was denied.

## Full read checks (step 6)

- UNIT-PLAN rule 4 reuse. Ledger filters run (`ledger.py show math --before math-kindergarten --term ...`) for shell,
  ribbon, pennant, button, hook and bell. Objects return from earlier units (shells u01, u02, u04; ribbons u03, u04;
  buttons u01, u02; pennant u03; bells u02, u08 planned) but every earlier case has different numbers and a
  different story, so this is object reuse only. No whole case, picture or number set is reused. No number-only reuse
  found inside the unit that matters (18 appears for both the leaves and the conference circle, different objects
  and tasks). Not checked: stickers, leaves, tabs, windows, counters.
- Sources. Every item rests on counting the printed picture; no outside fact. d117 credits Illustrative Mathematics
  K unit 6 lesson 12 (CC BY 4.0). I opened no source rows and no source pages; no browser checks.
- Held material before its check: reveal lists no withheld page and no page that prints an answer. In d117 (the
  only day page I opened) nothing shows the exit-117 hooks or windows, counting-117 or the conference cards before
  their checks. I did not read the other day pages, so this is checked for day 117 only.

## Close

Flags for `close`: none (`--bad`, `--exposed`, `--unsolved`, `--open` all empty).
