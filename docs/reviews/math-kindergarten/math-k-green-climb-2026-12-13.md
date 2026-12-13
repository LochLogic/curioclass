# Math kindergarten: sections, days and keys to green (2026-12-13)

Lemay asked for math kindergarten green "from days, all the way up". Units, scope, frame and progression were
already green (PRs 1262, 1318). This run gave every section plan with its pieces (37) and every day (160) a Claude
final read, and every unit a passing blind key read. Recipe: docs/pipeline/FINAL-READS.md, "Sections and days".

## Result

- Sections: 37 of 37 green (stamp reports `stamp-read-math-kindergarten-section-N.M-final-2026-12-13.md`).
- Days: 160 of 160 green (`stamp-read-math-kindergarten-days-N.M-final-2026-12-13.md`; section 8.3 was read by two
  readers, days 146 to 153 and 154 to 160).
- Keys: `keyread.py status math-kindergarten` shows every unit pass (units 1, 3, 5, 6 in one round; 2, 4, 7, 8 in
  two or three, see answer-key-math-kindergarten-uNN-2026-12-13*.md).
- Faults: about 170 FIRM found and fixed in section plans, pieces and days, plus 5 blocking key faults (s07-X120a,
  s07-X120b, s07-X122a, s07-F3s6, s08-C151) fixed, delta-read and blind-reread. Most common: one-adult timing
  (hand-outs inside a 1-minute launch, a teacher hearing children and leading a group at once, children with no
  named work during conferences), stale copies of item data in plans and keys, practice that shared its exit's case
  (rule 4), swallow-size cut pieces (day 20 bears, unit 2 and 3 strips and tabs), and day pages naming items owned
  by another day.
- Printed pages: 18 days did not build (142 of 160 teacher pages). Ten failed only the At home minutes check, whose
  40 to 50 minute rule for assessment days overruled the course's own DEFAULTS.md (15 to 30): lesson.py now
  accepts a course's DEFAULTS range beside its built-in one (no new failure in any course). The other eight (items
  named on days that do not own them, day 134's At home) were fixed by the day reads. All 160 now pass lesson.py.
- The Nov 25 section plan reads (plan-read a and b, recorded incomplete in reads.csv) are superseded by these final
  reads in substance; their reads.csv rows still say incomplete until the lead records the closing read.

## Open items (for the layer above; units stay green, nothing below waits on them)

The reads listed these against the unit plans (sNN.md) and days.csv. They are copies drifting from the data, or
plan wording the days already work around; none blocks a lower page. Fixing them means a delta read per unit.

- s01 U3: day 5 spoken ask and day 14 key differ from items.csv (s01-X14's answer still asks for "identifying eight
  as how many", against its own steps; the blind key read accepted it).
- s02: U3 rows X26 and X27 differ from items and wrongs; goal map practice shapes for days 23, 28, 29 match their
  exits; day 30 codes lack K.CC.C.6; error J on day 40 has no teaching minute; days.csv day 20 supplies lack the
  bear pieces and the new bear mat.
- s03: goal map practice shapes for days 46, 48, 61 match their exits; U6 rows for days 52 and 55 differ from the
  days.csv notes; the day list for days 58 to 60 is stale; the F6 pour direction is narrower than the items.
- s04: U6 day 64 part order differs from days.csv; days 84 and 85 leave children about 40 and 25 minutes at
  independent work (owner call).
- s05: field 6 error B should show day 87 (errors.csv says 90); goal map practice shapes for days 97 and 100;
  field 5 feedback on days 101 to 103 contradicts days.csv's hold-feedback rule; stale day list.
- s06: U3 spoken asks for X104, X106a, X108, X110b, X112, X113 differ from items.csv; field 6 lacks error J.
- s07: U3 lacks a row for s07-P125-exitbox; line 167 still shows the old X124 (now six plus three); X122a/b answers
  are sealed up to five days before the question is heard (validity, owner call).
- s08: field 6 lacks error P; field 6 examples I and F reuse the E141 and B141 cases; field 4 and s08-Q135-flat
  word the flat or solid ask differently; field 7 puts the M transfer on day 154, the data on day 155; no section
  plan covers stretch C days 152 to 160 (owner call); days.csv day 155 and 157 codes lack K.OA.A.5 and K.OA.A.2.
- LESSON-DAY rule 3 against day 158's goal (a practice that checks all nine partner pairs means any partner-of-ten
  exit reuses one): owner call.
- Data SOFTs left: s07-P122-repair-matching answer says upper/lower; s04-X82 sample; s06 materials "large counters"
  per pair; s08-G137-4 reuses the C151 choice 4 - 3; ledger.csv rows still quote the old s07-X124 numbers.

## Cost

About 11M subagent tokens: section and day reads about 7.3M (39 agents, 130K to 270K each, about 45K a day all in),
key reads and rechecks about 2.6M, directions files about 0.9M, fix and data jobs about 0.6M.
