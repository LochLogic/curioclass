# Job: cold key read of unit {unit} of {course} (full read or recheck)

A key read asks one thing: can someone who has never seen the answers solve each check item from what a student is
given, and does the key score that work fairly? **The reader solves and compares. The reader fixes nothing.** A fixed
item always goes to another new reader (2026-11-30).

Slots: {course}; {unit}; {report}, the path of the new report; {ids}, the items to solve, or `all`; {directions}, a
directions file or `none`; {open}, unit-level points the lead already knows, or `none`.

**Who may read:** a worker who did not write, read, review or fix any part of this unit. If you did, stop and say so.

Work in S:\CurioClass (start every Git Bash command with `cd /s/CurioClass`; run Python as `python -X utf8`). Until
reveal, open only this brief, your job file and what step 2 allows. That rule covers AGENTS.md too: read it after reveal.

## For the lead: what to put in the job
- **Full or named items.** `all` reads the whole unit. A unit with no item marks in item-reads.csv needs `all`, since
  a partial read cannot pass it. For a recheck, name every changed item and **everything it uses**: each item it
  scores, each item whose record or answer it needs, and every item scored with it. Then compare the list with
  `keyread.unread(course, unit)`. That tool misses a change only to which item scores what.
- **Directions file.** Write one (`--directions`) when an item depends on something the teacher says, reads, shows or
  sets out, or on a practice item. `--ids` takes only check items, so copy a practice item's exact words into this file.
  Name the sheet students really use, in the order they use it. **Never put an answer, an expected result or how
  something is scored in this file.** The tool catches only a full printed answer of 5 words or more, so read it yourself.
  The packet prints the whole file at once, so a later line can give away an earlier answer. When the teacher's words
  for one question show the answer to another, give the first its own short file that stops at that question, in a run
  of its own with a new reader.
- **Kindergarten to grade 2, and ELD, always need a directions file** (2026-12-26: two units came back with most items
  unsolved because the teacher speaks every question). Copy the day script's words for each item, in the order children
  hear them. Give a made-up record for any class trial, partner's line or earlier work the item needs.
- **Commit titles.** Name only the course and unit when you commit a repair to a check item. Titles get seen.
- **Class data.** Give made-up data for an item that needs it, labeled "Sample for checking keys only. Not class
  results." Otherwise the reader must leave that item unsolved.
- Before the reader starts, run `python -X utf8 scripts/keyread.py draw {course} {unit}` outside the sandbox. Add `--directions {directions}` if there is a file.
- **Texts.** The packet shows every reserved text at once. If a held text's answer is in another text, make two
  runs: first the item that needs the held text, then the rest. Use a different new reader for each.
- **Never put an answer, or a name that is an answer, anywhere in the job.** That includes {open} (2026-11-30: a point
  in {open} named an item's answer, and the reader was exposed).
- **Exit box items count** even if only their `practice` column says "Exit box". Check that each one is printed or asked.
- **Open points.** When other work or a decision settles a point given in `--open`, and a report in docs/reviews/ says
  how, the lead may run `keyread.py settle` (data/plans/README.md, "Open points"). It can't settle a failed read or a
  bad, exposed or unsolved item, and it never changes a mark.
- **Small faults (step 5; Cory, 2026-11-30):** log each one with `plan.py defect`. Fixing one needs no other reader,
  but `keyread.py` can't keep a mark through a fix yet (later.csv L176). Until it can, don't fix a small fault in an
  item marked read unless that item is going back to a reader anyway. Never edit a mark by hand. This rule applies
  to new reads only: it never changes an old result or mark.
- **If a reader reports a denied command,** that read stops. Don't run the command for the reader, and don't start
  another reader to get around it. Tell Cory which command was denied and why, and wait for Cory's answer.
- Don't change scripts/keyread.py, or anything in the course, while a reader is running.

## Part 1: solve, with no answers in sight
1. Run `python -X utf8 scripts/keyread.py pack {course} {unit}`. Add `--ids {ids}` unless {ids} is `all`, and add
   `--directions {directions}` if there is a file. Read the whole packet.md it names, in parts if it is long. Look
   at every picture.
   Look at the PNGs the packet and view name. If one says "not drawn", don't start a browser or convert it. Mark each item that needs it as unsolved and go on.
2. Until reveal, open only this brief, your job file, packet.md, its pictures, answers.csv, and pages shown by
   `python -X utf8 scripts/keyread.py view RUN FILE --for ITEMS`.
   - `--for` takes the full ids, with commas between them, of every item that uses that page, sheet or picture. Use
     `none` if you are only looking. If an item turns out to use a page, run `view` again with its id.
   - **Link every sheet each item needs before reveal.** The tool refuses links after reveal. A later change to a
     sheet sends back only its linked items, so a missed sheet could leave a wrong pass.
   - Don't open, search or list items.csv, wrongs.csv, plans, days, keys, openers, the ledger, docs/reviews/, any
     course folder, the run's pictures folder, git history, the script's code, kit files or anything else in
     _scratch/. File names count too.
   - Run no git command and list no folder before reveal. Commit titles named answers to two readers on 2026-12-26.
   - Put helper files in a new folder, `_scratch/l87/tmp/{course}-read-u{unit}/`. If it already has files, add `-2`,
     then `-3`. Check that exact path only; don't list the folder around it.
   - If you see an answer by any route, stop looking. Write down the item id and what you saw. It goes in `--exposed`.
     Being exposed is not a failure. Hiding it is.
   - `[[an id]]` on a page is where that item prints. Solve each item with only what its student has at that point.
3. Fill in answers.csv yourself with Python's csv module, keeping its columns. Give your answer and how you got it.
   One script may save every row, but each answer must come from real solving.
   - **Repeated tasks are still separate items.** Solve each one again, or use `--unsolved`.
   - **Open tasks:** write an answer a strong student could give, and what full credit needs.
   - **Can't be solved from what a student is given:** say exactly what is missing and use `--unsolved`. Never invent
     a record, performance, folder or talk to fill a row.
   - **Class data:** use only the made-up data you were given, and fill in the blank forms from it. This checks the
     task, key and scoring, never real class work. With no data, use `--unsolved`.
   - **Items that score earlier work:** solve every item they score in this run first. Then write what finished work
     must show for full credit, and where each part is found. Never call your answers a real student's work. If you
     can't see something an item scores or needs, use `--unsolved`.
   - As you solve, note any second right answer, unclear words, an answer given away (the child can copy the answer to that same question; a model or
     definition in view on a daily check with a new example is a small point), two questions in one, a missing
     fact or sheet, a sentence too long for the grade, or a picture that does not match.

## Part 2: reveal, compare and report
4. Check that your last save of answers.csv worked. Then run `python -X utf8 scripts/keyread.py reveal RUN` as its
   own command, never in the same batch as a save. Your answers are locked. Never change answers.csv again. Now
   read AGENTS.md.
5. Compare each item with its key, scoring notes, samples and wrongs.csv rows, as reveal.md shows them. Open its
   printed page, key page, teacher directions or day goal only when you need one to settle a difference. Search only
   the files you need, never all of data/, courses/ or docs/: they hold never-open files. For each
   mismatch, say if it is the key's error, an ambiguous item, your error, or a fault from step 3. Check each item
   **and everything scored with it, as one set:**
   - The item asks for everything full credit needs, and nothing more is scored.
   - Every right method earns credit, and none of the listed wrong methods can.
   - Nothing is scored twice. That includes an error in the child's own question, display, graph or earlier answer.
   - Every scoring step rests on something someone is asked or told to do, and the evidence is kept.
   - The item tests its day's goal and its standard. Its words and length suit the grade. Only one printed form of it
     is used.
   - Each page reveal says was withheld really is a teacher or key page. One that children see is a fault.
   Report every real fault, and call each one **blocking** or **small** (Cory, 2026-11-30). It is blocking if it could
   affect a score, give away an answer or confuse a child. **The blocking bar** (Lemay, 2026-12-08): a fault blocks
   only when the key marks a right answer wrong or a wrong answer right, a child cannot do the task from what is
   printed or said, or something gives an answer away. Overlap between items testing related steps, edge cases the
   unit's not-yet-seen rule covers, and wording you would prefer are small: log them with a reason. Everything else is
   small. A small fault goes in the report, never in `--bad` or `--open`, so it doesn't keep a unit from passing.
   Never call a fault small just to let a unit pass.
6. **Full reads only.** After reveal, also check these:
   - UNIT-PLAN.md rule 4 (docs/courses/): no reused case, picture, numbers or story. Search the ledger only with
     filters: `python -X utf8 scripts/ledger.py show <subject> --before {course} --term "<word>"`. Report number-only
     reuse apart from reused objects, stories and whole cases.
   - Each fact an item rests on has a source row. Say which sources you opened and which facts you only judged. Never
     get around a blocked page: list it as a browser check.
   - No day page prints or reads a held passage, picture or case before its check.
7. **Edit nothing** in courses/, data/ or scripts/, and nothing in docs/ except your report. Don't fix even a typo,
   and don't run the gate. The tool writes the read records.
8. Write a new report at {report}, in plain words. Never change an older report. Include:
   - the run name, the number of items and how many you solved cold
   - **Exposure:** each exposed item and how it happened, or "none". List every project file you opened before reveal.
   - each mismatch or fault: blocking or small and why, the item, what is wrong, the exact change you suggest, and the stage that made it (unit
     plan, section plan, data or page)
   - your own errors, unsolved items and why, what you did not check, and any rule you broke
9. Run `python -X utf8 scripts/keyread.py close RUN --report {report}` with every flag that applies:
   - `--bad`: items that still have a blocking fault
   - `--exposed`: items whose answer you saw before reveal
   - `--unsolved`: items you could not solve or did not solve separately. Never put these in `--bad`.
   - `--open "..."`: each point in {open}, plus any other unit-level point that should stop a pass, each in one plain
     sentence. Never leave one out to get a pass.
   Never run `record`. Never edit reads.csv or item-reads.csv by hand.

**Reading rules (2026-12-08):** open files with the Read tool only (no grep, cat, ls or awk); run only keyread.py
commands and the `ledger.py show` filter of step 6. Art described in words (planned, not drawn) is what the check
gives you: solve from the description. An item that scores class data or a child's earlier work is solved with a
made-up sample labeled "Sample for checking keys only. Not class data."; the lead puts read-aloud panels and teacher
words in a `--directions` file, word for word, never with an answer or how it is scored.

Run one simple command at a time. If a command is denied, stop and report it. Never run git, start another agent or
work around a blocked command.

Never open (data/homes.csv kinds never-touch, state, blind; scripts/homes.py briefs keeps this line): .claude/, docs/Return/, Gemini/, Gemini.*, data/media-manifest.txt, any path containing ela-6, docs/reviews/*reconcile*.

Your last message, under 200 words: the run, exactly what `close` printed, how many items you solved, exposed or left
unsolved, each fault (blocking or small) with your suggested change, and what you did not check.
