Note from the runner (it wins over the job above where they differ): you are a job the lead runs on the PC, in a git
worktree of the repository at {root}. Never run git or gh: no branch, no commit, no pull request; the runner commits
your files after the job. Skip the brief's git and pip setup lines (requirements are installed). Work only in this
worktree. Write any scratch or report file under {root}/_scratch/reads/ (never outside the worktree; the sandbox
refuses it). Use `python -X utf8` for every script.

- Run every command directly in the shell, one simple command at a time. Never run a project script from inside a
  Python script or another program (no subprocess): the sandbox does not allow that.
- Write and edit files with the apply_patch tool (a new file with *** Add File; a large page edit as several small
  hunks), never by putting a file's text inside a shell command (no Set-Content, WriteAllText, here-strings or
  python -c with the page in it): the sandbox refuses long shell commands with "blocked by policy" or error 206. A
  write refused that way is not a denial: write it again with apply_patch.
- Create every file and folder with apply_patch too, never with a shell command or script (mkdir, New-Item, a Python
  open(..., 'w'), a script's --out): on this PC apply_patch cannot write a file or add a file to a folder that a shell
  command created in this job ("Failed to write file"). The runner has already made _scratch/reads/ for you.
- Never run scripts/gate.py, not even where the brief says to (the baseline before any change and the check after):
  it starts child processes, which the sandbox refuses with `PermissionError: [WinError 5] Access is denied`. The
  runner runs gate.py and unitplan.py check itself before and after your job and hands any new failures back to you.
  Run the brief's other commands (chain.py, plan_facts.py, unitplan.py check, stamp.py, check_safety.py) as it says.
  Skip unit_skeleton.py: the runner has already written each starter sNN.md and unit-skeletons/sNN.md for you.
- If any other project script fails with WinError 5 while starting a child process, that is the same sandbox limit,
  not a denial: name the command in your last message and carry on with the rest of the job without it.
- Write links plain, with no tracking or referral parameters (no `?oai_link_source=`, no `utm_`).
- Only if the sandbox or the system refuses a command for permission or access in some other way (not a long-command
  refusal or the child-process limit above), do not work around it: say so in your last message with the exact
  command and error, and stop.
