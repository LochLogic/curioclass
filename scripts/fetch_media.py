"""Fetch the Reading Room pictures a build needs, from the live site, so the site builds from git alone.

library/*/art/ is kept out of git (383 MB). The pictures live in the R2 bucket, served at the same paths by
worker/index.js, and data/media-manifest.txt lists each one with its size. This script downloads every library
picture in the manifest that is missing locally or a different size into library/<id>/art/, the folder the build
copies from. Word Wall art is in git already and is skipped. Used by .github/workflows/site.yml before a build; on
the home PC the pictures are already there and nothing downloads.

    python scripts/fetch_media.py            # download what is missing
    python scripts/fetch_media.py --check    # list what is missing; exit 1 if anything is
"""
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / 'data' / 'media-manifest.txt'
SITE = 'https://curioclass.org/'


def wanted():
    out = {}
    for line in MANIFEST.read_text(encoding='utf-8').splitlines():
        if line.startswith('library/') and '/art/' in line:
            k, n = line.rsplit(' ', 1)
            out[k] = int(n)
    return out


def missing(want):
    return sorted(k for k, n in want.items() if not (ROOT / k).exists() or (ROOT / k).stat().st_size != n)


def get(k, size):
    dest = ROOT / k
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(SITE + k, headers={'User-Agent': 'curioclass-build'})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            if len(data) != size:
                raise ValueError(f'got {len(data)} bytes, manifest says {size}')
            tmp = dest.with_suffix(dest.suffix + '.part')
            tmp.write_bytes(data)
            tmp.replace(dest)
            return None
        except Exception as e:  # network blips: retry, then report
            err = f'{k}: {e}'
            time.sleep(2 * (attempt + 1))
    return err


def main():
    want = wanted()
    todo = missing(want)
    print(f'{len(want)} library pictures in the manifest, {len(todo)} to fetch')
    if '--check' in sys.argv:
        for k in todo[:20]:
            print('  ', k)
        sys.exit(1 if todo else 0)
    with ThreadPoolExecutor(16) as ex:
        fails = [e for e in ex.map(lambda k: get(k, want[k]), todo) if e]
    for e in fails[:20]:
        print('FAIL', e)
    print(f'fetched {len(todo) - len(fails)}, failed {len(fails)}')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
