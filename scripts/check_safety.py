"""Kid-safety scan for built tools: no outside servers, no tracking, no code from strings.

Runs on its own (python scripts/check_safety.py, also on every pull request via .github/workflows/safety.yml)
and inside scripts/check_tools.py. Pure standard library, so it needs no setup.

A tool may use a risky browser API only when its notes.md has a line starting "Safety:" that says why
(for example a bundled library that contains fetch code the tool never calls). Every such line is read
by Cory at review, so a contributor cannot quietly opt out.

The bundles are build output and are not in git, so the scan builds each page itself, in memory, from src.html
(scripts/bundle_tool.py; pictures and sounds as empty data URIs, since encoded bytes hold no code). The last line says "scanned N of M": M is every tool folder
that holds a page or claims a built tool (tool.json). A tool it could not build or find fails the scan, and so does
a scan of nothing (2026-12-22: on a fresh checkout it had scanned 2 tools of 94 and said "all tools clean").

    python scripts/check_safety.py --self-test     a kept bad tool, a tool with no page and an empty folder all fail
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bundle_tool import render  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

# Loading anything from another server, in markup or CSS.
OUTSIDE = [
    (r'<(?:script|img|iframe|audio|video|source|embed|track|object)\b[^>]*\s(?:src|data)\s*=\s*["\']?(?:https?:)?//', 'loads a file from another server'),
    (r'<link\b[^>]*\shref\s*=\s*["\']?(?:https?:)?//', 'external <link>'),
    (r'@import\s+(?:url\()?["\']?(?:https?:)?//', 'external @import'),
    (r'url\(\s*["\']?(?:https?:)?//', 'external url()'),
    (r'<form\b[^>]*\saction\s*=\s*["\']?(?:https?:)?//', 'form that posts to another server'),
    (r'<meta\b[^>]*http-equiv\s*=\s*["\']?refresh', 'meta refresh (redirect)'),
    (r'\bimport\s*\(?\s*["\'`](?:https?:)?//', 'imports code from another server'),
    (r'importScripts\s*\(', 'importScripts'),
]

# Talking to a server, tracking, or running code built from strings. Allowed only with a "Safety:" note.
RISKY = [
    (r'\bfetch\s*\(', 'fetch()'),
    (r'\bXMLHttpRequest\b', 'XMLHttpRequest'),
    (r'\bnew\s+WebSocket\b', 'WebSocket'),
    (r'\bnew\s+EventSource\b', 'EventSource'),
    (r'\bsendBeacon\b', 'navigator.sendBeacon'),
    (r'\bRTCPeerConnection\b', 'WebRTC connection'),
    (r'\bdocument\.cookie\b', 'cookies'),
    (r'(?<![\w.])eval\s*\(', 'eval()'),
    (r'(?-i:\bnew\s+Function\s*\()', 'new Function()'),  # capital F only: "new function(){}" is ordinary JS
    (r'\bnavigator\.geolocation\b', 'location'),
    (r'(?:googletagmanager|google-analytics|(?-i:\bgtag\s*\(|\bfbq\s*\()|hotjar|mixpanel|segment\.com|clarity\.ms|doubleclick)', 'analytics or ad tracker'),
]

# Fine for a kids' tool when it stays on the device; printed so a reviewer sees it.
NOTICE = [
    (r'\bgetUserMedia\b', 'uses the camera or microphone'),
]


def safety_note(folder):
    notes = folder / 'notes.md'
    return bool(notes.exists() and re.search(r'^Safety:', notes.read_text(encoding='utf-8'), re.M))


def scan(text, folder):
    """Return (problems, notices) for one built tool's HTML."""
    problems, notices = [], []
    for rx, label in OUTSIDE:
        for m in re.finditer(rx, text, re.I):
            problems.append(f'{label}: {text[m.start():m.start() + 90]!r}')
    if not safety_note(folder):
        for rx, label in RISKY:
            m = re.search(rx, text, re.I)
            if m:
                problems.append(f'{label} with no "Safety:" line in notes.md saying why: {text[m.start():m.start() + 70]!r}')
    for rx, label in NOTICE:
        if re.search(rx, text, re.I):
            notices.append(label)
    return problems, notices


def pages(folder):
    """[(name, text)] of the pages this tool folder ships or holds; [] when it is only an idea or a spec. A tool that
    claims a page but has none raises FileNotFoundError."""
    out = []
    html = folder / f'{folder.name}.html'
    if (folder / 'src.html').exists():
        out.append((folder.name, render(folder, draft=True, media=False)))
    elif html.exists():
        out.append((folder.name, html.read_text(encoding='utf-8', errors='replace')))
    elif (folder / 'tool.json').exists():
        raise FileNotFoundError(f'tool.json but no src.html and no {html.name}')
    for f in [] if out else sorted((folder / 'source').glob('*.html')):   # a rescued file not built here yet; once a
        out.append((f'{folder.name}/source/{f.name}', f.read_text(encoding='utf-8', errors='replace')))      # tool has its own page, source/ is only a record and never ships
    return out


def run(tools):
    bad = scanned = wanted = 0
    for folder in sorted(p for p in tools.iterdir() if p.is_dir()):
        try:
            found = pages(folder)
        except Exception as e:      # any tool that cannot be built is a tool nobody scanned
            wanted += 1
            bad += 1
            print(f'FAIL  {folder.name}: not scanned, its page could not be built ({type(e).__name__}: {e})')
            continue
        if not found:
            continue
        wanted += 1
        scanned += 1
        problems = []
        for name, text in found:
            p, notices = scan(text, folder)
            problems += p
            for n in notices:
                print(f'note  {name}: {n}')
        if problems:
            bad += 1
            print(f'FAIL  {folder.name}')
            for p in problems:
                print('      ', p)
    if not scanned:
        bad += 1
        print('FAIL  the safety scan looked at no tool')
    print(f'scanned {scanned} of {wanted} tools: ' + (f'{bad} failed the safety scan' if bad else 'all clean'))
    return 1 if bad else 0


BAD_TOOL = """<!doctype html><html lang="en"><title>Bad tool</title><!-- a bad tool, kept as a test -->
<script src="https://example.com/track.js"></script><script>fetch('/who'); document.cookie = 'a=1'</script></html>"""


def self_test():
    import contextlib, io, tempfile
    ok = True

    def case(name, make, code, words):
        nonlocal ok
        with tempfile.TemporaryDirectory() as d:
            make(Path(d))
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                got = run(Path(d))
            good = got == code and all(w in buf.getvalue() for w in words)
            ok = ok and good
            print(f'{"ok  " if good else "FAIL"} {name}' + ('' if good else f': exit {got}\n{buf.getvalue()}'))

    def tool(root, name, **files):
        (root / name).mkdir()
        for f, text in files.items():
            (root / name / f.replace('__', '.')).write_text(text, encoding='utf-8')

    clean = '<!doctype html><html lang="en"><title>Clean</title><!-- x --><p>Hello</p></html>'
    case('the bad tool fails, unbuilt, from its src.html',
         lambda r: (tool(r, 'bad', src__html=BAD_TOOL, tool__json='{}'), tool(r, 'good', src__html=clean)), 1,
         ['FAIL  bad', 'loads a file from another server', 'fetch()', 'cookies', 'scanned 2 of 2'])
    case('a tool with tool.json and no page fails as not scanned',
         lambda r: (tool(r, 'gone', tool__json='{}'), tool(r, 'good', src__html=clean)), 1,
         ['FAIL  gone: not scanned', 'scanned 1 of 2'])
    case('a tool that cannot be built fails as not scanned',
         lambda r: tool(r, 'broken', src__html=clean + '"json:nothere"'), 1, ['FAIL  broken: not scanned'])
    case('a folder with no tools fails', lambda r: tool(r, 'idea', spec__md='later'), 1, ['looked at no tool'])
    case('a clean tool passes', lambda r: tool(r, 'good', src__html=clean), 0, ['scanned 1 of 1 tools: all clean'])
    print('check_safety self-test: ' + ('all passed' if ok else 'FAIL'))
    return 0 if ok else 1


def main():
    return self_test() if '--self-test' in sys.argv[1:] else run(ROOT / 'tools')


if __name__ == '__main__':
    sys.exit(main())
