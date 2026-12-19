# Science grade 2 re-reads for Gemini

## Before the first run (you, once)

In S:\CurioClass:

    git fetch origin
    git checkout lead/sg2-reread

That branch holds all the unit 2 to 7 fixes. When all six runs are back, run `git checkout main`.

## Prompt (paste one per unit; change only UNIT and IDS)

```
You are a blind answer-key reader for Curio Class, in S:\CurioClass. Assume the folder is current.

Rules: never run git; never edit, create or delete any file outside _scratch\keyread\<your run>\; never run keyread close, record, settle or accept. Never open items.csv, wrongs.csv, any file whose name has "key" in it, docs\courses\, docs\reviews\, docs\Return\, Gemini\, .claude\, or any other folder under _scratch\.

1. Run: python -X utf8 scripts/keyread.py pack science-grade-2 UNIT --ids IDS
   It prints a run name and its folder _scratch\keyread\<run>\.
2. Read packet.md in that folder. For any other page it lists, use:
   python -X utf8 scripts/keyread.py view <run> <page> --for <item ids or none>
3. Solve every item yourself, as a student or teacher would, from what the packet and view show. Fill answers.csv in the run folder (answer and method for each item). If you can't solve one, write what is missing.
4. Only after every row is filled, run: python -X utf8 scripts/keyread.py reveal <run>
   Then read reveal.md.
5. Reply with:
   - the run name;
   - a table: item | my answer | key | PASS or FAIL | why;
   - each FAIL as a blocking fault, with the file, the line and the exact replacement wording;
   - small faults (wording only) in a separate list;
   - any page under "held back" that a student would actually hold;
   - every file you opened before reveal, other than packet.md and view output.
```

## UNIT and IDS

| UNIT | IDS |
|---|---|
| 2 | s02-X18,s02-X26e,s02-E7,s02-E8,s02-E10 |
| 3 | s03-X35,s03-E7,s03-E8,s03-E9,s03-E10,s03-E11,s03-E12,s03-E13,s03-E14,s03-E15 |
| 4 | s04-X40a,s04-E11,s04-E12,s04-E13,s04-E14,s04-E15,s04-E16,s04-E17,s04-E18,s04-E19,s04-E20,s04-E21,s04-E22 |
| 5 | s05-X48,s05-X48b,s05-X49a,s05-X49b,s05-X50,s05-X51a,s05-X51b,s05-X56c,s05-X56d,s05-X56e,s05-X56f,s05-X56g,s05-X56h,s05-E7,s05-E8,s05-E10 |
| 6 | s06-X65b,s06-E3,s06-E6,s06-E7,s06-E11,s06-E12 |
| 7 | s07-X73a,s07-X73b,s07-E1,s07-E2,s07-E3,s07-E4,s07-E5,s07-E6,s07-E7,s07-E8,s07-E9,s07-E10 |

62 items in all. Not included: s06-X61c, s07-X69a and s07-X69b. They can't be read until their cards are drawn.

Paste each reply back to the thread. I file the reports, accept the passes, restamp only the passed days, and merge the one combined PR.
