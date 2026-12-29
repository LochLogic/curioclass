# Codex push with Claude's final reads beside it (from 2026-12-25)

> **Now (2026-12-29):** the Codex pool refills daily at 16:00 MST through 2026-12-31. Three fix rounds, then one last fix.
> Claude's normal soft stop is 98 percent: start no new reads, finish the running ones, merge, sign and hand over. Lanes and
> next sections are in docs/HANDOFF.md. The rest of this page is the start plan.

Lemay, 2026-12-24: Codex writes, and Claude keeps up with the final reads until its own weekly pool reaches 92 percent, so
Codex works from the final reads as it goes.

**Started 2026-12-25, 18:40 MST, uncapped** (Lemay, 2026-12-25: "Start uncapped"). No lane waits for Claude, so unread
sections will pile up until Claude's reset; none of them count as done before their final read. The smaller subjects run too.

**Deadline, 2026-12-25 21:15 MST** (Lemay): use the Codex pool by 2026-12-26 15:00 MST, since another reset is expected
by 17:00 MST. Ten split lanes were added, one course each, on their own worktree and branch (`run-sd-split.cmd`): math 6,
7 and 8, biology, chemistry, US History I, civics, World Geography II, English 8 and 9. Each subject's main lane skips them.

**Fix loop, 2026-12-25 23:30 MST**: lanes run up to 5 fix rounds and give up only after 2 rounds in a row with no fewer
FIRMs (`CURIO_FIX_ROUNDS=5`, `CURIO_FIX_PATIENCE=2`). A cold re-read often finds faults the last one missed, and lanes were
giving up after one round.

## Who does what

- **Codex** writes section plans, plan data and days, reads its own section in a fresh session, and fixes it, up to 3 rounds.
- **Claude** gives each finished section its final read, the blind key read and, where the subject needs it, the
  sensitivity read. Claude writes no new days during the push. Repairs from a reader's exact list go to Sonnet.
- **The loop:** a fault found in two sections becomes a line in `docs/pipeline/kit/lessons.txt`, merged the same day. Every
  Codex job, reader and fix round opens that file first.
- **No pause:** `CURIO_AHEAD=0`. The one brake: if fewer than half of a lane's first four sections pass Claude's read,
  stop that lane, mend its instructions, then start it again.
- **Reading order:** each lane's first section first, so a repeated fault reaches Codex's instructions early.

## Lanes, in the order each one climbs

| Lane | Now | Next | Before its first job |
|---|---|---|---|
| math | grade 5, days 110 to 160 | grade 6 | done 2026-12-24: all ten unit plans pass; writers see later.csv L300 |
| science | grade 8, days 111 to 160 | biology | merge branch lead/land-next12 into the lane after main: it holds finished section 5.1 (days 105 to 110), which cannot land alone because plan.py check fails a part-written unit. The lane then writes from day 111, and unit 5 lands whole |
| social-studies | World History I, from unit 4 | US History I after it | done when PR 1945 merges |
| ela | grade 7, all 160 days | none | done 2026-12-24: all 8 open texts chosen and their rights read. The lane's TEXT jobs write the 15 missing texts first; the unit 1 novella (a Klamath River family) needs Claude's sensitivity read before its days |

About 390 days in the first column. The smaller subjects (health, PE, library, SEL, computer science, career, English
language development) start a few minutes later, as far as the PC holds. Arts stay out of Codex queues. Tool building stays
paused.

## Start steps, on Lemay's go

1. Check the Codex pool with `codex_left()` in scripts/codex_lane.py, and Claude's with the usage tool. Write both here.
2. Do the "before its first job" column. A lane whose row is not done stays stopped; the others start.
3. In each of the four worktrees `_work\lanes\sd-<lane>`: merge origin/main, check the exit, push. See pc-sd-lanes/README.md.
4. Write each lane's SKIP file with the finished grades: math K to 4; ela K to 6; science 1 to 7; social studies 4 and 5,
   World Geography I and II, civics. World Geography II and civics are skipped for now, not finished.
5. Read each lane's WAITING file. Clear it only when its cause is gone.
6. Copy `run-sd-lane-push.cmd` to `_scratch\sd-lanes\`, and point the four CurioSD tasks at it. Leave the other lanes'
   STOP files where they are.
7. Delete one lane's STOP file and start its task. Watch its first section end to end (written, read by Codex, read by
   Claude), then start the others a few minutes apart.

## Watch

- Claude's first-pass rate on these sections (`scripts/firstpass.py --since 2026-12-25`). It was about 61 percent in the
  December 19 to 21 burn. If a lane falls under half over its first four sections, stop it and mend its instructions.
- The PC: if it stays at full load, run fewer lanes.

## Stop

- Claude at 92 percent: finish the reads in hand, land what passed, write the state. The lanes keep writing. Reads start
  again at Claude's reset, 2026-12-29 at 13:00 MST.
- Codex at 2 percent: the lanes stop by themselves.
- At the end: days written, days passed, first-pass rate, and both pools, reported to Lemay.
