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
- Only if the sandbox or the system refuses a command for permission or access (not a long-command refusal above), do
  not work around it: say so in your last message with the exact command and error, and stop.
