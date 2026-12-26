# Blind key read, math grade 4, unit 7, changed items, 2026-12-22 (b)

Run: math-grade-4-u07-20261222-2, made with `--changed`. 21 items, all 21 solved cold. 20 pass. One is blocked: s07-E3c.

## Exposure

None. Before reveal I opened AGENTS.md, `_scratch/pm/briefs/KEY-READ.md`, `docs/pipeline/briefs/key-read.md`, the directions file, the packet, three of its pictures (both sets of six boxes and the empty day 104 rectangle), and the exit slips for days 99, 100, 102, 103, 104, 105 and 108 through `view`. I also read the top of `scripts/keyread.py`, which is its help text. None of these holds an answer.

## Result

Every number was worked two ways, and every one agrees with its key: 31, 603, 63, 7, 480, 72, 406, 8,112, 1,924, 16,856, 1,710, 27, 3 and 6, 9,224, 884. The listed wrong totals (91, 358, 66, 6,312, 70, 1,514, 98, 17,360, 16,800, 99, 1,240, 9,200, 44, 56, 704) also come from the slips named for them.

- Patterns (X96, E1b, E1c): odd and even, ones digits, "3 more than a multiple of 7" and "never a multiple of 7" all earn credit, each with its own reason. Day 99 credits both true reasons: 100 minus 1, and trading ones for a ten and tens for a hundred.
- Drawings (X100, X103, X104, X105, E3a, E4a): any true cut on day 100, either side along the top, and an extra part of 0 for the tens all earn credit.
- Pages: I looked at the built PDFs of the eight slips and the three packets. Every line and box is there, nothing is cut off, and there is room for each answer. No label prints an answer.

## Blocking (1)

**s07-E3c, "Write what each part of your rectangle counts." Stage: data, then both packets.**
Two teachers can score the same paper differently. A fourth grader can truly write "8,000, 1,200 and 24" or "the first part counts 8,000". The key takes "other true words for each part", so one teacher marks it 2. Another marks it 0, because it only copies the products from part (a) and day 108 taught "7 groups of 1,000". The look-for on the Unit 7 Record is "What each part counts", which only repeats the question. Day 109 says nothing more. The question must ask for what earns the mark.

- Stem (items.csv, `assessment-packet.md` and `assessment-packet-large-b.md`).
  OLD: `Write what each part of your rectangle counts.`
  NEW: `Write what each part of your rectangle counts. Use the word “groups”.`
- Answer.
  OLD: `4 groups of 2,000, 4 groups of 300 and 4 groups of 6, or other true words for each part.`
  NEW: `4 groups of 2,000, 4 groups of 300 and 4 groups of 6. Any true groups count, such as 4 groups of 2 thousands, or 2,000 groups of 4. Not shown: only the products 8,000, 1,200 and 24. Judge it by the student's own parts.`
- Step.
  OLD: `What each part counts.`
  NEW: `Each part told as groups, such as 4 groups of 2,000, 4 groups of 300 and 4 groups of 6.`

This keeps what the item tests and uses the words of day 108.

## Small (logged, not blocking)

1. **s07-E2b, sample.** The second sample, "3 and 5.", is given as wrong. But the wrong drawing listed for E2a has its triangles in boxes 3 and 5, and the key, the record and day 109 all say to judge by the student's own drawing. That rule settles the score, so this is only a poor sample. OLD: `"3 and 5."` NEW: `"3 and 5, with the triangles drawn in boxes 3 and 6."`
2. **s07-E3b and s07-E4b, where the letter goes.** For 44 and 56, the day 109 rule gives the total credit when it adds the student's own parts, and part (a) takes the 0 and the D. For 704, the question asks for four parts, so three parts earn 0. The key could say so. E4b answer, OLD: `If a part is wrong, judge the total by the student's own parts.` NEW: `If a part is wrong, judge the total by the student's own parts. If a part is left out, this is not shown.`
3. **s07-E2c, step narrower than the answer.** The answer takes any other true reason. The step asks for the repeat of 3 with the triangle last. "Square, square, triangle keeps repeating" names all of that, so the two agree in practice. OLD: `A reason that uses the repeat of 3 with the triangle last.` NEW: `A true reason that uses the repeat, such as 3 shapes repeat and the triangle is last.`
4. **s07-X105, step (c) longer than the question.** "2,408 has 0 tens" is a full answer. The sample and day 105 both credit it. OLD: `A reason that there are 0 tens, so that product is 0.` NEW: `A reason that says there are 0 tens.`
5. **s07-X103, part (c).** "6 × 300 = 1,800, and 300 is the hundreds" should clearly count. It does say that the 3 is hundreds. OLD: `"6 × 300 = 1,800" with words that say the 3 is 3 hundreds counts.` NEW: `"6 × 300 = 1,800" with words that say the 3 is 3 hundreds, or that 300 is the hundreds, counts.`
6. **s07-X105 and s07-E3b, three lines marked "Equation".** They hint at three parts. The questions about the tens, X105(c) and E3d, already point there, and an extra line of 0 is credited, so no answer is given away.

## Not checked, and rules

- No ledger search, sources or whole-unit checks: those belong to a full read. I judged no item outside the 21.
- The brief says to read AGENTS.md after reveal. My job message said to read it first, so I did. It names no item.
- I opened some files with a shell command, not the Read tool. After reveal I opened record.md, the marking notes for these days, days 109 and 110, the unit 7 rows of wrongs.csv, and the built pages. A search after reveal for "part counts" and "E3" also touched other section 7.2 and 7.3 pages, their practice keys and the unit 7 plan.
- No own errors. No unsolved items. I changed nothing but this report, helper files in `_scratch/l87/tmp/math-grade-4-read-u7/`, and what keyread.py records.
