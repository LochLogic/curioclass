"""Check the promises on the privacy page against the live site, right after a deploy.

    python -X utf8 scripts/check_live.py             read the live pages; exit 1 when one breaks a promise
    python -X utf8 scripts/check_live.py --self-test

A page fails when it loads a script, frame, picture, style or font from another site, when the web host adds a script of
its own (/cdn-cgi/), or when the answer sets a cookie. Links a person clicks are fine. J2, 2026-12-22.

One exception (Cory, 2026-12-28): Cloudflare's cookie-free visitor counter may load while the site is in development, and
only while the privacy page says so (COUNTER_LINE). At go-live turn the counter off in Cloudflare and take the line off
the page; without the line, this check fails on the counter again."""
import re
import sys
import time
import urllib.request

SITE = 'https://curioclass.org'
PAGES = ['/', '/tools/', '/search/', '/classrooms/', '/standards/', '/closet/', '/closet/worksheets/', '/library/', '/privacy/',
         '/about/', '/teachers/', '/accessibility/']
TAG = re.compile(r'<(script|iframe|img|source|audio|video|embed|object|link)\b[^>]*>', re.I)
ADDR = re.compile(r"""\b(?:src|href|data|poster)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", re.I)

COUNTER = 'https://static.cloudflareinsights.com/beacon.min.js'
COUNTER_LINE = "Cloudflare's cookie-free visitor counter"


def problems(html, headers, counter=False):
    """headers: [(name, value)]. counter: the privacy page names the visitor counter. Returns what breaks a promise, in words."""
    out = ['sets a cookie: ' + v.split('=')[0] for k, v in headers if k.lower() == 'set-cookie']
    for m in TAG.finditer(html):
        if m[1].lower() == 'link' and not re.search(r'rel=["\']?[^"\'>]*(stylesheet|preload|preconnect|dns-prefetch|icon|manifest)', m[0], re.I):
            continue
        for a in ADDR.finditer(m[0]):
            url = (a[1] or a[2] or a[3] or '').strip()
            if counter and m[1].lower() == 'script' and re.match(re.escape(COUNTER) + r'(/|$)', url):
                continue
            if re.match(r'(https?:)?//', url) and not re.match(r'(https?:)?//curioclass\.org(/|$)', url):
                out.append(f'<{m[1]}> loads {url[:90]}')
    if '/cdn-cgi/' in html:
        out.append('the web host added its own script (/cdn-cgi/)')
    return out


def read(path):
    req = urllib.request.Request(SITE + path, headers={'User-Agent': 'curioclass-check', 'Cache-Control': 'no-cache'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode('utf-8', 'replace'), r.headers.items()


def self_test():
    ok = '<link rel="canonical" href="https://curioclass.org/"><script src="/a.js"></script><a href="https://example.com/">x</a>'
    assert problems(ok, [('Content-Type', 'text/html')]) == []
    for bad in ('<script src="https://example.com/a.js"></script>', "<img src='//example.com/p.gif'>", '<iframe src=https://example.com/></iframe>',
                '<link rel="stylesheet" href="https://example.com/a.css">', '<script src="/cdn-cgi/x.js"></script>',
                '<img src="https://curioclass.org.example.com/p.gif">'):
        assert problems(ok + bad, []), bad
    assert problems(ok, [('Set-Cookie', 'id=1')])
    beacon = f'<script type="module" src="{COUNTER}/v1"></script>'
    assert problems(ok + beacon, []) and problems(ok + beacon, [], counter=True) == []
    for bad in ('<script src="https://static.cloudflareinsights.com/other.js"></script>', f'<iframe src="{COUNTER}"></iframe>',
                '<script src="https://static.cloudflareinsights.com/beacon.min.js.example.com/"></script>'):
        assert problems(ok + bad, [], counter=True), bad
    print('check_live self-test: ok')


def main():
    if '--self-test' in sys.argv:
        return self_test()
    bad, seen, counter = [], 0, False
    for path in sorted(PAGES, key=lambda p: p != '/privacy/'):  # the privacy page first: it says whether the counter is on
        for wait in (0, 5, 15):
            time.sleep(wait)
            try:
                html, headers = read(path)
                break
            except OSError as e:
                html, err = None, e
        if html is None:
            print(f'{path}: not reached ({err})')
            continue
        seen += 1
        if path == '/privacy/':
            counter = COUNTER_LINE in html.replace('&#39;', "'")
        bad += [f'{path}: {b}' for b in problems(html, headers, counter)]
    print('\n'.join(bad) or f'check_live: {seen} live pages keep the privacy page true')
    if seen < len(PAGES) - 2:
        print(f'only {seen} of {len(PAGES)} pages were reached')
    sys.exit(1 if bad or seen < len(PAGES) - 2 else 0)


if __name__ == '__main__':
    main()
