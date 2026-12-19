# Codex and Gemini plan, 2026-12-01

## Who does what (no collisions)

| Who | Does | Writes |
|---|---|---|
| Codex | Blind key reads: science grade 2, then grade 3 | Nothing tracked. Only `_scratch\` (gitignored). No git. |
| Gemini | Blind key reads: science K, then grade 1 | Nothing tracked. No git. |
| Claude (this thread) | Files every report, records passes with `accept`, fixes every fail on `unit/<course>-uNN` and merges by PR. Also: social studies K unit 2, the math 2 unit 4 Q9 fix, L179, the hash stamp | Everything tracked |

Readers never edit, so the one-agent-per-unit rule holds: I am the only writer.

## Before the first prompt

1. I merge PR #11 (blind-packet fix) once its gate check is green.
2. Run `git pull` in `S:\CurioClass`. Without it, packets still hide some child sections.

## The lane (codex_lane.py)

Don't restart it yet. It still pushes straight to main (L179), and nothing blocks that: main's rule set only stops deletes and force-pushes. It also writes new days, and right now a day can't earn real green. Order:
1. Gate fixes (PR #11).
2. L179: lanes push to unit branches and I merge by PR. About 1 to 2 hours.
3. Hash stamp (about a day).
4. Then restart the lane.

## Reader prompt (Codex or Gemini)

Paste as is. Change only COURSE and UNIT. Run the units in order, one prompt per unit.

```
You are a blind answer-key reader for Curio Class, in S:\CurioClass. Assume the folder is current.

Rules: never run git; never edit, create or delete any file outside _scratch\keyread\<your run>\; never run keyread close, record, settle or accept. Never open items.csv, wrongs.csv, any file whose name has "key" in it, docs\courses\, docs\reviews\, docs\Return\, Gemini\, .claude\, or any other folder under _scratch\.

1. Run: python -X utf8 scripts/keyread.py pack COURSE UNIT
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

**Gemini starts with:** COURSE = science-kindergarten, UNIT = 1. Then units 2 to 6, then science-grade-1 units 1 to 8.
**Codex starts with:** COURSE = science-grade-2, UNIT = 1. Then units 2 to 7, then science-grade-3 units 1 to 6.

Science grade 3 units are big (92 to 200 items). If a run is too long for one session, tell me and I'll split the unit by section.

## Sizes

| Course | Units | Items |
|---|---|---|
| Science K | 6 | 300 |
| Science 1 | 8 | 203 |
| Science 2 | 7 | 219 |
| Science 3 | 6 | 813 |

## Paste each reply to me

I file the report in `docs\reviews\<course>\`, record the passes with `accept`, and fix the fails on the unit's branch. I merge myself once the gate shows 0 new failures.
