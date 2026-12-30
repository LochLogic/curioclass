# remove one worktree only if git still sees it as saved and its commits are in main or the lead branch; no --force
p="$1"; C=/s/CurioClass/_work/claude
h=$(git -C "$p" rev-parse HEAD) || { echo "SKIP $p no head"; exit; }
[ -n "$(git -C "$p" --no-optional-locks status --short)" ] && { echo "SKIP $p unsaved"; exit; }
[ "$(git -C $C rev-list --count $h --not origin/main lead/lane-batches)" = 0 ] || { echo "SKIP $p own commits"; exit; }
[ -n "$(find "$p/build" "$p/_scratch" "$p/data" -type l -print -quit 2>/dev/null)" ] && { echo "SKIP $p has a link"; exit; }
git -C $C worktree remove "$p" 2>&1 | tail -1 && { [ -d "$p" ] && echo "LEFT $p" || echo "OK $p"; }
