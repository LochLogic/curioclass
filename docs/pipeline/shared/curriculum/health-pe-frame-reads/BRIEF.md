# Trusted final read: course frame of {course} ({subjname})

You are Claude doing the trusted final read of ONE layer of the Curio Class curriculum, in the repository at
/home/user/curioclass. Read it cold. Do not open anything under docs/reviews/, earlier read reports, the project's
shared files, or git history of reviews: judge the text as it stands. Never run git (no commit, stash, checkout).
Other readers work on OTHER courses in the same checkout at the same time: touch only your course's frame.md.

## The layer read (its home)
- docs/courses/{course}/frame.md (in full). This is the only file you may edit.

## The layers above (judge the frame against these; they are green and are NOT edited)
- The course's rows in data/plans/frames.csv and data/plans/course-list.csv (course-list `rows` = `{rows}`).
- The progression rows the course owns: data/progressions/{subj}.csv selected by `{rows}` (file:F&grade:A|B = every row of
  data/progressions/F.csv whose grade is A or B). Read those rows in full.
  Open other rows only where an
  `assumes`, `hands_on`, seam or handoff names them (one hop).
- Context, once: docs/agents/lenses/{lens}.md, docs/courses/{subj}/STANDARD.md and APPROACH.md, data/progressions/{subj}-edges.md, docs/courses/{course}/DEFAULTS.md if present, AGENTS.md
  "Reads and stamps" bullets "What a read fails on" and "Layers align up", and AGENTS.md "Rules that bind every job".
  Standards: grep only the codes named, in data/standards/nhes-2024.txt and shape-pe-2024.txt.

## Layers align up
Judge the frame against itself and the layers ABOVE. The scope and sequence, days.csv, unit plans (sNN.md), sections
and days are BELOW: do not open them except to confirm a finding, and never fail the frame for disagreeing with them
(list such disagreements under "For the layers below"). If frames.csv or a progression row itself makes the frame
impossible (unreachable in its minutes, beyond the grade, a false fact in a row), list it under "For the layer above"
with the exact suggested change, and do not edit those files.

## Check
1. Agreement with frames.csv: unit count, total days, minutes, sessions per week, weeks, term. Per-unit day counts add
   up; check and respond days are counted; every day and week reference falls in its unit's range.
2. Every progression row the course owns is placed in exactly one unit (or as the frame states), and nothing another
   grade or course owns is claimed as owned. Orders required by intra-grade `assumes` hold. Every `assumes` from an
   earlier grade appears where the frame lists seams; `hands_on` handoffs match the later rows. Standard codes named
   exist and fit the content (a `~` partial code is not claimed as complete).
3. The frame is internally consistent (no line contradicts another line, table or count in the same frame).
4. Facts, dates, names, places, attributions, quotations, sources and their dates/authors, health and exercise science claims, rules of named games and sports, quantities, and
   safety or sensitivity controls (physical safety (space, equipment, heat, hydration, contact, spotting, injury), medical conditions and
   adaptations, body image and weight talk, food and allergies, mental health and disclosure handling, substance
   use, personal or family information, online work, age-appropriate sensitive topics and opt-outs) are right and match the progression rows' notes. Use web search sparingly,
   only for a fact you genuinely doubt.
5. Each unit can run in its stated days and minutes at this grade.
6. Run `python -X utf8 scripts/frame.py check` and report any line naming this course.

## Severity (AGENTS.md)
FIRM is a hard fault only: unsafe; wrong content or fact; a part that cannot run in its minutes; a claim the source
does not support; the frame contradicting itself or the layers above; a ladder gap (an owned row never placed, a row
taught before what it assumes). Everything else (weaker wording, taste, style, precision) is SOFT and never fails the
read. List at most about 10 SOFTs, the most useful ones.

## Fix
After the read, fix every FIRM in frame.md ONLY, with the smallest change that removes the fault. Fix a SOFT only when
it is a one-line change in a line you are already editing. US spelling, no em dashes, "Curio Class" in full, no
product or company names. Ids are never renamed. Then re-run frame.py check (0 failures for this course). If a FIRM
cannot be fixed in frame.md (it needs a frames.csv or progression change), the read stays FAIL.

## Output
Write the report to /tmp/frame-reads/{course}.md in exactly this shape (no read-hashes footer; the lead adds it).
STATUS must be line 1.

STATUS: PASS   (or STATUS: FAIL if any FIRM remains unfixed)
Line: frame {course} (trusted final read)

One paragraph: what was read and the verdict of the read as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |

Counts: N FIRM, M SOFT.

For the layer above: (bullets with exact suggested row/frames.csv changes, or "none")
For the layers below: (short list, or "none")

Checked: (bullets: the arithmetic and facts you verified, briefly)

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
(numbered: each FIRM, what changed where, quoting the new text; or "none")
`frame.py check`: 0 failures. Status flipped to PASS.   (only if every FIRM is fixed)

Final message to the lead: STATUS, counts (FIRM found / fixed, SOFT), any "For the layer above" items in one line
each, in under 120 words.
