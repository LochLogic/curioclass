# Next-pool design: cheaper days and day reads

Dec 12, 2026 · @Lemay

Three changes for the Dec 18 pool, from the cost review: split the DATA job, hand every job a packet, and a recipe for Claude's final read of days. None changes what a lesson must contain; each changes who writes which part, and how much each job re-reads.

## Split the DATA job

The DATA job should become three jobs: a script for the rows that follow from the section plans, Codex for items and shared pieces, and a separate source check. Today one Codex job does all of it per unit: 27M tokens in, 35 minutes, and half of a day's cost.

What one DATA job does now (docs/pipeline/kit/data.txt):

| Part | Can a script write it? | Why |
| --- | --- | --- |
| days.csv columns, parts.csv rows | Mostly | They copy day numbers, kinds and minutes already fixed in the section plans |
| materials.csv, handbacks.csv | Mostly | Field 5 (materials) and field 8 (hand-backs) of each section plan name them; a script drafts rows, Codex fixes the misses |
| items.csv, wrongs.csv, errors.csv | No | Stems, keys and wrong answers are the judgment work; this stays with Codex |
| Shared pieces (openers, record sheet, family letter, picture sets, practice sheets) | No | Writing, kept with the items so no piece gives away a held answer |
| Source checks (S) | No, but separable | Opening web pages is slow and needs no item context; a small job can do it alone |
| Ledger lookups | Yes | The brief asks for one `ledger.py show` call per term, a turn each; a script can pull every term the section plans name in one pass |

Measured (Dec 12, the 16 DATA job transcripts on the PC): a DATA job really uses 17.1M in, not 27M. usage.csv counted the main and fix runs twice, because a fix resumes the same thread. Each job makes about 116 model calls, and each call re-reads about 150K of context, so cost tracks the call count.

| Purpose | Calls | Input (M) | Share |
| --- | --- | --- | --- |
| Reading files again and again | 810 | 118.0 | 43% |
| Waiting on long commands (mostly gates) | 217 | 34.7 | 13% |
| Rendering and viewing image proofs | 214 | 33.4 | 12% |
| Writing | 201 | 31.6 | 12% |
| Running gates and checks | 156 | 23.6 | 9% |
| Other | 114 | 16.8 | 6% |
| Web | 94 | 9.4 | 3% |
| Ledger lookups | 17 | 1.4 | 1% |

So the ledger and web ideas above save little. The levers are a pre-cut read set (the packet below), image proofing as its own short job, and gates run once at the end, not polled. Target: under 8M in per unit.

## Job packets

Every job should start with one packet file holding what it must read, so it spends turns writing, not finding. About 98% of every job's input is cached context re-read on each turn. Cost tracks the number of turns more than the amount written.

The runner builds the packet before Codex starts:

1. The brief, as today.
2. The exact text of the files the job reads: the unit plan, its section plans, DEFAULTS.md, and the days.csv rows for its days. Kit, standards and rule files are named by path and read only when needed.
3. Ledger lines for every term the section plans use, pulled in one script pass.
4. The gate's current baseline for the course, so the job knows which failures were already there.
5. One instruction: run the gate once at the end, then fix only its new lines.

Risk: a packet that leaves out something the job needs costs a turn to find it, which is no worse than today. The packet must never carry a later reader's key or a held answer, the same rule the briefs follow now.

Test: run one lane's DAY and SEC jobs with packets for its first hour and compare input per job with this week's numbers (DAY 8.0M, SEC 3.9M).

## Day final reads

Claude reads days a section at a time: one cold agent per 5-10 days, then a fix pass, a check of the fix, and a stamp. The stamp machinery already exists (`stamp.py line "days <course> <first>-<last>"`); what is missing is a standing brief and a batch size.

The recipe, mirroring the unit final reads:

1. **Brief** from a template, like the unit kit: the day files, their section plan, the unit plan, the days.csv rows, the items, wrongs, materials and handbacks rows for those days, DEFAULTS.md and the course safety page. The reader is blind: it never sees earlier reports or who wrote the days.
2. **Report** in the existing day-read shape: STATUS line, a line per day, then a FIRM/SOFT table with file:line and the exact fix, and a read-hashes footer.
3. **Fix pass** on FIRM lines in the day files only. A change the layer above must make (a section plan or days.csv row) is logged for that layer, not made by the day fixer.
4. **Check of the fix** by a fresh agent over the diff, then the PASS is filed. This step caught fix-made faults in 2 of 15 units.
5. **Answer keys** stay in their own key-read loop after days, as agreed Dec 11.

What to expect: the one earlier full day read (science K days 5-9) found 15 FIRM faults in 5 days: safety at home, timing that cannot fit, keys on cards, exits that repeat the teaching. Day reads will fail often at first, so fixes, not reads, set the pace.

Order: this week's new days first (about 270: math K, science K, social studies 4, ELA K), then the about 1,500 older K-3 days.

Pilot (Dec 12, math K days 1-5, one cold agent, read only): 164K tokens, 17 tool calls, 5 minutes, 36 files read. It found 1 FIRM (day 4 needs 75 loose paper squares that no materials line lists or Before class cuts) and 11 SOFT, plus 5 layer-above notes for days.csv, materials.csv and the section plan. These Codex days on high read far cleaner than the older science K days. At about 33K per day for the read, plus a small fix and check, the 270 new days cost about 10-12M Claude tokens.

## Order of work

The two measurements and the day-read pilot can run now and cost no Codex tokens. The DATA split and packets change the kit, so they wait for Lemay's go.

- [ ] Count turns by purpose in the 16 DATA transcripts (PC, local script)
- [ ] Pilot the day final read on math K days 1-5 (done Dec 12: 164K tokens, 1 FIRM); next, run its fix pass and file it
- [ ] Write the day final-read brief template into the kit after the pilot
- [ ] Build the ledger pre-pull and the packet builder (after Lemay's go)
- [ ] Split DATA into script, Codex and source-check jobs (after Lemay's go)
- [ ] At the reset: one lane runs with packets for an hour; compare input per job with this week

Lemay decides: whether the DATA split and packets go in before Dec 18, given they change the kit the run kept frozen.
