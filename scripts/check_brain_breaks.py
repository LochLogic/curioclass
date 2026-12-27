r"""Check the Brain Breaks cards (data/closet/brain-breaks/<id>.md). against docs/SUPPLY-CLOSET-PLAN.md (Brain Breaks).

    python scripts/check_brain_breaks.py              check every card, exit 1 on any problem
    python scripts/check_brain_breaks.py --self-test  break a good card in known ways and see each one caught

A card is "key: value" header lines, a blank line, then the ## parts: "Use this: <heading>" (optional; the jokes,
twisters, song or calls), "What to do" (numbered steps), "Seated way", "Landing line". `walk` is the seconds each step
takes and then the landing line, found by walking through the card; `seconds` is their sum and has to fit `length`.
`goes` is how many times the card is fresh ("many" when it does not run out). `spanish` starts "yes" or "no: why".
A list line
"- setup || punchline" keeps the punchline hidden on the card's page until the teacher opens it.
There are 5 kinds x 4 bands, 9 cards in each box, 3 of each length, and no joke, twister or call is used on two cards.
Each run of three (order 1 to 3, 4 to 6, 7 to 9) prints as one page. build_site.py uses load() for
/closet/brain-breaks/ and runs problems() and set_problems(), so a bad card stops a closet build.
"""
import html, re, sys
from collections import Counter
from itertools import groupby
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / 'data' / 'closet' / 'brain-breaks'
KINDS = {'jokes': 'Jokes', 'twisters': 'Tongue twisters', 'call': 'Call and response', 'leader': 'Leader games',
         'stretch': 'Stretch and calm'}
BANDS = {'k-2': 'Grades K-2', '3-5': 'Grades 3-5', '6-8': 'Grades 6-8', '9-12': 'Grades 9-12'}
LENGTHS = {'quick': (25, 35), 'short': (60, 120), 'full': (175, 240)}  # seconds, steps plus landing line
NOISE = {'quiet', 'medium', 'loud'}
SPACE = {'at desks', 'beside desks', 'open floor'}
HEADER = ['title', 'idea', 'kind', 'band', 'order', 'length', 'seconds', 'walk', 'noise', 'space', 'goes', 'spanish', 'source']
PARTS = ['What to do', 'Seated way', 'Landing line']
USE = 'Use this: '
PER_BOX = 9  # three printed pages of three
CALM = 2  # quiet cards, and cards done at desks, every box needs at least this many of each
WORDS = (60, 260)  # per card, so three fit on a printed page


def parse(text, name):
    head, _, body = text.partition('\n\n')
    c = {'id': name, 'bad_lines': [], 'body': body}
    for line in head.splitlines():
        k, sep, v = line.partition(':')
        if sep and k in HEADER and k not in c:
            c[k] = v.strip()
        else:
            c['bad_lines'].append(line)
    c['parts'] = [(m.group(1).strip(), m.group(2).strip())
                  for m in re.finditer(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)', body, re.M | re.S)]
    c['steps'] = re.findall(r'^\d+\. (.*)', dict(c['parts']).get('What to do', ''), re.M)
    found = dict(c['parts'])
    use = c['parts'][0] if c['parts'] and c['parts'][0][0].startswith(USE) else None
    c['url'] = f'/closet/brain-breaks/{name}/'
    c['use'] = use and dict(head=use[0][len(USE):], screen=use_html(use[1], True), paper=use_html(use[1], False),
                            hidden='||' in use[1])
    c['html'] = {k: markdown.markdown(found.get(k, '')) for k in PARTS}
    c['time'] = clock(c.get('seconds', ''))
    return c


def inline(text):
    return re.sub(r'^<p>|</p>$', '', markdown.markdown(html.escape(text.strip(), quote=False)))


def use_html(text, hide):
    """The jokes, twisters or calls as HTML. On screen a punchline sits closed in <details>; on paper it follows its setup."""
    out = []
    for hidden, lines in groupby(text.splitlines(), lambda line: '||' in line):
        if not hidden:
            # A list and the plain line beside it need a blank line between them, or markdown runs them together.
            runs = ['\n'.join(re.sub(r'^(?![-|]|$)(.*)', r'\1  ', line) for line in run)
                    for _, run in groupby(lines, lambda line: line.startswith('- '))]
            out.append(markdown.markdown('\n\n'.join(runs), extensions=['tables', 'sane_lists']))
            continue
        pairs = [[inline(p) for p in re.sub(r'^- ', '', line).split('||')] for line in lines]
        if hide:
            out += [f'<details class="brk-joke"><summary>{a}</summary><p>{b}</p></details>' for a, b in pairs]
        else:
            out.append('<ul>' + ''.join(f'<li>{a} <b>{b}</b></li>' for a, b in pairs) + '</ul>')
    return '\n'.join(out)


def clock(seconds):
    """'30 seconds', '1\u00bd minutes': the time on a card, to the nearest half minute."""
    if not seconds.isdigit():
        return ''
    halves = max(1, round(int(seconds) / 30))
    if halves == 1:
        return '30 seconds'
    return f"{halves // 2}{'\u00bd' if halves % 2 else ''} minute{'' if halves == 2 else 's'}"


def load():
    return {f.stem: parse(f.read_text(encoding='utf-8'), f.stem) for f in sorted(CARDS.glob('*.md'))}


def problems(c):
    out = []
    say = lambda msg: out.append(f"{c['id']}.md: {msg}")
    for line in c['bad_lines']:
        say(f'header line {line!r}')
    for k in HEADER:
        if not c.get(k):
            say(f'no {k}')
    for k, allowed in (('kind', KINDS), ('band', BANDS), ('length', LENGTHS), ('noise', NOISE), ('space', SPACE)):
        if c.get(k) and c[k] not in allowed:
            say(f'{k} {c[k]!r}')
    if not re.fullmatch(r'many|[1-9]\d*', c.get('goes', 'many')):
        say(f"goes {c['goes']!r}")
    if not re.match(r'yes\b|no: \S', c.get('spanish', 'yes')):
        say('spanish must start "yes" or "no: why"')
    found = [name for name, _ in c['parts']]
    if found and found[0].startswith(USE):
        found = found[1:]
    if found != PARTS or not all(text for _, text in c['parts']):
        say(f'parts {found}')
    if not 3 <= len(c['steps']) <= 6:
        say(f"{len(c['steps'])} steps, want 3 to 6")
    walk = [int(n) for n in c.get('walk', '').split() if n.isdigit()]
    if len(walk) != len(c['steps']) + 1:
        say(f"walk has {len(walk)} numbers for {len(c['steps'])} steps and a landing line")
    if str(sum(walk)) != c.get('seconds'):
        say(f"walk adds to {sum(walk)}, seconds says {c.get('seconds')}")
    lo, hi = LENGTHS.get(c.get('length'), (0, 9999))
    if not lo <= sum(walk) <= hi:
        say(f"{sum(walk)} seconds is not {c.get('length')} ({lo} to {hi})")
    for line in c['body'].splitlines():
        if '||' in line and not re.fullmatch(r'- [^|]*\S \|\| \S[^|]*', line):
            say(f'hidden punchline line {line!r}')
    if len(c.get('idea', '').split()) > 20:
        say('idea over 20 words')
    words = len(re.findall(r"[A-Za-z0-9']+", c['body']))
    if not WORDS[0] <= words <= WORDS[1]:
        say(f'{words} words, want {WORDS[0]} to {WORDS[1]}')
    whole = ' '.join(c.get(k, '') for k in HEADER) + '\n' + c['body']
    if re.search('[\u2013\u2014]| -- ', whole):
        say('em or en dash')
    if re.search(r'\bCurio\b(?! Class)', whole):
        say('"Curio" alone')
    if re.search(r'\b(close|shut) your eyes|\beyes closed', c['body'], re.I):
        say('asks for closed eyes')
    return out


def set_problems(cards):
    out = []
    for kind in KINDS:
        for band in BANDS:
            box = [c for c in cards.values() if (c.get('kind'), c.get('band')) == (kind, band)]
            if sorted(c.get('order', '') for c in box) != [str(i) for i in range(1, PER_BOX + 1)]:
                out.append(f'{kind} {band}: {len(box)} cards, want {PER_BOX} ordered 1 to {PER_BOX}')
            each = Counter(c.get('length') for c in box)
            if any(each[n] != PER_BOX // len(LENGTHS) for n in LENGTHS):
                out.append(f'{kind} {band}: want {PER_BOX // len(LENGTHS)} cards of each length')
            for k, v in (('noise', 'quiet'), ('space', 'at desks')):
                if sum(c.get(k) == v for c in box) < CALM:
                    out.append(f'{kind} {band}: fewer than {CALM} cards {v}')
    for title, n in Counter(c.get('title', '').lower() for c in cards.values()).items():
        if n > 1:
            out.append(f'title {title!r} used {n} times')
    seen = {}
    for c in cards.values():
        for line in use_lines(c.get('body', '')):
            if seen.setdefault(line, c['id']) != c['id']:
                out.append(f"{c['id']} and {seen[line]} both use {line!r}")
    return out


def use_lines(body):
    """The list lines before the steps (jokes without their answers, twisters, calls), plain words only, four words or more."""
    for line in re.findall(r'^- (.*)', body.partition('## What to do')[0], re.M):
        words = re.findall(r"[a-z0-9']+", line.partition('||')[0].lower())
        if len(words) > 3:
            yield ' '.join(words)


def self_test():
    good = ('title: Test\nidea: A test.\nkind: jokes\nband: k-2\norder: 1\nlength: quick\nseconds: 30\nwalk: 10 10 5 5\n'
            'noise: quiet\nspace: at desks\ngoes: many\nspanish: yes\nsource: Written for this card.\n\n'
            '## What to do\n1. One.\n2. Two.\n3. Three ' + 'word ' * 60 + '\n\n## Seated way\nSit.\n\n'
            '## Landing line\n"Eyes here."\n')
    assert problems(parse(good, 'good')) == [], problems(parse(good, 'good'))
    for old, new, want in [
            ('kind: jokes', 'kind: joke', "kind 'joke'"), ('source: Written for this card.\n', '', 'no source'),
            ('walk: 10 10 5 5', 'walk: 10 10 10', 'walk has 3'), ('seconds: 30', 'seconds: 31', 'walk adds to 30'),
            ('length: quick', 'length: full', 'is not full'), ('3. Three', 'Three', '2 steps'),
            ('## Seated way\nSit.\n\n', '', 'parts'), ('Sit.', 'Sit \u2014 now.', 'dash'),
            ('Sit.', 'Curio says sit.', 'alone'), ('Sit.', 'Close your eyes.', 'closed eyes'),
            ('spanish: yes', 'spanish: no', 'spanish must'), ('goes: many', 'goes: lots', "goes 'lots'"),
            ('Sit.', '- One || two || three', 'hidden punchline'), ('idea: A test.\n', '', 'no idea'),
            ('word ' * 60, 'word ', 'words, want')]:
        assert old in good, old
        found = problems(parse(good.replace(old, new), 'bad'))
        assert any(want in p for p in found), (want, found)
    assert '<summary>Why?</summary><p>Because.</p>' in use_html('- Why? || Because.', True)
    assert '<li>Why? <b>Because.</b></li>' in use_html('- Why? || Because.', False)
    assert use_html('Sing.\n- One\n- Two\nAgain.', True).count('<li>') == 2, 'a list beside plain lines'
    assert use_html('- One\nAgain.', True).endswith('<p>Again.  </p>')
    assert [clock(s) for s in ('30', '60', '88', '210')] == ['30 seconds', '1 minute', '1\u00bd minutes', '3\u00bd minutes']
    full = {}
    for kind in KINDS:
        for band in BANDS:
            for i in range(1, PER_BOX + 1):
                name = f'{kind}{band}{i}'
                full[name] = dict(id=name, kind=kind, band=band, order=str(i), length=list(LENGTHS)[i % 3], title=name,
                                  noise='quiet', space='at desks', body='')
    assert set_problems(full) == []
    short = dict(full)
    short.pop('jokesk-21')
    assert any('8 cards' in p for p in set_problems(short))
    same = {k: dict(c, length='quick') for k, c in full.items()}
    assert len(set_problems(same)) == len(KINDS) * len(BANDS)
    for key, value, want in (('noise', 'loud', 'cards quiet'), ('space', 'open floor', 'cards at desks')):
        assert any(want in p for p in set_problems({k: dict(c, **{key: value}) for k, c in full.items()})), want
    twice = dict(full)
    for k, line in (('jokesk-21', '- Why did the hen sit? || One.'), ('jokes3-51', '- Why did the *hen* sit? || Two.')):
        twice[k] = dict(full[k], body=f'## Use this: X\n{line}\n\n## What to do\n')
    assert any('both use' in p for p in set_problems(twice))
    print('check_brain_breaks self-test: ok')


def main():
    if '--self-test' in sys.argv:
        self_test()
        return 0
    cards = load()
    found = [p for c in cards.values() for p in problems(c)] + set_problems(cards)
    for p in found:
        print(p)
    print(f'{len(cards)} cards checked, {len(found)} problems')
    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main())
