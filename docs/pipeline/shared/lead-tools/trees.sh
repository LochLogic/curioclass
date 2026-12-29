# read-only: one line per worktree: path|branch|unsaved tracked+untracked|commits not on main or lead|last commit date
cd /s/CurioClass/_work/claude
git worktree list --porcelain | awk '/^worktree /{p=substr($0,10)} /^branch /{print p"|"substr($0,19)} /^detached/{print p"|(detached)"}' > /tmp/wt.txt
one(){ p="${1%%|*}"; b="${1##*|}"; [ -d "$p" ] || { echo "$p|$b|MISSING||"; return; }
h=$(git -C "$p" rev-parse HEAD); echo "$p|$b|$(git -C "$p" --no-optional-locks status --short | wc -l)|$(git rev-list --count $h --not origin/main lead/lane-batches)|$(git log -1 --format=%cs $h)"; }
export -f one; xargs -d '\n' -P 3 -I{} bash -c 'one "$1"' _ {} < /tmp/wt.txt > /s/CurioClass/_scratch/baseline-2026-12-29/trees.txt
echo done $(wc -l < /s/CurioClass/_scratch/baseline-2026-12-29/trees.txt)
