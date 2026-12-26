# Codex push with Claude's final reads beside it (from 2026-12-25)

Lemay, 2026-12-24: Codex writes, and Claude keeps up with the final reads until its own weekly pool reaches 92 percent, so
the backlog stays small and Codex works from the final reads as it goes. **Nothing starts until Lemay says go** and the
Codex pool shows its reset.

## Who does what

- **Codex** writes section plans, plan data and days, reads its own section in a fresh session, and fixes it, up to 3 rounds.
- **Claude** gives each finished section its final read, the blind key read and, where the subject needs it, the
  sensitivity read. Claude writes no new days during the push. Repairs from a reader's exact list go to Sonnet.
- **The loop:** a fault found in two sections becomes a line in `docs/pipeline/kit/lessons.txt`, merged the same day. Every
  Codex job, reader and fix round opens that file first.
- **The pause:** a lane starts no more lessons while 3 of its sections with written days wait for Claude
  (`CURIO_AHEAD=3`, `CURIO_AHEAD_DAYS=1`).

## Lanes, in the order each one climbs

| Lane | Now | Next | Before its first job |
|---|---|---|---|
| math | grade 5, days 110 to 160 | grade 6 | done 2026-12-24: all ten unit plans pass; writers see later.csv L300 |
| science | grade 8, days 111 to 160 | biology | merge branch lead/land-next12 into the lane after main: it holds finished section 5.1 (days 105 to 110), which cannot land alone because plan.py check fails a part-written unit. The lane then writes from day 111, and unit 5 lands whole |
| social-studies | World History I, from unit 4 | US History I after it | done when PR 1945 merges |
| ela | grade 7, all 160 days | none | done 2026-12-24: all 8 open texts chosen and their rights read. The lane's TEXT jobs write the 15 missing texts first; the unit 1 novella (a Klamath River family) needs Claude's sensitivity read before its days |

About 390 days in the first column. Only math, science, social studies and ELA run: four lanes is what Claude can read.
Arts stay out of Codex queues. Tool building stays paused.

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
- What one section costs Claude, measured on the first four, sets how many lanes can run. If the pool will not reach the
  end, stop lanes rather than thin the reads.
- The PC: if it stays at full load, run fewer lanes.

## Stop

- Claude at 92 percent: finish the reads in hand, land what passed, write the state. The pause then holds each lane at
  about three unread sections, and it stops there until Claude's reset, 2026-12-29 at 13:00 MST. The pause is not lifted
  without Lemay's word.
- Codex at 2 percent: the lanes stop by themselves.
- At the end: days written, days passed, first-pass rate, and both pools, reported to Lemay.
