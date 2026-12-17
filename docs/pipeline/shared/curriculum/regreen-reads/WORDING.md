# Switch K-2 marking words to the course's one scale: {SCOPE}

Repository: /home/user/curioclass. Never run git. Other workers edit other files in the same checkout at the same
time: edit ONLY the files listed for you below.

The course's DEFAULTS.md (docs/courses/<course>/DEFAULTS.md, line 11) sets "One marking scale: shown, shown with
help, not yet seen." Older text in the files below still marks with "met, partly, not yet" (and variants: "Met",
"Partly", "partly means ...", "met at three tries, partly at one or two", tables with a Partly column).

Rewrite every such marking word to the course scale, keeping each sentence's meaning, minutes and structure:
- met -> shown; partly -> shown with help; not yet -> not yet seen. Fix the grammar around it ("as met, partly or
  not yet" -> "as shown, shown with help or not yet seen"; "Children marked partly retry" -> "Children marked shown
  with help retry").
- Where a sentence DEFINES the middle mark as partial or inconsistent performance (for example "partly means seen
  on some tries", "partly for some look-fors"), keep the definition and only change the label: "shown with help
  means seen on some tries or only after a cue". The middle mark covers both partial and prompted performance in
  K-2; say so once where the scale is first defined in each file if the file defines it.
- Do not change "met" or "partly" where they are not marking words (e.g. "the class met", "partly cloudy").
- Change nothing else: no ids, codes, day numbers, minutes, items, keys. Use US spelling, no em dashes.
- days.csv: edit with Python's csv module, only the cells that change, keep column order and quoting; never re-flow
  other rows.
- Unit plans copy their day list rows and notes from days.csv word for word: where a unit plan line quotes a
  days.csv note you are told was changed, make it match the new days.csv text exactly.

After editing run, for each course you touched:
  python3 -X utf8 scripts/sequence.py check <course>
  python3 -X utf8 scripts/unitplan.py check <course>
and report any failing line naming a file you edited (unit plans have a 1600-word cap: keep any added words few).

Final message: files changed, count of replacements per file, check results, under 120 words. List any instance
you were unsure about.

## Your files
{FILES}
