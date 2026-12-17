# Day writing, math grade 1, new day shape (read after CLOUD.md, before the job file's own steps)

- First read /mnt/project-files/curriculum/math-grade-1-climb/CLOUD.md: it adapts the job file to this cloud machine and
  overrides it where they differ. Helper folder: /tmp/g1/{job}/.
- The day shape (Lemay, 2026-12-14): docs/courses/LESSON-DAY.md "The day shape" is binding for these days. A teaching
  day runs Warm-up, Teach, Together (whole class; every child answers each problem on a whiteboard, or a scrap held up
  on the paper path, and the teacher checks every board), On your own (every child alone on the student page; the
  teacher pulls the small group the last exit flagged, at a side table, for a few minutes), Partners (a short partner
  task, then the rotating six heard), Exit ticket, in the parts and minutes the section plan's `## Day N` block gives.
  There is no "Synthesis" or "Practice return" part. Check and Respond days keep their own shape.
  `python -X utf8 scripts/dayshape.py report --course math-grade-1 --days --verbose` must not list your days.
- Read the finished days 104 to 107 (courses/math-grade-1/u05-3/) as the shape model: headings, Together and On your own
  blocks, small-group wording, Other rooms paper path, At home.
- Faults final readers found most in this course's days; check each before you report:
  1. One-adult timing: the small group and a read-aloud to the class never overlap; 30 children x seconds a turn fits
     the part; count-backs of pieces fit their minute. Every part's sub-steps add up to its minutes.
  2. Rule 4: no Together, On your own, Partners, Longer or Done-early case uses an exit's or check item's numbers or
     shape (check items.csv with the csv module, including later days' exits and the unit check).
  3. Stale copies: every case and key you print matches items.csv exactly; the plan block loses to items.csv.
  4. Solo work means per-child materials: if a child works alone with pieces, materials.csv `per` is student, not pair.
  5. At home 15 to 30 minutes (DEFAULTS.md), every item named with its minutes.
  6. Teacher prose under 900 words; every day names who is heard and what the Tomorrow line hands to the next day.
- Run `python -X utf8 /tmp/m1/daycheck.py <section>` for each of your sections (it wraps the lesson checks); every FAIL
  naming your days is yours.
