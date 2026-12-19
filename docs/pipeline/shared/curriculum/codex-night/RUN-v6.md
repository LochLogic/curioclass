# Codex runner v6 (2026-12-03): pools sync to main before they start

The canonical runner scripts now live in the repo, scripts/codex-night/ (this folder's copies mirror them).
v6 = v5 plus pc_sync.py: every pool wrapper (run-prog/other/extra/fix.cmd) runs it first and starts only when it
exits 0. It sets local edits aside (generated files such as docs/COURSES-STATUS.md reset to HEAD, any other edit
stashed as "pc-sync <time>"), refuses a checkout off main or with its own commits, fast-forwards to origin/main and
copies the runner .py files from the checkout into _scratch\codex-night\. A pool already reading an older checkout
blocks a second pool rather than being synced under. Log: _scratch\codex-night\sync.log.

First restart (the PC's _scratch copies predate it), from S:\CurioClass with nothing running:

    git fetch origin main && git show origin/main:scripts/codex-night/pc_sync.py > _scratch\codex-night\pc_sync.py && python -X utf8 _scratch\codex-night\pc_sync.py --install

--install also copies the .cmd wrappers (pools at 2 workers). Then remove STOP and enable the tasks (HANDOFF.md).
