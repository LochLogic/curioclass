STATUS: PASS
Line: frame earth-and-space-science (Claude delta re-check)

The Claude final read (stamp-read-earth-and-space-science-frame-final.md) read the frame before Codex's round 3 fix merged (PR 560). That fix changed only the s8-earth-sun-moon seam row, the Days line and the unit 8 and 9 cells: the Moon readiness check moves to the last ten minutes of unit 7's last day, and students who need the reteach get it at unit 8's opening, before their first sky-log observation. This is the change the final read's SOFT 1 recommended. Claude checked the diff line by line against the frame's calendar (unit 7 ends before unit 8's week 25 start) and the ess-sky-observation row; nothing else in the fix changed meaning, and the final read's FIRM fix (tides and isostasy source-map cells) is kept. `frame.py check`: 0 failures. RIPPLE: none.
<!-- read-hashes {"frame:earth-and-space-science": {"docs/courses/earth-and-space-science/frame.md": "9e3349513fbde03c"}} -->
