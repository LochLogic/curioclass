"""Outside scope: an outside pull request may change only the files its issue lists (Lemay, 2026-12-08).

    python -X utf8 scripts/outside_scope.py --base <sha> --branch <head ref> [--fork] [--pr <n>]
    python -X utf8 scripts/outside_scope.py --self-test

Runs in the gate (.github/workflows/site.yml, "Outside scope") on every pull request, in place of a person's
collateral-damage review. A pull request is outside work when its branch is `outside/<issue>-<name>` (CONTRIBUTING.md,
"Taking an issue"); a pull request from a fork must use such a branch. For outside work it fails when:

- the issue does not exist, is a pull request, lacks the label `outside-ok`, or was not written by the owner, a
  collaborator or the chain workflow (github-actions, which only this repository's own workflows on main can act as;
  only they can set what an outside task may change);
- the pull request touches a protected file, whatever the issue lists: `.github/`, any script already in `scripts/`
  (every gate check is a script; a new script the issue names by its exact path is fine, unless its name would
  shadow a Python module the gate imports), `requirements.txt` (CI installs it), deploy (`wrangler.jsonc`, `worker/`), the rules (AGENTS.md, CLAUDE.md,
  CONTRIBUTING.md, docs/agents/, docs/VISION.md, docs/ROADMAP.md, docs/HANDOFF.md), data/plans/later.csv, or a path
  data/homes.csv marks `never-touch` or `state`;
- it touches curriculum (`courses/`, `docs/courses/`, `data/plans/`, `data/progressions/`, `library/`, `closet/`)
  outside a `chain` issue, or in a course that does not run as a chain (scripts/chain.py ON: every subject outside
  the four core ones, Lemay 2026-12-08).
  The chain lock and trusted final reads still judge which layer may change;
- it touches any file the issue's "Files in scope" does not list. A `chain` issue with no such list may change its
  chain courses' files under courses/, docs/courses/, data/plans/ and docs/reviews/, plus data/plans/stamps.csv.

"Files in scope" is a heading or bold line in the issue (the outside-task form writes `### Files in scope`); in each
bullet or bare line under it, every `backticked` path or glob before the first ": " or " (" (or the first word, with
none) is one entry; prose lines are skipped. `**` crosses folders, `*`
does not, and a path ending in `/` covers its folder. The label `scope-override` on the pull request (the owner's
or the lead's call, after a look) turns a failure into a report.
"""
import csv
import io
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = 'LochLogic/curioclass'
TRUSTED_AUTHORS = {'OWNER', 'MEMBER', 'COLLABORATOR'}
WORKFLOW_BOT = 'github-actions[bot]'    # the chain workflow writes the layer issues (scripts/chain.py issues)
OVERRIDE = 'scope-override'
PROTECTED = ('.github/**', 'scripts/**', 'requirements.txt', 'wrangler.jsonc', 'worker/**', 'AGENTS.md', 'CLAUDE.md',
             'CONTRIBUTING.md', 'LICENSE', 'LICENSE-CONTENT.md', 'docs/agents/**', 'docs/VISION.md', 'docs/ROADMAP.md',
             'docs/HANDOFF.md', 'data/plans/later.csv', 'data/homes.csv')
CURRICULUM = ('courses/', 'docs/courses/', 'data/plans/', 'data/progressions/', 'library/', 'closet/')
CHAIN_FALLBACK = ('courses/{c}/**', 'docs/courses/{c}/**', 'data/plans/{c}/**', 'docs/reviews/{c}/**')
SHARED_CHAIN = ('data/plans/stamps.csv',)


def shared_chain(f):
    """stamps.csv, or one of the per-read stamp files in data/plans/stamps.d/ (2026-12-10), which count as it."""
    return f in SHARED_CHAIN or (f.startswith('data/plans/stamps.d/') and f.endswith('.csv') and f.count('/') == 3)
BRANCH = re.compile(r'^outside/(\d+)-')
TOKEN = re.compile(r'^[A-Za-z0-9_.*?{}\[\]/-]+$')


# ---------------------------------------------------------------- globs and the issue's list

def glob_re(g):
    g = g.strip()
    g = (g[2:] if g.startswith('./') else g).lstrip('/')
    if g.endswith('/'):
        g += '**'
    out, i = '', 0
    while i < len(g):
        if g.startswith('**/', i):
            out += '(?:.*/)?'
            i += 3
        elif g.startswith('**', i):
            out += '.*'
            i += 2
        elif g[i] == '*':
            out += '[^/]*'
            i += 1
        elif g[i] == '?':
            out += '[^/]'
            i += 1
        else:
            out += re.escape(g[i])
            i += 1
    return re.compile('^' + out + '$')


def matches(path, globs):
    return any(glob_re(g).match(path) for g in globs)


def scope_of(body):
    """The entries under the issue's "Files in scope", or None when it has no such heading."""
    lines = (body or '').replace('\r', '').split('\n')
    start = None
    for i, ln in enumerate(lines):
        t = ln.strip().strip('#').strip().strip('*').strip().rstrip(':').strip().strip('*').strip()
        if t.lower() == 'files in scope' and (ln.lstrip().startswith('#') or ln.strip().startswith('**')):
            start = i + 1
            break
    if start is None:
        return None
    out = []
    for ln in lines[start:]:
        s = ln.strip()
        if s.startswith('#') or (s.startswith('**') and s.rstrip(':').endswith('**')):
            break
        if not s or s == '_No response_':
            continue
        item = re.sub(r'^([-*+]|\d+\.)\s+(\[[ xX]\]\s+)?', '', s)
        first = item.split()[0].strip('`').rstrip(':,;') if item.split() else ''
        if item == s and not (TOKEN.match(first) and ('/' in first or '.' in first)):
            continue                     # a prose line under the list, not an entry
        item = re.split(r':\s|\s\(', item)[0]        # the entry ends where its explanation starts
        ticks = re.findall(r'`([^`]+)`', item)
        cand = ticks if ticks else [first]
        out += [c for c in cand if TOKEN.match(c) and ('/' in c or '.' in c)]
    return out


def new_script_ok(f, new, scope):
    """A new top-level script the issue names by its exact path (#118's report-only checker, say), whose name
    shadows no standard or existing module: scripts/ is on the path of every gate check."""
    m = re.match(r'^scripts/([A-Za-z_][A-Za-z0-9_]*)\.py$', f)
    if not m or f not in new or f not in scope:
        return False
    stem = m.group(1)
    return stem not in getattr(sys, 'stdlib_module_names', ()) and stem not in sys.builtin_module_names and \
        stem not in _site_modules()


def _site_modules():
    try:
        import pkgutil
        here = str(ROOT / 'scripts')
        return {x.name for x in pkgutil.iter_modules([p for p in sys.path if p and Path(p).resolve() != Path(here)])}
    except Exception:
        return set()


def homes_protected():
    try:
        with io.open(ROOT / 'data' / 'homes.csv', encoding='utf-8', newline='') as f:
            return tuple(r['pattern'] for r in csv.DictReader(f) if r.get('kind') in ('never-touch', 'state'))
    except OSError:
        return ()


def chain_course_ids():
    try:
        sys.path.insert(0, str(ROOT / 'scripts'))
        import chain
        return set(chain.chain_courses())
    except Exception as e:              # never let a broken import widen what an outside branch may change
        print('outside scope: could not read the chain courses (%s); curriculum stays closed' % e)
        return set()


# ---------------------------------------------------------------- the judgment

def judge(files, issue, chain_courses, protected, new=()):
    """(problems, notes): problems fail the check. new: the files the base commit does not have."""
    problems, notes = [], []
    labels = {x['name'] if isinstance(x, dict) else x for x in issue.get('labels', [])}
    if issue.get('pull_request'):
        return ['#%s is a pull request, not an issue' % issue.get('number')], notes
    if 'outside-ok' not in labels:
        problems.append('issue #%s is not labeled outside-ok' % issue.get('number'))
    user = issue.get('user') or {}
    bot = user.get('login') == WORKFLOW_BOT and user.get('type') == 'Bot'
    if issue.get('author_association') not in TRUSTED_AUTHORS and not bot:
        problems.append('issue #%s was written by %s (%s), not the owner or a collaborator: its file list cannot '
                        'grant scope' % (issue.get('number'), (issue.get('user') or {}).get('login'),
                                         issue.get('author_association')))
    if issue.get('state') == 'closed':
        notes.append('issue #%s is closed' % issue.get('number'))
    is_chain = 'chain' in labels
    scope = scope_of(issue.get('body'))
    if scope is None and is_chain:
        scope = [g.format(c=c) for c in sorted(chain_courses) for g in CHAIN_FALLBACK] + list(SHARED_CHAIN)
        notes.append('chain issue with no "Files in scope": using its chain courses\' files')
    elif scope is None:
        problems.append('issue #%s has no "Files in scope" list' % issue.get('number'))
        scope = []
    for f in files:
        if new_script_ok(f, new, scope):
            continue
        if f not in SHARED_CHAIN and shared_chain(f):
            f = SHARED_CHAIN[0]      # a stamps.d file is judged as the stamp log it stands for
        if matches(f, protected):
            problems.append('%s: protected (gate, deploy, rules or state); never outside work' % f)
        elif f.startswith(CURRICULUM) and not shared_chain(f) and not (
                is_chain and f.split('/')[2 if f.startswith(('docs/courses/', 'data/plans/')) else 1]
                in chain_courses):
            problems.append('%s: curriculum outside an open chain issue of a chain course' % f)
        elif shared_chain(f) and not is_chain:
            problems.append('%s: read records belong to chain issues' % f)
        elif not matches(f, scope):
            problems.append('%s: not in issue #%s\'s "Files in scope"' % (f, issue.get('number')))
    return problems, notes


# ---------------------------------------------------------------- GitHub and git

def gh(path):
    r = subprocess.run(['gh', 'api', path], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError('gh api %s: %s' % (path, r.stderr.strip()[:300]))
    return json.loads(r.stdout)


def changed(base):
    r = subprocess.run(['git', 'diff', '--name-only', '--no-renames', base, 'HEAD'], cwd=ROOT, capture_output=True,
                       text=True)
    if r.returncode:
        raise SystemExit('outside scope: git diff failed: %s' % r.stderr.strip())
    return sorted({x.strip() for x in r.stdout.splitlines() if x.strip()})


def new_on_base(base, files):
    out = set()
    for f in files:
        r = subprocess.run(['git', 'cat-file', '-e', '%s:%s' % (base, f)], cwd=ROOT, capture_output=True)
        if r.returncode:
            out.add(f)
    return out


def main(a):
    def opt(k, d=None):
        return a[a.index(k) + 1] if k in a else d
    base, branch, pr, fork = opt('--base'), opt('--branch', ''), opt('--pr'), '--fork' in a
    m = BRANCH.match(branch)
    if not m:
        if fork:
            print('outside scope: FAIL. A pull request from a fork is outside work: name its branch '
                  'outside/<issue number>-<short-name> (CONTRIBUTING.md, "Taking an issue").')
            return 1
        print('outside scope: %s is not an outside branch; skipped' % (branch or 'no branch'))
        return 0
    if not base:
        raise SystemExit('outside scope: --base is required')
    n = m.group(1)
    try:
        issue = gh('repos/%s/issues/%s' % (REPO, n))
    except RuntimeError as e:
        issue = {'number': n, 'labels': [], 'body': '', 'author_association': 'NONE'}
        print('outside scope: could not read issue #%s (%s)' % (n, e))
    files = changed(base)
    problems, notes = judge(files, issue, chain_course_ids(), PROTECTED + homes_protected(), new_on_base(base, files))
    print('outside scope: %s for issue #%s, %d changed file(s)' % (branch, n, len(files)))
    for x in notes:
        print('  note: ' + x)
    if not problems:
        print('outside scope: PASS. Every file is in the issue\'s scope.')
        return 0
    for x in problems:
        print('  ' + x)
    override = False
    if pr:
        try:
            override = OVERRIDE in {x['name'] for x in gh('repos/%s/issues/%s/labels' % (REPO, pr))}
        except RuntimeError as e:
            print('outside scope: could not read the labels (%s)' % e)
    if override:
        print('outside scope: %d problem(s), reported only (label %s).' % (len(problems), OVERRIDE))
        return 0
    print('outside scope: FAIL, %d problem(s). Fix the pull request, or widen the issue\'s "Files in scope" and '
          're-run; the lead can add the label %s after a look.' % (len(problems), OVERRIDE))
    return 1


# ---------------------------------------------------------------- self-test

def self_test():
    form = ('### Goal\n\nx\n\n### Files in scope\n\ntools/ripple/source/src/**\n`tools/ripple/notes.md`\n\n'
            '### Off-limits\n\n`data/recess.json`\n')
    hand = ('**Goal.** x\n\n**Files in scope**\n- `tools/go/**`, `tools/chess/**`: source\n'
            '- Each folder\'s `notes.md`: only one sentence\n\n**Off-limits**\n- `data/recess.json`\n')
    assert scope_of(form) == ['tools/ripple/source/src/**', 'tools/ripple/notes.md'], scope_of(form)
    assert scope_of(hand) == ['tools/go/**', 'tools/chess/**', 'notes.md'], scope_of(hand)
    assert scope_of('no list here') is None
    assert scope_of('## Files in scope\n\n- `a/b.md`\n\nThe gate fails your `outside/` branch.\n'
                    'docs/x/** (new)\n- `t/a.html` (the built file: run `npm` in `t/`)\n## Next\n') == \
        ['a/b.md', 'docs/x/**', 't/a.html']
    assert matches('tools/go/src/a/b.js', ['tools/go/**']) and not matches('tools/gox/a', ['tools/go/**'])
    assert matches('docs/reviews/tools/a.md', ['docs/reviews/tools/']) and not matches('a/b.md', ['*.md'])
    assert matches('docs/courses/m/s01.md', ['docs/courses/m/s*.md'])
    ok = {'number': 1, 'labels': ['outside-ok'], 'author_association': 'OWNER', 'state': 'open', 'body': form}
    prot = PROTECTED + ('Gemini/**',)
    assert judge(['tools/ripple/source/src/x.ts'], ok, set(), prot)[0] == []
    p = judge(['tools/ripple/source/src/x.ts', 'data/recess.json', '.github/workflows/site.yml', 'scripts/gate.py',
               'courses/x/a.md', 'Gemini/key'], ok, set(), prot)[0]
    assert len(p) == 5, p
    stranger = dict(ok, author_association='NONE')
    assert judge(['tools/ripple/source/src/x.ts'], stranger, set(), prot)[0]
    workflow = dict(stranger, user={'login': WORKFLOW_BOT, 'type': 'Bot'})
    assert judge(['tools/ripple/source/src/x.ts'], workflow, set(), prot)[0] == []
    fake = dict(stranger, user={'login': WORKFLOW_BOT, 'type': 'User'})
    assert judge(['tools/ripple/source/src/x.ts'], fake, set(), prot)[0]
    unlabeled = dict(ok, labels=[])
    assert judge(['tools/ripple/source/src/x.ts'], unlabeled, set(), prot)[0]
    chain_issue = {'number': 2, 'labels': ['outside-ok', 'chain'], 'author_association': 'OWNER', 'state': 'open',
                   'body': '**Files in scope**\n- `docs/courses/music-3/s*.md`\n- `docs/reviews/music-3/**`\n'
                           '- `data/plans/stamps.csv`\n'}
    arts = {'music-3', 'dance-k'}
    assert judge(['docs/courses/music-3/s01.md', 'docs/reviews/music-3/r.md', 'data/plans/stamps.csv'],
                 chain_issue, arts, prot)[0] == []
    assert judge(['docs/courses/music-3/s01.md', 'data/plans/stamps.d/20261210T220000000000Z-abc123.csv'],
                 chain_issue, arts, prot)[0] == []
    p = judge(['docs/courses/music-3/frame.md', 'docs/courses/math-1/s01.md', 'scripts/stamp.py'], chain_issue, arts,
              prot)[0]
    assert len(p) == 3, p
    bare = dict(chain_issue, body='no list')
    assert judge(['docs/courses/dance-k/scope-and-sequence.md', 'data/plans/dance-k/days.csv',
                  'data/plans/stamps.csv'], bare, arts, prot)[0] == []
    assert judge(['data/plans/math-1/days.csv', 'data/progressions/arts.csv'], bare, arts, prot)[0]
    assert judge(['data/plans/stamps.csv'], ok, arts, prot)[0]
    assert judge(['data/plans/stamps.d/20261210T220000000000Z-abc123.csv'], ok, arts, prot)[0]
    assert judge(['tools/x/a'], dict(ok, body='none'), set(), prot)[0]
    assert judge(['a'], dict(ok, pull_request={}), set(), prot)[0]
    tool = dict(ok, body='**Files in scope**\n- `scripts/reading_level.py` (new)\n- `scripts/csv.py`\n'
                         '- `scripts/gate.py`\n')
    new = {'scripts/reading_level.py', 'scripts/csv.py'}
    assert judge(['scripts/reading_level.py'], tool, set(), prot, new)[0] == []
    assert judge(['scripts/reading_level.py'], tool, set(), prot, set())[0]       # exists on base: protected
    assert judge(['scripts/csv.py'], tool, set(), prot, new)[0]                   # would shadow csv
    assert judge(['scripts/other.py'], tool, set(), prot, {'scripts/other.py'})[0]  # not named
    print('outside_scope self-test: ok')
    return 0


if __name__ == '__main__':
    args = sys.argv[1:]
    sys.exit(self_test() if args == ['--self-test'] else main(args))
