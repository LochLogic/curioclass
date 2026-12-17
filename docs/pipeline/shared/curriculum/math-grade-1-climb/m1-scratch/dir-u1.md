# Job: write the key-read directions file for math-grade-1 unit 1

Repository /home/user/curioclass. Never run git. You write one file only:
_scratch/keyread/directions-math-grade-1-u01.md (replace it if it exists). You read no answers into it.

A blind key reader will solve unit 1's check items all (every check item of the unit; pack lists them) from the packet `python -X utf8 scripts/keyread.py pack
math-grade-1 1` builds (you may run pack yourself to see what the reader gets; then delete that run's folder
under _scratch/keyread/ with rm -r). Grade 1 checks are often spoken: the reader cannot solve an item whose
story, equation, numbers, sound burst or prompt the teacher only says aloud, or an item that scores records of earlier
turns or papers. Your file gives the reader exactly what a child has, and nothing more:

1. For each such item: its id, the day, and the teacher's read-aloud words, word for word from the day's teacher
   page (courses/math-grade-1/u01-*/dNNN.md) or the item's stem in data/plans/math-grade-1/items.csv,
   and what the child is shown or handed (name the printed page or piece file).
2. For an item that scores earlier work (a record, a folder, a conference): name each earlier item and paper it
   scores (from its steps column), the sheet file the child used, and give a made-up sample under the heading
   "Sample for checking keys only. Not class results." that covers every part the record scores (spoken turns
   that fit the pictures and numbers actually printed, and the papers' marks). The sample may be right or partly
   wrong; it must be consistent with the printed pages.
3. Never write an answer, an expected result, a "Shown"/"Not yet seen" line or how anything is scored. Never copy
   the answer, steps or samples columns. Prompt words the child hears are fine even when they name numbers.

Previous readers' notes on what was missing: none. The unit 1 days were rebuilt today to a new day shape (Warm-up, Teach, Together, On your own, Partners, Exit ticket), so the directions file at that path is out of date: check it against the day pages as they stand now and rewrite it.

Last message, under 80 words: the file path and the items it covers.
