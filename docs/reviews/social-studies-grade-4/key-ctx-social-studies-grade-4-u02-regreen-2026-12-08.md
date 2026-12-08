STATUS: FAIL

# Context delta read, social-studies-grade-4 unit 2, 2026-12-08

Material: /tmp/ss-sec/ctx-u2.md (pages waiting: assessment-37.md, d037.md; fix round g4-fix4 item 1, s02-E2b).
Read in full: courses/social-studies-grade-4/u02-5/assessment-37.md, d037.md, sources-37.md, key-exits.md;
items.csv rows s02-E1 to s02-E6 and s02-E10 (lines 151-168); docs/courses/social-studies-grade-4/s02.md:46-63.

## courses/social-studies-grade-4/u02-5/assessment-37.md

Change: no prior read, whole page read. New "## Sheet 1" (Q1, E2a, E2b) and "## Sheet 2" ("Q2, continued." E2c, E2d,
E2e, then Q3 to Q6). New E2b stem.

Items checked: s02-E1, s02-E2a, s02-E2b, s02-E2c, s02-E2d, s02-E2e, s02-E3a, s02-E3b, s02-E3c, s02-E4a, s02-E4b,
s02-E5a, s02-E5b, s02-E6.

- Direction A: Sheet 1 holds only Q1, E2a, E2b. The parts that name D and E as the right pair (E2c "from D and E",
  E2d "Justify D and E", E2e "F's purpose limits") are all on sheet 2, so nothing on sheet 1 gives the E2b choice away.
  E2b's "Test 1: different groups' views" sits beside E2a as the old "viewpoints" stem did; not new. Source sheet labels
  (D: Canadian workshop, 2026; E: United States buyers, 2026; F: Seller, undated) match the E2b key and both tests.
- E5b table header "Gaining group and purchase cause | Losing group and purchase cause" matches s02.md:57 (table
  column "changed purchase"); not a new cue.
- Direction B: E2b stem printed exactly as items.csv:153 and key-exits.md:78. Q numbering (Q1 to Q6) intact.

Verdict: PASS. No faults.

## courses/social-studies-grade-4/u02-5/d037.md

Change (diff since ca7996b): print line now two sheets (sheet 1 printed on its own); Q2 step answers E2a and E2b, collects
sheet 1, hands out sheet 2, then E2c to E2e; At home adds "Take sheet 1 away before giving sheet 2."; student page
Side 1 = Sheet 1 (ends after E2b), Side 2 = Sheet 2 starting "Q2, continued." at E2c; E5b table header now
"purchase cause".

Items checked: s02-E1, s02-E2a, s02-E2b, s02-E2c, s02-E2d, s02-E2e, s02-E3a, s02-E3b, s02-E3c, s02-E4a, s02-E4b,
s02-E5a, s02-E5b, s02-E6, s02-E10.

Fits: print line (7), Q2 step (26), At home (49) and student page (66-89) agree with each other, with assessment-37.md and
with s02.md:52. 6 min Q2 kept. E5b header matches assessment-37.md:82 and s02.md:57. Key wording for E2b unchanged
in meaning across items.csv, key-exits.md and the day's lead-in.

Verdict: FAIL, two faults.

### Fault 1: opening step still reveals the whole page
- Reaches: s02-E2b (edited item, not on the context list), s02-E2a.
- Where: d037.md:20, "Reveal the unseen source sheet and page. Read neutrally, including diagram labels."
- Why: the day now depends on sheet 2 staying unseen until sheet 1 is collected (line 26). Line 20 tells the teacher to
  reveal "the page" and read it neutrally at the start. A teacher who reveals or reads both sheets here exposes E2c,
  E2d and E2e, which name D and E as the pair, before the child answers E2b.
- Suggested change: "Reveal the unseen source sheet and sheet 1 only; keep sheet 2 face down until sheet 1 is
  collected in Q2. Read neutrally, including diagram labels."

### Fault 2: no rule for unfinished sheet 1, and the end check no longer covers it
- Reaches: s02-E1, s02-E2a, s02-E2b.
- Where: d037.md:26 (collect sheet 1) and d037.md:41 ("Children check for blanks without a key. Collect all.").
- Why: before the split, a child could return to Q1 or Q2 at any point in the assessment and check every blank at the
  end. Now sheet 1 is taken at a set point in the 6-minute Q2 step, with no line on what to do for a child who has not
  finished Q1, E2a or E2b, or who uses agreed extra time (line 53). The end check at line 41 can only reach sheet 2.
  A teacher who collects on the clock can cut a child's Q1, E2a or E2b score.
- Suggested change: line 26, "When each child has finished sheet 1 and checked it for blanks, collect it, then hand
  that child sheet 2. Allow agreed extra time on sheet 1; do not return sheet 1 once sheet 2 is handed out." Line 41, "Children
  check sheet 2 for blanks without a key."

## Settle note
keyread.py refused `--reopen s02-E1,s02-E2a` for d037.md ("names items not on that page: s02-E2a") although the
material lists s02-E2a as a d037.md context item. Settled with `--reopen s02-E1` (12 keep, 1 reopened). s02-E2a and
s02-E2b still need the faults above fixed before their reads stand.

## Fix round, other pages
Unit 4 changes in the same list (d071.md, d072.md) belong to the unit 4 read and are not judged here.
