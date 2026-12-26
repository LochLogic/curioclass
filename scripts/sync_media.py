"""Upload new or changed pictures in dist/ to the R2 bucket curioclass-media before a deploy.

The site's pictures (Reading Room art and Word Wall art) are served from R2 by worker/index.js, because static assets
are capped at 20,000 files. data/media-manifest.txt lists what is in the bucket (key and size); this script uploads
anything in dist/ that is missing or a different size, then rewrites the manifest.

    python scripts/sync_media.py            # upload what changed
    python scripts/sync_media.py --check    # list what would upload; exit 1 if anything is missing (run before deploy)

The Front Office documents (dist/front-office/docs/, scripts/front_office_docs.py) go to the same bucket under the
same path, also kept out of the asset upload. They change in place, so their list holds a content hash for each key,
not a size; a document no longer built is deleted from the bucket. The list lives in the bucket itself
(state/docs-manifest.txt, never served), so GitHub and the PC read the same one: it was a committed file until
2026-12-23, which a GitHub run could not save, and every deploy uploaded all 1,300 documents again. A key leaves the
list before its upload starts, so a run cut short uploads it again; a list that cannot be read uploads everything.

    python scripts/sync_media.py --self-test
"""
import contextlib, hashlib, io, os, subprocess, sys, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
MANIFEST = ROOT / 'data' / 'media-manifest.txt'
BUCKET = 'curioclass-media'
PATTERNS = ['library/*/art/*.jpg', 'topics/*/words/art/*.webp']  # same as worker/index.js and dist/.assetsignore


TYPES = {'.jpg': 'image/jpeg', '.webp': 'image/webp', '.json': 'application/json; charset=utf-8'}
DOCS = 'front-office/docs/*/*.json'
DOCS_STATE = 'state/docs-manifest.txt'          # the R2 key of the documents' list


def local_docs():
    return {p.relative_to(DIST).as_posix(): hashlib.sha1(p.read_bytes()).hexdigest() for p in DIST.glob(DOCS)}


def parse_docs(text):
    """{key: hash} from the documents' list; {} when any line is not a key and a sha1 (then everything uploads)."""
    rows = [l.rsplit(' ', 1) for l in text.splitlines() if l.strip()]
    if any(len(r) != 2 or not r[0].startswith('front-office/docs/') or len(r[1]) != 40 for r in rows):
        return {}
    return dict(rows)


def read_docs_manifest(run):
    """The documents' list from the bucket. A missing or unreadable list is {}: every document uploads."""
    with tempfile.TemporaryDirectory() as t:
        f = Path(t) / 'docs.txt'
        err = run(['r2', 'object', 'get', f'{BUCKET}/{DOCS_STATE}', '--file', str(f)], 2)
        if err or not f.exists():
            print('no documents list in the bucket: every document uploads', (err or '').strip()[-160:])
            return {}
        return parse_docs(f.read_text(encoding='utf-8', errors='replace'))


def save_docs(run, m):
    """Write the documents' list to the bucket; the error, or None."""
    with tempfile.TemporaryDirectory() as t:
        f = Path(t) / 'docs.txt'
        f.write_text(''.join(f'{k} {m[k]}\n' for k in sorted(m)), encoding='utf-8', newline='\n')
        return run(['r2', 'object', 'put', f'{BUCKET}/{DOCS_STATE}', '--file', str(f), '--content-type', 'text/plain'], 5)


def wrangle(args, tries=5):
    """Run one wrangler command on the live bucket, with retries; the error, or None."""
    for attempt in range(tries):
        r = subprocess.run(wrangler() + args + ['--remote'], capture_output=True, text=True, encoding='utf-8',
                           errors='replace', cwd=ROOT)
        if r.returncode == 0:
            return None
        if attempt + 1 < tries:
            time.sleep(5 * (attempt + 1))
    return (r.stderr or r.stdout or 'failed')[-300:].encode('ascii', 'replace').decode()


def sync_docs(run, have, sent, fails):
    """Upload the changed documents and delete the ones no longer built. Returns (uploaded, deleted)."""
    lock = threading.Lock()
    todo = sorted(k for k, h in have.items() if sent.get(k) != h)
    gone = sorted(k for k in sent if k not in have) if have else []   # no docs built at all: delete nothing
    if not todo and not gone:
        return 0, 0
    # what is about to change leaves the list first, so a run that dies half way never leaves a false "up to date"
    now = {k: h for k, h in sent.items() if k not in set(todo)}
    err = save_docs(run, now)
    if err:
        fails.append(DOCS_STATE)
        print('FAIL', DOCS_STATE, err, flush=True)
        return 0, 0
    up, down = [], []

    def put(k):
        err = run(['r2', 'object', 'put', f'{BUCKET}/{k}', '--file', str(DIST / k), '--content-type', TYPES['.json']], 5)
        with lock:
            if err:
                fails.append(k)
                print('FAIL', k, err, flush=True)
            else:
                now[k] = have[k]
                up.append(k)

    def drop(k):
        err = run(['r2', 'object', 'delete', f'{BUCKET}/{k}'], 5)
        with lock:
            if err:
                fails.append(k)
                print('FAIL delete', k, err, flush=True)
            else:
                now.pop(k, None)
                down.append(k)

    try:
        with ThreadPoolExecutor(8) as ex:
            list(ex.map(put, todo))
            list(ex.map(drop, gone))
    finally:
        err = save_docs(run, now)
        if err:                                  # the documents are up; only the next run is slower
            print('the documents list did not save; the next run uploads these again:', err, flush=True)
    return len(up), len(down)


def self_test():
    """A pretend bucket: what uploads, what is deleted, and that a failure or a cut never reads as up to date."""
    D = 'front-office/docs/'
    h = lambda c: c * 40
    bucket, calls, broken = {}, [], set()

    def run(args, tries=5):
        verb, k = args[2], args[3].split('/', 1)[1]
        calls.append((verb, k))
        if k in broken:
            return 'planted failure'
        if verb == 'get':
            if k not in bucket:
                return 'not found'
            Path(args[5]).write_text(bucket[k], encoding='utf-8')
        elif verb == 'put':
            bucket[k] = Path(args[5]).read_text(encoding='utf-8') if k == DOCS_STATE else 'doc'
        else:
            bucket.pop(k, None)
        return None

    def go(have):
        calls.clear()
        fails = []
        with contextlib.redirect_stdout(io.StringIO()):   # a planted failure never prints a FAIL line the gate reads
            sync_docs(run, have, read_docs_manifest(run), fails)
        return sorted(k for v, k in calls if v == 'put' and k != DOCS_STATE), [k for v, k in calls if v == 'delete'], fails

    a, b, c = D + 'a/1.json', D + 'a/2.json', D + 'a/3.json'
    cases = [('an empty bucket gets everything', go({a: h('1'), b: h('2')}), ([a, b], [], [])),
             ('nothing changed uploads nothing', go({a: h('1'), b: h('2')}), ([], [], [])),
             ('one change uploads one', go({a: h('3'), b: h('2')}), ([a], [], [])),
             ('one removed is deleted', go({a: h('3')}), ([], [b], [])),
             ('no documents built deletes nothing', go({}), ([], [], []))]
    broken.add(c)
    cases.append(('a failed upload is reported', go({a: h('3'), c: h('4')}), ([c], [], [c])))
    broken.clear()
    cases.append(('and uploads again next time', go({a: h('3'), c: h('4')}), ([c], [], [])))
    broken.add(DOCS_STATE)
    cases.append(('a list that cannot be saved stops the upload', go({a: h('5'), c: h('4')}), ([], [], [DOCS_STATE])))
    broken.clear()
    bucket[DOCS_STATE] = 'an error page\n'
    cases.append(('a damaged list uploads everything', go({a: h('3'), c: h('4')}), ([a, c], [], [])))
    bad = [(n, got) for n, got, want in cases if got != want]
    for n, got in bad:
        print('FAIL sync_media self-test: %s, got %s' % (n, got))
    print('sync_media self-test: %d of %d cases pass' % (len(cases) - len(bad), len(cases)))
    return 1 if bad else 0


def key(rel):
    """The R2 key for a path under dist/. Word Wall art keeps its key from before topic pages moved to /topics/
    (worker/index.js maps it the same way), so nothing uploads again and the manifest keeps its names."""
    return 'modules/' + rel[len('topics/'):] if rel.startswith('topics/') else rel


def file_of(k):
    """The file in dist/ for an R2 key (the reverse of key())."""
    return DIST / ('topics/' + k[len('modules/'):] if k.startswith('modules/') else k)


def local():
    return {key(p.relative_to(DIST).as_posix()): p.stat().st_size for pat in PATTERNS for p in DIST.glob(pat)}


def manifest():
    if not MANIFEST.exists():
        return {}
    return {k: int(n) for k, n in (l.rsplit(' ', 1) for l in MANIFEST.read_text(encoding='utf-8').splitlines() if l.strip())}


def save(m):
    MANIFEST.write_text(''.join(f'{k} {m[k]}\n' for k in sorted(m)), encoding='utf-8')


def wrangler():
    for d in (ROOT / 'node_modules' / 'wrangler' / 'bin', ):
        if (d / 'wrangler.js').exists():
            return ['node', str(d / 'wrangler.js')]
    return ['npx', '--yes', 'wrangler'] if os.name != 'nt' else ['npx.cmd', '--yes', 'wrangler']


def main():
    if '--self-test' in sys.argv:
        sys.exit(self_test())
    if not DIST.exists():
        sys.exit('dist/ is missing: run scripts/build_site.py first')
    have, sent = local(), manifest()
    todo = sorted(k for k, n in have.items() if sent.get(k) != n)
    print(f'{len(have)} pictures in dist, {len(sent)} in the bucket manifest, {len(todo)} to upload')
    dhave, dsent = local_docs(), read_docs_manifest(wrangle)
    dtodo = sorted(k for k, h in dhave.items() if dsent.get(k) != h)
    dgone = sorted(k for k in dsent if k not in dhave) if dhave else []   # no docs built at all: delete nothing
    print(f'{len(dhave)} Front Office documents in dist, {len(dtodo)} to upload, {len(dgone)} to delete')
    if '--check' in sys.argv:
        for k in (todo + dtodo)[:20]:
            print('  ', k)
        sys.exit(1 if todo or dtodo else 0)
    cmd, lock, fails = wrangler(), threading.Lock(), []
    up, down = sync_docs(wrangle, dhave, dsent, fails)
    print(f'documents: uploaded {up}, deleted {down}')

    def put(k):
        for attempt in range(5):
            r = subprocess.run(cmd + ['r2', 'object', 'put', f'{BUCKET}/{k}', '--file', str(file_of(k)),
                                      '--content-type', TYPES[Path(k).suffix], '--remote'],
                               capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=ROOT)
            if r.returncode == 0:
                with lock:
                    sent[k] = have[k]
                return
            time.sleep(5 * (attempt + 1))
        with lock:
            fails.append(k)
            print('FAIL', k, r.stderr[-300:].encode('ascii', 'replace').decode(), flush=True)

    try:
        with ThreadPoolExecutor(8) as ex:
            for i, _ in enumerate(ex.map(put, todo), 1):
                if i % 250 == 0:
                    print(i, flush=True)
                    with lock:
                        save(sent)
    finally:
        save(sent)
    print(f'uploaded {len(todo) - len(fails)}, failed {len(fails)}')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
