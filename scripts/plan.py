"""Course plans as data: gates, generated tables, reading packs, defect ledger.

    python -X utf8 scripts/plan.py check  [course]            gates; exit 1 on any failure
    python -X utf8 scripts/plan.py --self-test                check the scored-material rules and the plan-lag notes
    python -X utf8 scripts/plan.py tables [course]            rewrite the generated blocks in the plan files
    python -X utf8 scripts/plan.py pack   <course> <unit>     print one agent's reading pack
    python -X utf8 scripts/plan.py defect [--status=open|fixed|rejected] [--made-at=STAGE] <course> <artifact> <layer> <found_by> <kind> "<summary>" [ref]
    python -X utf8 scripts/plan.py defects                    counts by reader and layer
    python -X utf8 scripts/plan.py reserve <course> <unit>    write the unit's fact triples into its generator

Facts live in data/plans/<course>/ (parts, days, items, wrongs, errors). The plan files in
docs/courses/<course>/ keep prose for judgment; their tables are generated between
<!-- gen:NAME --> and <!-- /gen --> markers. See data/plans/README.md.
"""
import ast, csv, io, re, sys, datetime
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLANS = ROOT / 'data' / 'plans'
DOCS = ROOT / 'docs' / 'courses'
LESSON_MIN = 50          # the lesson part of a 60 minute day (scope and sequence: warm-up 5, lesson about 50, exit 5)
DAY_MIN = 60             # the default; check() sets both from the course's frame (data/plans/frames.csv minutes_max)
KINDS = {'Understanding', 'Fluency', 'Application', 'Check', 'Respond'}
MARKS = {'key', 'light'}
LESSON_KINDS = {'example', 'tool', 'fix', 'practice', 'challenge'}   # rows a lesson day adds; all count as taught
CHECKS = {'readiness', 'end', 'exit'} | LESSON_KINDS
READERS = {'script', 'expert', 'cheap', 'sensitivity', 'answer-key', 'sara', 'teacher', 'student', 'cory', 'writer'}


VERSION_SUFFIX = re.compile(r'-?v\d+$')   # s10-E2v2, s03-X42-v2, s06-P107-scale-v2


def suffix_baseline():
    """(course, item_id) of the 636 suffixed ids that existed at consolidation 4.H; stripped as each course is next
    reviewed (remove the row then)."""
    p = PLANS / 'item-suffix-baseline.csv'
    if not p.exists():
        return set()
    with io.open(p, encoding='utf-8', newline='') as f:
        return {(r['course'], r['item_id']) for r in csv.DictReader(f)}


def rows(course, name):
    p = PLANS / course / (name + '.csv')
    if not p.exists():
        return []
    with io.open(p, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def course_meta(course):
    """(subject, grade, day minutes) of a plan folder, read from data/plans/frames.csv by frame slug or legacy plan id
    (math-4), so a course needs no subject-grade name (biology, algebra-i). None when the course has no frame row."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import frame
    m = frame.meta(course)
    if not m:
        return None
    mins = int(m['minutes_max']) if (m.get('minutes_max') or '').isdigit() else 60
    return m['subject'], m['grade'], mins


def plan_read(f):
    """A written plan with its facts rendered from data beside the prose (plan_facts.merged, 4.E2)."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import plan_facts
    return plan_facts.read(f)


def day_range(course):
    """(least, most) minutes a day of the course, from its frame; (60, 60) when the frame states none."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import frame
    m = frame.meta(course) or {}
    lo, hi = m.get('minutes_min') or '', m.get('minutes_max') or ''
    hi = int(hi) if hi.isdigit() else 60
    return (int(lo) if lo.isdigit() else hi), hi


def courses():
    return sorted(d.name for d in PLANS.iterdir() if d.is_dir())


# ------------------------------------------------------------------ recomputing a key
class _Frac(ast.NodeTransformer):
    def visit_Constant(self, n):
        if isinstance(n.value, int) and not isinstance(n.value, bool):
            return ast.copy_location(ast.Call(ast.Name('F', ast.Load()), [n], []), n)
        return n


def compute(expr):
    """Evaluate one expression exactly. ';' stands for ',' so cells stay simple. Only arithmetic,
    comparisons, and/or, F(a;b) fractions, len and set literals are allowed."""
    tree = ast.parse(expr.replace(';', ','), mode='eval')
    for n in ast.walk(tree):
        if isinstance(n, (ast.Attribute, ast.Subscript, ast.Lambda, ast.Import, ast.ImportFrom)):
            raise ValueError('not allowed in a compute cell: ' + type(n).__name__)
        if isinstance(n, ast.Call) and not (isinstance(n.func, ast.Name) and n.func.id in ('F', 'len')):
            raise ValueError('only F() and len() may be called')
        if isinstance(n, ast.Name) and n.id not in ('F', 'len', 'True', 'False'):
            raise ValueError('unknown name ' + n.id)
    tree = ast.fix_missing_locations(_Frac().visit(tree))
    return eval(compile(tree, '<compute>', 'eval'), {'__builtins__': {}}, {'F': Fraction, 'len': len})


def parse_value(v):
    v = v.strip().replace(',', '')
    if v in ('True', 'False'):
        return v == 'True'
    m = re.fullmatch(r'(\d+) (\d+)/(\d+)', v)
    if m:
        return int(m[1]) + Fraction(int(m[2]), int(m[3]))
    return Fraction(v)


def partset(i):
    """The parts one item tests: a cell may name several, "f, g", when one printed item checks two verbs."""
    return {x.strip() for x in i['part'].split(',') if x.strip()}


def split(cell):
    return [c.strip() for c in cell.split('|')] if cell.strip() else []


def check_key(label, comp, val, fails):
    cs, vs = split(comp), split(val)
    if len(cs) != len(vs):
        fails.append('%s: %d compute parts but %d values' % (label, len(cs), len(vs))); return
    for c, v in zip(cs, vs):
        try:
            got, want = compute(c), parse_value(v)
        except Exception as e:
            fails.append('%s: cannot evaluate "%s" (%s)' % (label, c, e)); continue
        if got != want:
            fails.append('%s: key says %s but %s = %s' % (label, v, c, got))


def step_results(i):
    """What a row's student works out: the result of every multiplication and division in its compute cells, and
    its values, as canon() strings (63 / 9 + 48 gives 7 and 55)."""
    out = set()
    for c in split(i['compute']):
        try:
            tree = ast.parse(c.replace(';', ','), mode='eval')
        except SyntaxError:
            continue
        for n in ast.walk(tree):
            if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Mult, ast.Div)):
                try:
                    out.add(canon(compute(ast.unparse(n))))
                except Exception:
                    pass
    for v in split(i['value']):
        try:
            out.add(canon(parse_value(v)))
        except (ValueError, ZeroDivisionError):
            pass
    return out


def left_to_right(expr):
    """Every running value of an expression of whole numbers and + - * / worked strictly left to right, ignoring
    the order of operations: '18+7*7' gives [18, 25, 175]. None if it has brackets or anything else."""
    toks = re.findall(r'\d+|[-+*/]', expr.replace(' ', ''))
    if not toks or ''.join(toks) != expr.replace(' ', '') or not toks[0].isdigit():
        return None
    acc, out = Fraction(int(toks[0])), [Fraction(int(toks[0]))]
    for op, n in zip(toks[1::2], toks[2::2]):
        n = Fraction(int(n))
        acc = acc + n if op == '+' else acc - n if op == '-' else acc * n if op == '*' else acc / n if n else acc
        out.append(acc)
    return out


GRADE_MULT = {'4': (9999, 9, 99)}   # grade 4: four digits by one digit, or two digits by two digits


def over_limit(expr, course):
    """True when the expression multiplies past what the course's grade multiplies (for a wrong answer's sign)."""
    cm = course_meta(course)
    lim = GRADE_MULT.get(cm[1] if cm else course.rsplit('-', 1)[-1])
    if not lim:
        return False
    try:
        tree = ast.parse(expr.split('|')[0].replace(';', ','), mode='eval')
    except SyntaxError:
        return False
    for n in ast.walk(tree):
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mult):
            try:
                a, b = sorted(abs(compute(ast.unparse(x))) for x in (n.left, n.right))
            except Exception:
                continue
            if a == int(a) and b == int(b) and a % 10 and b % 10:   # multiples of 10 are inside the rule
                if not ((a <= lim[1] and b <= lim[0]) or (a <= lim[2] and b <= lim[2])):
                    return True
            elif a == int(a) and b == int(b) and a > lim[2] and b > lim[2]:
                return True
    return False


def numbers(text):
    """The set of numbers in a stem or example: used for the no-reuse rule."""
    t = re.sub(r'\b(?:MP|E|day|Day|unit|section|lesson|item|items)\.? ?\d+', ' ', text)
    t = re.sub(r'\b\d+ min\b', ' ', t)   # minutes in a day row are time, not taught numbers
    # labels, not taught numbers (social studies probe, unit 5): source and component names (W1, P2, R3), drafts,
    # essays and unit ranges (draft 1, units 1 to 4)
    t = re.sub(r'\b[A-Z]\d\b|\b(?:[Dd]rafts?|[Ee]ssays?|units) \d+(?: (?:to|and) \d+)?', ' ', t)
    t = re.sub(r'\((?:a|b|c|d|e|f)\)', ' ', t)
    # a fraction is one number (unit 3: 2/3 is not the numbers 2 and 3); a mixed number stays one too
    return frozenset(re.findall(r'\d+(?: \d+/\d+|/\d+)?(?:,\d{3})*', t))



# ------------------------------------------------------------------ reserved numbers
RESERVED = {('math-4', '11'): 'site/assets/gen/measure-shapes.js'}   # (course, unit): the generator that serves it


def canon(v):
    """One number as the generator writes it: a whole number, or a fraction in lowest terms ("27/2")."""
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator)


def facts(i, stem=True):
    """The fact triples a row teaches or checks, as sorted tuples of canon() strings, matched in any order:
    (side, side, area) for an area or a side from an area, (side, side, perimeter) for a perimeter or a side from
    a perimeter. Read from the compute cell, plus both measures of any rectangle the stem names by two numbers."""
    out = set()
    # a fraction rule ("2/3 = (2 x 4)/(3 x 4) = 8/12") multiplies top and bottom by one number: its products are
    # not facts a row teaches (unit 3 reads), so its Mult and Div terms add nothing
    rule = bool(re.search(r'\d+/\d+\s*=\s*(?:\(|\d+/\d+)', i.get('answer', '')))

    def add(*xs):
        if rule:
            return
        if all(isinstance(x, Fraction) and x > 0 for x in xs):
            out.add(tuple(sorted(canon(x) for x in xs)))

    def is_add(n):
        return isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add)

    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant):
            return Fraction(n.value) if isinstance(n.value, int) and not isinstance(n.value, bool) else None
        if isinstance(n, ast.Call) and getattr(n.func, 'id', '') == 'F' and len(n.args) == 2:
            a, b = ev(n.args[0]), ev(n.args[1])
            return a / b if a is not None and b else None
        if isinstance(n, ast.BinOp):
            a, b = ev(n.left), ev(n.right)
            if a is None or b is None:
                return None
            if isinstance(n.op, ast.Add):
                r = a + b
                if is_add(n.left) and ast.dump(n.left) == ast.dump(n.right):   # (l + w) + (l + w)
                    add(ev(n.left.left), ev(n.left.right), r)
                return r
            if isinstance(n.op, ast.Sub):
                return a - b
            if isinstance(n.op, ast.Mult):
                r = a * b
                dbl = n.right if a == 2 else n.left if b == 2 else None
                if dbl is not None and is_add(dbl):
                    add(ev(dbl.left), ev(dbl.right), r)          # 2 × (l + w)
                else:
                    add(a, b, r)
                return r
            if isinstance(n.op, ast.Div) and b:
                r = a / b
                L = n.left
                if (b == 2 and isinstance(L, ast.BinOp) and isinstance(L.op, ast.Sub) and isinstance(L.right, ast.BinOp)
                        and isinstance(L.right.op, ast.Mult)):   # (P - 2 × l) ÷ 2
                    m = L.right
                    add(ev(L.left), ev(m.right) if ev(m.left) == 2 else ev(m.left), r)
                else:
                    add(a, b, r)
                return r
            return None
        for c in ast.iter_child_nodes(n):
            ev(c)
        return None

    for c in split(i['compute']):
        try:
            ev(ast.parse(c.replace(';', ','), mode='eval'))
        except SyntaxError:
            pass
    ns = [parse_value(x) for x in numbers(i['stem'])] if stem else []
    if len(ns) == 2:
        add(ns[0], ns[1], ns[0] * ns[1])
        add(ns[0], ns[1], 2 * (ns[0] + ns[1]))
    return out


def reserved_js(items, st):
    """Every fact triple the unit teaches or checks, as a JS array literal, sorted for a stable diff."""
    ts = sorted({t for i in items if i['stretch'] == st and i['check'] in CHECKS for t in facts(i)})
    return '[' + ', '.join('[' + ', '.join("'%s'" % n for n in t) + ']' for t in ts) + ']'


def reserve(course, st):
    if (course, st) not in RESERVED:   # a unit with no generator: the no-reuse gates in check() guard it
        print('%s unit %s: no generator to write; plan.py check guards its reserved numbers' % (course, st))
        return
    js = ROOT / RESERVED[(course, st)]
    t = js.read_text(encoding='utf-8')
    new = re.sub(r'const RESERVED_S%s = .*?;' % st, lambda m: 'const RESERVED_S%s = %s;' % (st, reserved_js(rows(course, 'items'), st)), t, count=1, flags=re.S)
    js.write_text(new, encoding='utf-8')
    print('%s: RESERVED_S%s %s' % (js.relative_to(ROOT), st, 'rewritten' if new != t else 'already current'))

# ------------------------------------------------------------------ the gates
def one_ungrouping(a, b):
    """For a - b with exactly one place that must ungroup (and no zero to cross): the answers of error F (the smaller
    digit from the larger in each place) and of error G (the small 1 written, the next place left as it was).
    None for any other difference."""
    da, db = [int(c) for c in reversed(str(a))], [int(c) for c in reversed(str(b))]
    db += [0] * (len(da) - len(db))
    if len(db) > len(da) or a <= b:
        return None
    need = [j for j in range(len(da)) if da[j] < db[j]]
    if len(need) != 1 or need[0] + 1 >= len(da) or da[need[0] + 1] == 0 or da[need[0] + 1] - 1 < db[need[0] + 1]:
        return None
    f = sum(abs(x - y) * 10 ** j for j, (x, y) in enumerate(zip(da, db)))
    return f, a - b + 10 ** (need[0] + 1)


def trade_places(m):
    """The places (ones 0) that carry in a sum, or that must ungroup in a difference, from a match of a+b or a-b."""
    a, b = int(m[1]), int(m[3])
    da, db = [int(c) for c in reversed(str(a))], [int(c) for c in reversed(str(b))]
    n = max(len(da), len(db))
    da += [0] * (n - len(da)); db += [0] * (n - len(db))
    out, c = set(), 0
    for j in range(n):
        if m[2] == '+':
            c = (da[j] + db[j] + c) // 10
            if c:
                out.add(j)
        else:
            t = da[j] - c
            c = 1 if t < db[j] else 0
            if c:
                out.add(j)
    return out


def first_days():
    """Each grade 4 standard's first day in the scope and sequence (docs/courses/math-4-spine.md)."""
    out, p = {}, DOCS / 'math-4-spine.md'
    if not p.exists():
        return out
    for ln in p.read_text(encoding='utf-8').splitlines():
        m = re.match(r'\|\s*\d+\s*\|[^|]*\|[^|]*\|\s*(\d+) to \d+\s*\|([^|]*)\|', ln)
        if m:
            for code in re.findall(r'4\.[A-Z]+\.[A-Z]\.\d+', m[2]):
                out[code] = min(out.get(code, 999), int(m[1]))
    return out


SPEECH = re.compile(r'\b(?:says|said|wrote|writes|asks|asked|thinks|claims|answers|answered|reads)[,:]?\s*$', re.I)
DIRECTION = re.compile(r'^\s*No (?:drawing|line(?: given)?|strips?|grid)\b')


def word_rules(table, units):
    """([(pattern, use, reason, unit set or None)], failures) from words.csv rows. The optional `unit` column holds one
    unit or a list ("1" or "1; 2"); blank or no column is the whole course. A unit the course does not have fails, and
    its rule stays on the whole course, so a typo never switches a rule off."""
    rules, fails = [], []
    for k, w in enumerate(table, 2):
        cell = (w.get('unit') or '').strip()
        got = {x.strip() for x in cell.split(';') if x.strip()}
        bad = sorted(got - units)
        if bad or (cell and not got):
            fails.append('words.csv row %d: unit "%s" is not a unit of the course; write 1, or 1; 2, or leave it blank for '
                         'the whole course' % (k, '; '.join(bad) or cell))
            got = set()
        rules.append((w['pattern'], w['use'], w['reason'], got or None))
    return rules, fails


def word_breaks(item, rules):
    """[(use, reason)] for each word rule an item's stem breaks. An item of no unit (stretch C, blank) is under all."""
    s = (item.get('stretch') or '').strip()
    return [(use, why) for pat, use, why, only in rules
            if (only is None or not s.isdigit() or s in only) and re.search(pat, item['stem'], re.I)]


def words_self_test():
    def hits(stretch, unit):
        row = {'pattern': r'\bcarbon dioxide\b', 'use': 'the gas', 'reason': 'r'}
        if unit is not None:
            row['unit'] = unit
        rules, fails = word_rules([row], {'1', '2', '3'})
        return len(word_breaks({'stretch': stretch, 'stem': 'Where does the carbon dioxide go?'}, rules)), len(fails)
    return [
        ('word rule for unit 1: a unit 1 item is caught', hits('1', '1') == (1, 0)),
        ('word rule for unit 1: a unit 3 item passes', hits('3', '1') == (0, 0)),
        ('word rule for units 1 and 2: 2 is caught, 3 passes', (hits('2', '1; 2'), hits('3', '1; 2')) == ((1, 0), (0, 0))),
        ('word rule with a blank or no unit: every unit is caught',
         {hits(s, u) for s in ('1', '3', 'C') for u in ('', None)} == {(1, 0)}),
        ('word rule for unit 1: a course-level item is still caught', hits('C', '1') == (1, 0)),
        ('word rule for a unit the course lacks: it fails and stays on',
         {hits('3', u) for u in ('9', '1, 2', '1; 9', ';')} == {(1, 1)}),
    ]


def stray_quote(stem):
    """A stem that wraps its student text in quote marks after (or before) plan words: the marks and the plan words
    print on the student page (unit 3 reads, days 23 and 24). A whole-stem quote is stripped by lesson.py, and a
    quote after "says" or inside a sentence ("Say it with "factor"") is a word or a voice, so both pass."""
    s = stem.strip()
    if s.startswith('"') and s.endswith('"') and s.count('"') == 2:
        return None
    for m in re.finditer(r'"([^"]*)"', s):
        pre = s[:m.start()]
        if not SPEECH.search(pre) and (not pre.strip() or re.search(r'[.?!:]\s*$', pre) and not pre.rstrip().endswith(':')):
            return m[1]
    return None


def fractions_of(i):
    """The fractions a row names: in its stem, its answer and the F(a;b) terms of its compute cell."""
    t = i['stem'] + ' ' + i.get('answer', '')
    out = {(int(a), int(b)) for a, b in re.findall(r'(?<![\d/])(\d+)/(\d+)(?![\d/])', t) if int(b)}
    out |= {(int(a), int(b)) for a, b in re.findall(r'F\((\d+);(\d+)\)', i.get('compute', '')) if int(b)}
    return out


def equal_pairs(fr):
    """Pairs of different fractions with the same value, each as a sorted pair of 'a/b' strings."""
    fr = sorted(fr)
    return {tuple(sorted(('%d/%d' % x, '%d/%d' % y))) for k, x in enumerate(fr) for y in fr[k + 1:]
            if x != y and Fraction(*x) == Fraction(*y)}


def register_letters(course, st):
    """The letters each section opener of a unit names in its error table, as {section folder: set of letters}.
    Course-level questions (stretch C) belong to no unit, so they have no opener."""
    out = {}
    if not str(st).isdigit():
        return out
    for op in sorted((ROOT / 'courses' / course).glob('u%02d-*/opener.md' % int(st))):
        t = op.read_text(encoding='utf-8')
        m = re.search(r'## The errors to expect[^\n]*\n(.*?)(?=\n## |\Z)', t, re.S)
        if m:
            out[op.parent.name] = set(re.findall(r'^\|\s*([A-Z])\s*\|', m[1], re.M))
    return out


def written_days(course):
    """Day numbers that have a day file under courses/<course>/."""
    out = set()
    for f in (ROOT / 'courses' / course).glob('u*/d[0-9][0-9][0-9].md'):
        m = re.search(r'^day: (\d+)', f.read_text(encoding='utf-8'), re.M)
        if m:
            out.add(int(m[1]))
    return out


GOAL_SEP = re.compile(r',\s*and\s+|,\s*or\s+|\s+and\s+|\s+or\s+|,\s+')


def goal_clauses(goal):
    """The goal's clauses as (start, end, text) spans, "I can" left off: split at commas, "and" and "or"."""
    st = re.match(r'\s*I can\s+', goal)
    pos, out = st.end() if st else 0, []
    for m in GOAL_SEP.finditer(goal, pos):
        if goal[pos:m.start()].strip():
            out.append((pos, m.start(), goal[pos:m.start()]))
        pos = m.end()
    if goal[pos:].strip():
        out.append((pos, len(goal), goal[pos:]))
    return out


def trace(course, days, items, parts, wrongs, fails, notes):
    """The goal-to-item trace (unit 2 reads, day 8: the exit and item 4 never asked for a later step). days.csv `shows`
    names, for each piece of the day's goal, the exit and end-of-unit items that show it:
    `phrase = id id; phrase = id`. Required on every written day; checked on any row that has it."""
    have = written_days(course)
    byid = {i['item_id']: i for i in items}
    for d in days:
        sh, n = d.get('shows', '').strip(), int(d['day'])
        lab = 'day %d' % n
        if not sh:
            if n in have and d['kind'] in ('Understanding', 'Fluency', 'Application', 'Check'):
                fails.append('%s: days.csv shows is empty; name the exit and end-of-unit items that show each piece '
                             'of the goal ("phrase = id id; phrase = id", data/plans/README.md)' % lab)
            continue
        goal, check_day = d['goal'], d['kind'] == 'Check'
        spans, named = [], []
        for chunk in [c for c in sh.split(';') if c.strip()]:
            if ' = ' not in chunk:
                fails.append('%s: shows piece "%s" is not "phrase = id id"' % (lab, chunk.strip()[:40]))
                continue
            ph, ids = chunk.split(' = ', 1)
            ph, ids = ph.strip(), ids.split()
            at = goal.lower().find(ph.lower())
            if at < 0:
                fails.append('%s: shows phrase "%s" is not in the goal "%s"' % (lab, ph, goal))
            else:
                spans.append((at, at + len(ph)))
            if ids == ['none'] and not check_day:
                # a set-up piece of the goal (start a living record, observe the class animals) that no question can
                # honestly show: named, and read as a note (science ladder report, 2026-11-19: grade 3 days 18, 37)
                notes.append('%s: the goal piece "%s" is set-up, shown by no item; is it really set-up?' % (lab, ph))
                continue
            if not ids:
                fails.append('%s: shows phrase "%s" names no item' % (lab, ph))
            ok = []
            for r in ids:
                i = byid.get(r)
                if i is None:
                    fails.append('%s: shows names %s, which has no row in items.csv' % (lab, r))
                elif check_day and not (i['check'] == 'end' and i['day'] == d['day']):
                    fails.append('%s: shows names %s; an assessment day names its own end-of-unit items' % (lab, r))
                elif not check_day and not ((i['check'] == 'exit' and i['day'] == d['day'])
                                            or (i['check'] == 'end' and i['stretch'] == d['stretch'])):
                    fails.append('%s: shows names %s, which is neither an exit of day %d nor an end-of-unit item of '
                                 'unit %s' % (lab, r, n, d['stretch']))
                else:
                    ok.append(i)
            named += ok
            if ok and not check_day and not any(i['check'] == 'exit' for i in ok):
                notes.append('%s: the goal piece "%s" is shown by no exit of the day, only by %s; does the exit '
                             'check the goal?' % (lab, ph, ', '.join(i['item_id'] for i in ok)))
        if check_day:
            # a unit assessment may run over several days (a check day, a product day): the parts are covered by the
            # end items every day of the unit names, read on the unit's last check day (science ladder report,
            # 2026-11-19: kindergarten day 18 holds weather, day 19 holds forecasts)
            if n != max(int(x['day']) for x in days if x['stretch'] == d['stretch'] and x['kind'] == 'Check'):
                continue
            ids = [r for x in days if x['stretch'] == d['stretch']
                   for c in x.get('shows', '').split(';') if ' = ' in c for r in c.split(' = ', 1)[1].split()]
            got = {(byid[r]['code'], p) for r in ids if r in byid and byid[r]['check'] == 'end'
                   for p in partset(byid[r])}
            miss = [p for p in parts if p['stretch'] == d['stretch'] and (p['code'], p['part']) not in got]
            if miss:
                fails.append('%s: the items shows names miss part(s) %s of parts.csv' % (
                    lab, ', '.join('%s (%s)' % (p['code'], p['part']) for p in miss)))
            continue
        for a, b, txt in goal_clauses(goal):
            if not any(s < b and a < e for s, e in spans):
                fails.append('%s: the goal piece "%s" names no item in shows' % (lab, txt.strip()))
        if named and not any(i['check'] == 'exit' or (i['check'] == 'end' and i['day'] == d['day']) for i in named):
            fails.append('%s: shows names no exit of the day; the exit ticket must check the goal' % lab)
        if named and not any(i['check'] == 'end' for i in named):
            notes.append('%s: shows names no end-of-unit item; the unit assessment does not see this goal' % lab)


# ------------------------------------------------------------------ cross-day files (data/plans/README.md, 2026-11-13)
DECISIONS = {'keep', 'split', 'merge', 'cut', 'ours'}
HARMS = {'yes', 'no', 'unclear'}
MATERIAL_SCORE_CHECKS = ('end', 'mid', 'course')


def day_file(course, n):
    """A day's file, found the way lesson.py finds the next day: any section folder of the course."""
    return next(iter(sorted((ROOT / 'courses' / course).glob('u*/d%03d.md' % n))), None)


def day_list(cell):
    xs = cell.split()
    return [int(x) for x in xs] if xs and all(x.isdigit() for x in xs) else None


def material_score_days(material, check_days, course_days=None):
    """Days when earlier work is scored, or None for a table without the scored column.

    Named score days may fall outside used_days: work can be scored after class, with no child using it that day."""
    if 'scored' not in material:
        return None
    cells = (material['scored'] or '').split()
    if cells == ['no']:
        return set()
    if not cells or cells[0] != 'yes':
        raise ValueError('mark scored as yes, no, or yes followed by score days')
    made = day_list(material.get('made_day') or '')
    used = day_list(material.get('used_days') or '')
    if not made or len(made) != 1 or not used:
        raise ValueError('scored needs a made_day and a list of used_days')
    later = {day for day in used if day > made[0]}
    if len(cells) == 1:
        score_days = later.intersection(check_days)
        if not score_days:
            raise ValueError('scored yes needs a later assessment in used_days or explicit score days')
        return score_days
    named = day_list(' '.join(cells[1:]))
    if not named or len(named) != len(set(named)) or min(named) <= made[0] \
            or (course_days is not None and not set(course_days).issuperset(named)):
        raise ValueError('mark scored with distinct score days, all in days.csv and after made_day')
    return set(named)


def names_material(name, text):
    """Whether text names the material, singular or plural alike (probe 4: a singular name failed against a plural)."""
    def norm(x):
        out = []
        for w in re.findall(r'[a-z0-9]+', x.lower()):
            if re.search(r'(?:ches|shes|xes|sses)$', w):
                w = w[:-2]
            elif len(w) > 3 and w.endswith('s') and not w.endswith('ss'):
                w = w[:-1]
            out.append(w)
        return ' %s ' % ' '.join(out)
    return norm(name) in norm(text)


def material_score_failures(materials, days):
    if not materials or 'scored' not in materials[0]:
        return []
    check_days = {int(d['day']) for d in days
                  if d.get('assess') in MATERIAL_SCORE_CHECKS and (d.get('day') or '').isdigit()}
    course_days = {int(d['day']) for d in days if (d.get('day') or '').isdigit()}
    fails = []
    for k, material in enumerate(materials, 2):
        try:
            material_score_days(material, check_days, course_days)
        except ValueError as e:
            fails.append('materials.csv row %d (%s): %s' % (k, material['material'], e))
    return fails


def cross_day(course, days, items, materials, last, fails, notes):
    """The unit 4 test's cross-day facts: hand-backs, materials, reserved examples and the source map. A day inside
    the course's length (frames.csv `days`) that is not in days.csv yet is allowed: its writer picks the row up."""
    known = {int(d['day']): d for d in days}
    parsed = {}

    def exists(n):
        return n in known or 1 <= n <= last

    def parse(n):
        if n not in parsed:
            f = day_file(course, n)
            if f is None:
                parsed[n] = None
            else:
                import lesson   # lesson.py reads a day file; imported here, since it imports this module
                parsed[n] = lesson.parse(f)
        return parsed[n]

    # hand-backs
    byid = {i['item_id']: i for i in items}
    land = {}
    for k, h in enumerate(rows(course, 'handbacks'), 2):
        lab = 'handbacks.csv row %d' % k
        if not (h['from_day'].isdigit() and h['to_day'].isdigit()):
            fails.append('%s: from_day and to_day must be day numbers' % lab)
            continue
        a, b = int(h['from_day']), int(h['to_day'])
        for n in (a, b):
            if not exists(n):
                fails.append('%s: day %d is not a day of the course' % (lab, n))
        if b < a:
            fails.append('%s: to_day %d is not later than from_day %d' % (lab, b, a))
        elif b == a:
            fails += same_day_failures(lab, h, parse(a), byid)
        if h['minutes'] and not h['minutes'].isdigit():
            fails.append('%s: minutes "%s" is not a whole number' % (lab, h['minutes']))
        d = parse(b)
        if d is None:   # not written yet: the slot is checked against the section plan's parts (probe 4, L75)
            land.setdefault((b, h['where']), []).append((lab, int(h['minutes']) if h['minutes'].isdigit() else 0))
            continue
        txt = d['teacher'] + d['student']
        ids = [x for x in h['what'].split() if x in byid]
        named = (re.search(r'\bday %d\b|\bE%d\b' % (a, a), txt, re.I) or any(x in txt for x in ids)
                 or (ids and all(byid[x]['check'] == 'readiness' for x in ids) and re.search(r'readiness', txt, re.I)))
        if not named:
            fails.append('%s: day %d is written but never names day %d (or E%d, or the items sent)' % (lab, b, a, a))
        land.setdefault((b, h['where']), []).append((lab, int(h['minutes']) if h['minutes'].isdigit() else 0))
    def blocks_of(n):
        """The day's timed parts: from the written day, else from its section plan's `## Day N` block."""
        d = parse(n)
        if d is not None:
            return d['blocks'], 'day'
        r = known.get(n)
        if not r or '.' not in r.get('unit', ''):
            return None, None
        a, b2 = r['unit'].split('.', 1)
        f = ROOT / 'docs' / 'courses' / course / ('u%02d-%s.md' % (int(a), b2))
        if not f.exists():
            return None, None
        m = re.search(r'^## Day %d\b.*?(?=^## |\Z)' % n, plan_read(f), re.M | re.S)
        if not m:
            return None, None
        return [(int(x.group(1)), x.group(2).strip(), '') for x in
                re.finditer(r'^- \*\*(\d+) min\. (.+?)\.?\*\*', m.group(0), re.M)], 'section plan'

    slots = {}
    for (b, where), got in sorted(land.items()):
        blocks, src = blocks_of(b)
        if not blocks:
            continue
        w = where.lower()
        if w == 'opening':   # the first timed part after the warm-up
            k = next((j for j, (m, nm, _) in enumerate(blocks) if not nm.lower().startswith('warm-up')), None)
        else:                # words of the part's heading
            k = next((j for j, (m, nm, _) in enumerate(blocks) if w in nm.lower()), None)
        if k is None:
            (fails if src == 'section plan' else notes).append('day %d: hand-backs land in "%s", which names no timed part of the day in its %s (%s); '
                         'name the part in `where`, or give the day a slot for them' % (b, where, src, ', '.join(x for x, _ in got)))
        else:
            slots.setdefault((b, k), []).extend(got)
    # a slot must hold what is routed to it: the fault every probe found by reading (probe 4, later.csv L75). A FAIL
    # while the day is only planned (cheap to fix in the section plan); a note once it is written, since rows marked
    # "only if" are alternatives the writer may already have fitted.
    for (b, k), got in sorted(slots.items()):
        blocks, src = blocks_of(b)
        m, nm, _ = blocks[k]
        tot = sum(x for _, x in got)
        if tot > m:
            (fails if src == 'section plan' else notes).append('day %d: hand-backs need %d minutes in "%s", a %d-minute part in its %s (%s); widen the part '
                         'or route fewer repairs there' % (b, tot, nm, m, src, ', '.join(x for x, _ in got)))

    # materials
    for k, m in enumerate(materials, 2):
        lab = 'materials.csv row %d (%s)' % (k, m['material'])
        used = day_list(m['used_days'])
        if not m['made_day'].isdigit() or not used:
            fails.append('%s: made_day must be a day number and used_days day numbers, space separated' % lab)
            continue
        # a row that prints from a piece file needs that file once the day that makes it is written (from L73, in
        # L75: the kindergarten probe named sheets nobody wrote). A bare name lives beside the day file.
        f0 = day_file(course, int(m['made_day']))
        if f0 is not None:
            here = f0.parent
            for nm in re.findall(r'(?<![\w/.-])((?:[\w-]+/)*[\w-]+\.md)\b', m['material'] + ' ' + m.get('note', '')):
                p = (ROOT / nm) if '/' in nm else (here / nm)
                if '/' in nm:
                    here = p.parent   # a list "dir/sources-42a.md, 42b.md" shortens the names after the first
                if not (p.exists() or ('/' not in nm and any(here.glob('*-' + nm)))):
                    fails.append('%s: names %s, which does not exist; day %s is written, so write the piece or fix '
                                 'the name' % (lab, nm, m['made_day']))
        for n in used:
            if not exists(n):
                fails.append('%s: day %d is not a day of the course' % (lab, n))
            if n < int(m['made_day']):
                fails.append('%s: day %d uses it before day %s makes it' % (lab, n, m['made_day']))
            d = parse(n)
            if d is not None:   # the Materials section is the header's materials and print lines
                said = ' '.join([d['head'].get('materials', ''), d['head'].get('print', ''),
                                 d['secs'].get('Before class', '')])
                if not names_material(m['material'], said):
                    fails.append('%s: day %d is listed, but its materials, print line and Before class never name it'
                                 % (lab, n))
    # and the reverse: a written day that names a material must be in that material's used_days, so a row cannot
    # skip the very days that would fail (s04 re-plan read, finding 3). Longer names are matched first and masked,
    # so "envelope" does not also match inside "envelope of unit-fraction pieces".
    usedby = {}
    for m in materials:
        usedby.setdefault(m['material'].strip().lower(), set()).update(day_list(m['used_days']) or [])
    pats = [(nm, re.compile(r'(?<![\w-])' + re.escape(nm) + r'(?![\w-])'))
            for nm in sorted(usedby, key=len, reverse=True) if nm]
    for n in sorted(set(known) | set(range(1, last + 1))):
        d = parse(n)
        if d is None:
            continue
        said = ' '.join([d['head'].get('materials', ''), d['head'].get('print', ''),
                         d['secs'].get('Before class', '')]).lower()
        for nm, pat in pats:
            if pat.search(said):
                # a short name is also the shorthand of any longer material that contains it ("the envelope")
                if not any(n in usedby[o] for o in usedby if o == nm or re.search(pat, o)):
                    fails.append('materials.csv: day %d names "%s" in its materials, print line or Before class, '
                                 'but no row for it lists day %d in used_days' % (n, nm, n))
                said = pat.sub(' ', said)

    # reserved worked examples: no item of an earlier day gives the same set of numbers
    for k, r in enumerate(rows(course, 'reserved'), 2):
        lab = 'reserved.csv row %d' % k
        if not r['day'].isdigit():
            fails.append('%s: day must be a day number' % lab)
            continue
        if r['item_id'] and r['item_id'] not in byid:
            fails.append('%s: item %s has no row in items.csv' % (lab, r['item_id']))
        want = numbers(r['numbers'])
        for i in items:
            if (want and i['day'].isdigit() and int(i['day']) < int(r['day']) and i['item_id'] != r['item_id']
                    and numbers(i['stem']) == want):
                fails.append('%s: %s on day %s gives %s, saved for day %s' % (lab, i['item_id'], i['day'],
                                                                           r['numbers'], r['day']))

    # the source map
    mapped = {}
    for k, s in enumerate(rows(course, 'source-map'), 2):
        lab = 'source-map.csv row %d (%s)' % (k, s['source'])
        if s['decision'] not in DECISIONS:
            fails.append('%s: decision "%s" is not one of %s' % (lab, s['decision'], ', '.join(sorted(DECISIONS))))
        if s['decision'] in ('cut', 'ours') and not s['why'].strip():
            fails.append('%s: a %s row says why' % (lab, s['decision']))
        ds = day_list(s['days']) if s['days'].strip() else []
        if ds is None:
            fails.append('%s: days must be day numbers, space separated' % lab)
            ds = []
        for n in ds:
            if not exists(n):
                fails.append('%s: day %d is not a day of the course' % (lab, n))
        if s['order_conflict'].strip() and s['harms_learning'] not in HARMS:
            fails.append('%s: an order conflict needs harms_learning (yes, no or unclear)' % lab)
        if s['unit'].strip():
            mapped.setdefault(s['unit'].strip(), set()).update(ds)
    for u, got in sorted(mapped.items()):
        for n in sorted({int(d['day']) for d in days if d['unit'] == u} - got):
            fails.append('source-map.csv: day %d of section %s is in no row' % (n, u))


def unwritten_units(course, parts, items, root=None):
    """The units that items.csv names but nobody has written yet. The last day of a unit gives a few readiness
    questions for the next one, so the next unit has item rows before it has a lesson, and every one of its days then
    failed as "no exit question" (science 7 day 96, 2026-12-22). A unit is unwritten only when all three hold: no row
    in parts.csv, every row in items.csv is a readiness question, and no day page in its folders. With any of these
    it is written, and every check runs."""
    home = (root or ROOT) / 'courses' / course
    checks = {}
    for i in items:
        checks.setdefault(i['stretch'], set()).add(i['check'])
    return {s for s, kinds in checks.items() if s.isdigit() and kinds == {'readiness'}
            and not any(p['stretch'] == s for p in parts)
            and not any(re.fullmatch(r'd\d{3}\.md', f.name) for f in home.glob('u%02d-*/d*.md' % int(s)))}


def check(course):
    global FIRST_DAY
    FIRST_DAY = first_days() if course == 'math-4' else {}
    fails, notes = [], []
    parts, days, items = rows(course, 'parts'), rows(course, 'days'), rows(course, 'items')
    materials = rows(course, 'materials')
    wrongs, errors = rows(course, 'wrongs'), rows(course, 'errors')
    global DAY_MIN, LESSON_MIN
    cm = course_meta(course)
    if cm is None:
        return ['%s: no row in data/plans/frames.csv (run scripts/frame.py sync, or add the frame)' % course], [], 0, 0
    subj, grade, DAY_MIN = cm
    LESSON_MIN = DAY_MIN - 10   # warm-up 5 and exit 5 around the lesson
    lo_min = day_range(course)[0]
    if not days or not (parts or items):   # a course is never called checked on zero records (Codex 1)
        return ['%s: the plan stage needs days.csv with parts.csv or items.csv; at the scope stage run scripts/sequence.py'
                % course], [], 0, 0
    import frame
    horizon = int((frame.meta(course) or {}).get('days') or 0)   # the course's length; data/units.csv retired in step 4.B
    codes = set()
    std = ROOT / 'data' / 'standards' / 'ccss-math-standards.txt'
    if subj == 'math' and std.exists():
        codes = {l.split('\t')[0] for l in std.read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')}
    ids = {i['item_id'] for i in items}
    if len(ids) != len(items):
        fails.append('items.csv: duplicate item_id')
    old_suffix = suffix_baseline()   # consolidation 4.H: a revised item keeps its id; the version goes in `version`
    for i in items:
        if VERSION_SUFFIX.search(i['item_id']) and (course, i['item_id']) not in old_suffix:
            fails.append('%s: a new item id with a version suffix; a revised item keeps its id and its version goes in '
                         'the version column (data/plans/README.md)' % i['item_id'])
    if subj == 'ela' and items:   # ELA questions are items.csv rows with three more columns (UNIT-PLAN.md, ELA data)
        tp = PLANS / 'ela-texts.csv'
        with io.open(tp, encoding='utf-8', newline='') as f:
            text_ids = {t['text_id'] for t in csv.DictReader(f)}
        for i in items:
            nt, tid = i.get('needs_text', ''), i.get('text_id', '')
            if nt not in ('yes', 'no'):
                fails.append('%s: needs_text must be yes or no (does the answer need the text?)' % i['item_id'])
            if nt == 'yes' and not tid:
                fails.append('%s: needs_text is yes but text_id is empty' % i['item_id'])
            for t in tid.split():
                if t not in text_ids:
                    fails.append('%s: text_id %s has no row in data/plans/ela-texts.csv' % (i['item_id'], t))
        # K to 3 counts reading items only (RL, RI): phonics, conventions, writing and talk items work on decodable
        # text, the child's own writing or a talk move, and are judged by their own checks (Cory, Desk 2026-11-24)
        k3 = grade in ('K', '1', '2', '3')
        pool = [i for i in items if i['code'].split('.')[0] in ('RL', 'RI')] if k3 else items
        share = sum(i.get('needs_text') == 'yes' for i in pool) / max(len(pool), 1)
        if share < 0.8:   # plan-codex-ela.md: at least 80 percent of questions, tasks and exits need the text
            fails.append('items.csv: %d percent of %squestions need the text; at least 80 percent must'
                         % (round(share * 100), 'reading ' if k3 else ''))
    n_units = str((frame.meta(course) or {}).get('units') or '')
    units = {d['stretch'] for d in days if d['stretch'].isdigit()} | (
        {str(n) for n in range(1, int(n_units) + 1)} if n_units.isdigit() else set())
    wordrules, bad_units = word_rules(rows(course, 'words'), units)   # settled wording, per course or per unit
    fails += bad_units
    letters = {(e['stretch'], e['letter']) for e in errors}
    in_data = {p['stretch'] for p in parts} | {i['stretch'] for i in items}   # units with day-level data
    in_data -= unwritten_units(course, parts, items)   # a unit with only readiness questions has no days to check
    stretches = sorted(in_data,   # only units with day-level data; a scope-stage unit has nothing to check here
                       key=lambda x: (not x.isdigit(), int(x) if x.isdigit() else 0))   # course-level days (C) last

    # 1. keys: every key-marked item is recomputed; teacher-judged items too where a value is given
    for i in items:
        if codes and i['code'] not in codes:
            fails.append('%s: standard code %s is not in the standards file' % (i['item_id'], i['code']))
        if i['check'] not in CHECKS:
            fails.append('%s: check "%s" is not one of %s' % (i['item_id'], i['check'], ', '.join(sorted(CHECKS))))
        if i['judged'] not in ('key', 'teacher'):
            fails.append('%s: judged must be key or teacher' % i['item_id'])
        # lesson-day columns (docs/courses/LESSON-DAY.md): an exit names its path; an adapted item carries its credit
        # an exit's path is tool or paper; a practice row written on the board when the sheet is not printed is board
        pth = i.get('path', '')
        # spare: a lesson row kept in data for a later day to cite, printed on no page
        if not (pth == '' or (pth in ('tool', 'paper') and i['check'] == 'exit') or (pth == 'board' and i['check'] == 'practice')
                or (pth == 'spare' and i['check'] in LESSON_KINDS)
                # spoken: asked aloud with picture cards, never printed for the child (kindergarten probe, 2026-11-18)
                or (pth == 'spoken' and i['check'] in ('exit', 'end', 'readiness') + tuple(LESSON_KINDS))):
            fails.append('%s: path must be tool, paper or spoken on an exit, spoken on a check or lesson item, board on a practice row, '
                         'or spare on a lesson row' % i['item_id'])
        # a teacher-judged row carries its look-fors (steps) and its samples (meets | partly | not), so the key holds them
        if i['judged'] == 'teacher' and not i.get('steps', '').strip():
            fails.append('%s: judged by the teacher but has no look-fors in its steps cell' % i['item_id'])
        if i['judged'] == 'teacher' and not i.get('samples', '').strip():
            fails.append('%s: judged by the teacher but has no samples cell (meets | partly | not)' % i['item_id'])
        # an exit or assessment item that asks why, keyed with no look-fors, is marked by whatever the teacher thinks
        # a reason is (unit 2 reads, day 7 finding 2)
        if i['check'] in ('exit', 'end') and i['judged'] == 'key' and re.search(r'\b(?:why|explain)\b', i['stem'], re.I):
            notes.append('%s: asks why but is keyed; judge it by the teacher with look-fors and samples, or rule '
                         'that the key holds it' % i['item_id'])
        # plan words printed to students (unit 3 reads, days 23 and 24): a condition for the page ("No drawing.",
        # "No line given.") belongs in the teacher page or a column, and student text is not wrapped in quotes
        if DIRECTION.match(i['stem']):
            fails.append('%s: stem starts with a direction for the page ("%s"); put it in the teacher page and drop it '
                         'from the stem' % (i['item_id'], DIRECTION.match(i['stem'])[0].strip()))
        q = stray_quote(i['stem'])
        if q is not None:
            fails.append('%s: stem wraps student text in quote marks beside other words ("%s..."); the marks print'
                         % (i['item_id'], q[:30]))
        for use, why in word_breaks(i, wordrules):
            fails.append('%s: stem breaks a settled word rule (%s): use %s' % (i['item_id'], why, use))
        src = i.get('source', '')
        if src and (re.search(r'\bnc\b|noncommercial|sharealike|-sa\b|\bnd\b|-nd\b|noderivatives', src, re.I)
                    or 'http' not in src or not re.search(r'cc by|cc0|public domain', src, re.I)):
            fails.append('%s: source must be CC BY, CC0 or public domain, with a licence link' % i['item_id'])
        if i['judged'] == 'key' and not i['compute'].strip():
            fails.append('%s: marked against a key but has no compute cell' % i['item_id'])
        if i['compute'].strip():
            check_key(i['item_id'], i['compute'], i['value'], fails)
            for v in split(i['value']):
                if v not in ('True', 'False') and v not in i['answer'].replace(',', ''):
                    fails.append('%s: value %s is not in the printed answer "%s"' % (i['item_id'], v, i['answer']))
    for w in wrongs:
        lab = '%s wrong answer "%s"' % (w['item_id'], w['shown'])
        if w['item_id'] not in ids:
            fails.append(lab + ': no such item')
        if w['compute'].strip():
            check_key(lab, w['compute'], w['value'], fails)
        it = next((i for i in items if i['item_id'] == w['item_id']), None)
        st = it['stretch'] if it else None
        # x marks any other wrong answer: a slip or a miscount that sorts to no group (unit 2 reads, days 8 and 9)
        if w['error'] and w['error'] != 'x' and (st, w['error']) not in letters:
            fails.append(lab + ': error letter %s is not in the error register' % w['error'])
        # a "left to right" error's wrong answer is what the item's expression gives worked strictly left to right
        # (or a first step of that); expert, day 88: Ravi's 175 was not left to right at all
        reg = next((e for e in errors if (e['stretch'], e['letter']) == (st, w['error'])), None)
        if it and reg and 'left to right' in reg['error'].lower() and w['value'].strip() and it['compute'].strip():
            want = left_to_right(split(it['compute'])[0])
            if want and parse_value(split(w['value'])[0]) not in want:
                fails.append(lab + ': error %s is left to right, but %s worked left to right gives %s'
                             % (w['error'], split(it['compute'])[0], ', '.join(str(x) for x in want)))
        # a wrong answer that needs multiplying beyond the grade's limit is one a child cannot reach (expert, day 87)
        if w['compute'].strip() and over_limit(w['compute'], course):
            notes.append(lab + ': its compute multiplies beyond the grade limit; read it (day 87 read)')
        # a wrong answer with no letter says why in its note (cheap reads, units 1, 3 and 9: rows with a blank code);
        # x is any other wrong answer, no group
        if not w['error'].strip() and not w['note'].strip():
            fails.append(lab + ': no error letter and no note; give it a letter, x, or a note saying why none')
    # every keyed exit, end-of-unit item and fix-it has its expected wrong answers in wrongs.csv (cheap reads, units
    # 3 and 9: "no wrongs rows", "missing wrongs rows")
    has = {w['item_id'] for w in wrongs}
    for i in items:
        if i['judged'] == 'key' and i['check'] in ('exit', 'end', 'fix') and i['item_id'] not in has:
            fails.append('%s: a keyed %s with no row in wrongs.csv; write the wrong answers you expect, each with its '
                         'error letter' % (i['item_id'], i['check']))
    # a fix-it on the same numbers as a worked example or practice row of its day is copied, not found (unit 9 day 73,
    # unit 3 days 13 and 21, unit 2 day 8; the 3f note below covers big sums and differences)
    for i in items:
        ni = set(numbers(i['stem']))
        if i['check'] != 'fix' or len(ni) < 2:
            continue
        x = next((x for x in items if x['day'] == i['day'] and x['check'] in ('example', 'practice')
                  and set(numbers(x['stem'])) == ni), None)
        if x and not re.fullmatch(r'\d{3,}[+-]\d{3,}', split(i['compute'])[0] if i['compute'] else ''):
            notes.append('%s: a fix on the same numbers as %s of its day; students copy, not find' % (i['item_id'], x['item_id']))
    # an exit whose wrong answers are sentences asks for a sentence, or the sign cannot show (expert, day 85)
    for i in items:
        if i['check'] == 'exit':
            ws = [w['shown'] for w in wrongs if w['item_id'] == i['item_id']]
            if any(re.search(r'[A-Za-z]+ (?:\w+ )?(?:read|has|have|is|picked|weighs) \d+ times as', x) for x in ws) and \
                    not re.search(r'sentence|say|finish', i['stem'], re.I):
                fails.append('%s: a wrong answer is a sentence, but the stem never asks for one' % i['item_id'])

    for s in stretches:
        sp = [p for p in parts if p['stretch'] == s]
        end = [i for i in items if i['stretch'] == s and i['check'] == 'end']
        # 2. every part of every standard has a unit assessment item
        for p in sp:
            if not any(i['code'] == p['code'] and p['part'] in partset(i) for i in end):
                fails.append('unit %s: %s part (%s) "%s" has no unit assessment item' % (s, p['code'], p['part'], p['text']))
        for i in end:
            for pt in sorted(partset(i)):
                if sp and not any(i['code'] == p['code'] and pt == p['part'] for p in sp):
                    fails.append('%s: part (%s) of %s is not listed in parts.csv' % (i['item_id'], pt, i['code']))
        if codes:
            for p in sp:
                if p['code'] not in codes:
                    fails.append('parts.csv: %s is not in the standards file' % p['code'])
        # 3. no unit assessment item or exit question reuses the numbers of a taught example or of another item
        taught = [('error %s example' % e['letter'], numbers(e['example'])) for e in errors if e['stretch'] == s]
        taught += [('day %s' % d['day'], numbers(d.get('opens', '') + ' ' + d.get('by_hand', ''))) for d in days if d['stretch'] == s]
        # lesson-day rows (docs/courses/LESSON-DAY.md, rule 3): worked examples, tool notes, fixes, practice
        taught += [(i['item_id'], numbers(i['stem'])) for i in items if i['stretch'] == s and i['check'] in LESSON_KINDS]
        asked = [(i['item_id'], numbers(i['stem'])) for i in items if i['stretch'] == s and i['check'] in ('end', 'exit')]
        # a fraction item is held to each taught example on a day, one clause at a time (unit 3: a day row names a
        # dozen fractions, and rule 4 forbids reusing a taught pair, not two fractions met in different examples)
        clauses = [('day %s' % d['day'], numbers(c)) for d in days if d['stretch'] == s
                   for c in re.split(r'[;:]\s|\.\s', d.get('opens', '') + '; ' + d.get('by_hand', ''))]
        taught_f = [t for t in taught if not t[0].startswith('day ')] + clauses
        for k, (a, na) in enumerate(asked):
            if len(na) < 2:
                continue
            for b, nb in (taught_f if any('/' in x for x in na) else taught):
                if len(nb) >= 2 and na <= nb:
                    fails.append('%s reuses the numbers of %s: %s' % (a, b, ', '.join(sorted(na))))
            for b, nb in asked[k + 1:]:
                if na == nb:
                    fails.append('%s and %s use the same numbers: %s' % (a, b, ', '.join(sorted(na))))
        # 3. the given list of an end item does not sit inside a taught list: three or more of its numbers among one
        # taught row's answers (unit 2 reads, day 7 finding 10: 15, 23, 31 were terms of the worked example's list)
        # (a list is three or more numbers in a row, "15, 23, 31"; one- and two-digit search lists like 1, 2, 3 are
        # every unit's small numbers and do not count)
        for i in end:
            given = {x for run in re.findall(r'\d+(?:, \d+){2,}', i['stem']) for x in run.split(', ')
                     if int(x) >= 10}
            for x in items:
                if x['stretch'] == s and x['check'] in LESSON_KINDS:
                    vals = {v.strip() for v in split(x['value']) if v.strip() not in ('True', 'False')}
                    inside = given & vals
                    if len(inside) >= 3:
                        fails.append('%s gives %s, which sit inside the taught list of %s'
                                     % (i['item_id'], ', '.join(sorted(inside, key=lambda v: float(v) if v.replace('.', '').isdigit() else 0)), x['item_id']))
        # 3a. a fact turned round: a check or exit item that shares a taught row's multiplication or division fact
        # (a, b, a x b from the compute cells, any order) and prints that row's answer as a given number fails, so a
        # taught answer reused as a factor is caught (expert, day 88: 63 = 7 x 9 was day 87's 63 / 9 = 7; day 85:
        # 27 / 9 = 3 against 27 / 3 = 9). Sharing a fact alone is allowed: unit 10's one-digit facts are all used
        tf = {}
        for i in items:
            if i['stretch'] == s and i['check'] in LESSON_KINDS:
                for t in facts(i, stem=False):
                    tf.setdefault(t, []).append(i)
        for i in items:
            if i['stretch'] == s and i['check'] in ('end', 'exit'):
                given = {canon(parse_value(x)) for x in numbers(i['stem'])}
                for t in sorted(facts(i, stem=False)):
                    for x in tf.get(t, []):
                        if i['check'] == 'exit' and int(x['day']) > int(i['day']):
                            continue   # not taught yet when the exit is asked
                        ans = step_results(x)
                        own = {canon(parse_value(y)) for y in numbers(x['stem'])}
                        turned = (ans & given & set(t)) - own
                        if turned:
                            fails.append('%s gives %s, the answer of the taught row %s on the same fact %s'
                                         % (i['item_id'], ', '.join(sorted(turned)), x['item_id'], ' '.join(t)))
        # 3a for fractions (day 16 read): a check or exit stem that prints both fractions of an equality a taught row
        # names (a/b = c/d from its stem, answer or F() terms, either order, by the exit's day) gives the answer away
        tp = {}
        for x in items:
            if x['stretch'] == s and x['check'] in LESSON_KINDS:
                for pr in equal_pairs(fractions_of(x)):
                    tp.setdefault(pr, []).append(x)
        for i in items:
            if i['stretch'] == s and i['check'] in ('end', 'exit'):
                # within one part: (b)'s 1/3 and (c)'s 2/6 are two questions, not a pair given away
                shown = [{'%s/%s' % (a, b) for a, b in re.findall(r'(?<![\d/])(\d+)/(\d+)(?![\d/])', pt)}
                         for pt in re.split(r'\((?:[a-h]|i{1,3}|iv)\)', i['stem'])]
                for pr in sorted(tp):
                    # by the exit's own day; before an end item's day (that day's rows come after the assessment)
                    xs = [x for x in tp[pr] if int(x['day']) < int(i['day']) + (i['check'] == 'exit')]
                    if xs and any(set(pr) <= sh for sh in shown):
                        fails.append('%s prints %s and %s, an equality taught in %s'
                                     % (i['item_id'], pr[0], pr[1], xs[0]['item_id']))
        # taught against taught, across days: allowed for practice, but counted so a writer sees it
        cross = sorted(t for t, xs in tf.items() if len({x['day'] for x in xs}) > 1)
        if cross:
            notes.append('unit %s: %d taught facts recur on more than one day (allowed for practice), e.g. %s'
                         % (s, len(cross), '; '.join(' '.join(t) for t in cross[:4])))
        # an exit whose answer is a taught answer on the same part of its own day can be copied (lesson-day read, day 85)
        for i in items:
            # a comparison computes to True: matching truth values say nothing (day 17 read)
            if i['stretch'] == s and i['check'] == 'exit' and i['value'].strip() and \
                    not all(v in ('True', 'False') for v in split(i['value'])):
                same = [x['item_id'] for x in items if x['day'] == i['day'] and x['check'] in ('example', 'fix')
                        and partset(x) & partset(i) and split(x['value'])[:1] == split(i['value'])[:1]]
                if same:
                    notes.append('%s: its answer %s is the answer of %s on the same part' % (i['item_id'], i['value'], same[0]))
        # 3b. no two rows of a unit share a stem, and no two challenges share their numbers under new ids
        sr = [i for i in items if i['stretch'] == s]
        stems = {}
        for i in sr:
            stems.setdefault(i['stem'].strip(), []).append(i['item_id'])
        for ids_ in stems.values():   # one line per group, not per pair (close review finding 2: 4,292 pair lines)
            if len(ids_) == 2:
                fails.append('%s and %s have the same stem' % tuple(ids_))
            elif len(ids_) > 2:
                fails.append('%s and %d more have the same stem: %s' % (ids_[0], len(ids_) - 1, ', '.join(ids_[1:])))
        for k, a in enumerate(sr):
            for b in sr[k + 1:]:
                if a['stem'].strip() == b['stem'].strip():
                    continue
                elif (a['check'] == b['check'] == 'challenge'   # one fraction is enough to compare (day 16 read)
                      and (len(numbers(a['stem'])) >= 2 or any('/' in x for x in numbers(a['stem'])))
                      and numbers(a['stem']) == numbers(b['stem'])):
                    fails.append('%s and %s are challenges with the same numbers' % (a['item_id'], b['item_id']))
        # a comparing end item's wrong rows cover each letter its section's register names (day 24 read, note)
        cmp_end = [i for i in end if re.search(r'[<>]', i['compute'])]
        if cmp_end:
            have = {w['error'] for w in wrongs if any(w['item_id'] == i['item_id'] for i in cmp_end)}
            for sec, ls in register_letters(course, s).items():
                sx = [x for x in items if x['check'] == 'exit' and x['stretch'] == s and any(
                    d['day'] == x['day'] and d['unit'] == '%s.%s' % (int(sec[1:3]), sec.split('-')[1]) for d in days)]
                # a comparing section: every exit of it compares
                if sx and all(re.search(r'[<>]', x['compute']) for x in sx) and ls - have:
                    notes.append('unit %s: %s register names %s, but no comparing end item (%s) has a wrong row for it'
                                 % (s, sec, ', '.join(sorted(ls - have)), ', '.join(i['item_id'] for i in cmp_end)))
        # one shown value under two letters on a check item sorts a student into two groups (day 24 read; a note:
        # a digit can be right under two errors in other units, so the reader judges it)
        for i in end + [x for x in items if x['stretch'] == s and x['check'] == 'exit']:
            seen = {}
            for w in wrongs:
                if w['item_id'] == i['item_id'] and w['error'] not in ('', 'x') and not re.search(
                        r'\([a-h]\)|\((?:i|ii|iii|iv)\)|\b(?:first|second|third|fourth|top|bottom)\b', w['shown'], re.I):
                    for v in re.split(r',\s+|\s+or\s+', w['shown'].strip()):
                        if re.fullmatch(r'[\d/,. ]+', v):
                            seen.setdefault(v, set()).add(w['error'])
            two = sorted(v for v, ls in seen.items() if len(ls) > 1)
            if two:
                notes.append('%s: wrong answer %s sits under two letters (%s); say which blank or part each is'
                             % (i['item_id'], ', '.join(two), ', '.join(sorted(seen[two[0]]))))
        # 4. days
        sd = sorted((d for d in days if d['stretch'] == s), key=lambda d: int(d['day']))
        nums = [int(d['day']) for d in sd]
        # course-level days (unit C) sit at points across the year by design (science ladder report, 2026-11-19)
        run = lambda xs: xs == list(range(xs[0], xs[0] + len(xs)))
        if nums and s != 'C' and not run(nums):
            # one early opener day that starts a long record, the rest of the unit in a row later (grade 1 science:
            # unit 8 starts its daylight chart on day 9 and returns on day 62) is a design, read as a note
            if len(nums) > 2 and run(nums[1:]):
                notes.append('unit %s: day %d opens the unit early, the rest runs %d to %d; is the early start meant?'
                             % (s, nums[0], nums[1], nums[-1]))
            # one held later day that closes the unit after the next unit starts, the rest in a row before it
            # (WGAC-I unit 3 keeps its informed action look-back to day 55, the start of unit 5, by the frame and the
            # scope and sequence, 2026-11-14) is the same design the other way round, read as a note
            elif len(nums) > 2 and run(nums[:-1]):
                notes.append('unit %s: day %d is held back to close the unit late, the rest runs %d to %d; is the late '
                             'day meant?' % (s, nums[-1], nums[0], nums[-2]))
            else:
                fails.append('unit %s: day numbers are not consecutive: %s' % (s, nums))
        for d in sd:
            lab = 'day %s' % d['day']
            if d['kind'] not in KINDS:
                fails.append('%s: kind "%s" is not one of %s' % (lab, d['kind'], ', '.join(sorted(KINDS))))
            # a unit still at the scope stage (no parts and no items yet) has no day data to gate: a social studies
            # days.csv lists every day of the year from the scope and sequence (probe, us-history-i unit 5, 2026-11-15)
            if s not in in_data:
                continue
            # a course-level day (unit C) is written when the year reaches it: one with no items and no day data yet
            # is still at the scope stage, like a unit with no data (health K-2 and math grade 1, 2026-12-15: the
            # first C day's data made every later C check day fail before its units were written)
            if s == 'C' and not any(i['day'] == d['day'] for i in items) and not any(
                    (d.get(k) or '').strip() for k in ('opens', 'opens_min', 'check_min', 'shows', 'exit')):
                continue
            d = dict({k: '' for k in DAY_COLS | {'opens_min', 'tool_min'}}, **{k: v or '' for k, v in d.items()})
            used = int(d['opens_min'] or 0) + int(d['tool_min'] or 0)
            # opens_min counts the parts after the warm-up (plan-data brief). Check and Respond days run the whole
            # period; a teaching day leaves its exit (check_min, else 5) and a warm-up of at least 2 minutes
            # (2026-12-15: SS5 days ran warm-up 2-3 and exit 6, so the old fixed 5 + 5 failed sound days)
            ex = d.get('check_min') or ''
            lim = DAY_MIN if d['kind'] in ('Check', 'Respond') else \
                max(LESSON_MIN, DAY_MIN - (int(ex) if ex.strip().isdigit() else 5) - 2)
            if used > lim:
                fails.append('%s: opening %s + tool %s minutes is more than the %d minute lesson'
                             % (lab, d['opens_min'], d['tool_min'], lim))
            if d['tool']:
                if d['mark'] not in MARKS:
                    fails.append('%s: tool %s is not marked key or light' % (lab, d['tool']))
                if not (ROOT / 'tools' / d['tool']).is_dir():
                    fails.append('%s: no folder tools/%s' % (lab, d['tool']))
                # the tool's problems are rows, so the no-reuse gates see them (expert, day 86)
                if int(d['tool_min'] or 0) and not any(i['day'] == d['day'] and (i['check'] == 'tool' or i.get('path') == 'tool')
                                                       for i in items):
                    fails.append('%s: names the tool %s but has no tool rows in items.csv' % (lab, d['tool']))
                stated = sum(int(m) for m in re.findall(r'(\d+) min', d['tool_use']))
                if stated != int(d['tool_min'] or 0):
                    fails.append('%s: tool minutes in words add to %d, tool_min says %s' % (lab, stated, d['tool_min']))
            if d['kind'] == 'Check':
                tot = sum(int(re.findall(r'\d+', re.sub(r'\(.*?\)', '', s))[-1]) for s in d['check_min'].split(';') if re.findall(r'\d+', re.sub(r'\(.*?\)', '', s)))   # the last number of each part, notes in brackets aside
                if not lo_min <= tot <= DAY_MIN:
                    fails.append('%s: assessment day parts add to %d minutes, not %s' % (
                        lab, tot, DAY_MIN if lo_min == DAY_MIN else '%d to %d' % (lo_min, DAY_MIN)))
                if not any(i['check'] == 'end' and i['day'] == d['day'] for i in items):
                    fails.append('%s: an assessment day with no unit assessment items' % lab)
            # a teaching day that holds part of the unit assessment itself (a product judged that day) is checked by
            # those items and needs no exit (science ladder report, 2026-11-19: kindergarten days 41 and 52)
            elif not any(i['check'] in ('exit', 'end') and i['day'] == d['day'] for i in items):
                fails.append('%s: no exit question in items.csv' % lab)
        # 3c. a reserved number (a unit assessment stem's number) made by a product in a taught row's answer or in the
        # day's prose; the compute-only gate cannot see it (expert, day 4: 4 x 20 = 80 taught, 80 an end number)
        resv = {int(x) for i in end for x in numbers(i['stem']) if x.isdigit() and int(x) >= 12}
        prod = re.compile(r'\b(\d+) [×x] (\d+)\b')
        srcs = [(i['item_id'], i['answer']) for i in items if i['stretch'] == s and i['check'] in LESSON_KINDS]
        sdays = {d['day'] for d in days if d['stretch'] == s and d['kind'] != 'Check'}
        for f in sorted((ROOT / 'courses' / course).glob('u*/d[0-9][0-9][0-9].md')):
            m = re.search(r'^day: (\d+)', f.read_text(encoding='utf-8'), re.M)
            if m and m[1] in sdays:
                srcs.append((f.name, f.read_text(encoding='utf-8')))
        for who, txt in srcs:
            hit = sorted({int(a) * int(b) for a, b in prod.findall(txt)} & resv)
            if hit:
                notes.append('unit %s: %s shows a product equal to reserved %s; rule on it (day 4 read)'
                             % (s, who, ', '.join(map(str, hit))))
        # 3d. every registered error can be shown by an exit or unit assessment wrong answer (expert, day 6: error G)
        checked = {w['error'] for w in wrongs for i in items if i['item_id'] == w['item_id'] and i['stretch'] == s
                   and i['check'] in ('exit', 'end')}
        for e in errors:
            if e['stretch'] == s and e['letter'] not in checked:
                notes.append('unit %s: error %s has no wrong-answer row on any exit or unit assessment item (day 6 read)'
                             % (s, e['letter']))
        # 3e. a difference with one ungrouping must tell the smaller-from-larger error from the small-1-only error:
        # they give the same answer when the digits of the ungrouped place are 5 apart (s09 expert, day 74), and a
        # row past the day both are taught keys both (unit 9 reads, 2026-11-12)
        se = {e['letter']: e for e in errors if e['stretch'] == s}
        fl = next((L for L, e in se.items() if 'smaller digit from the larger' in e['error']), None)
        gl = next((L for L, e in se.items() if 'small 1' in e['error'] and 'leaves' in e['error']), None)
        if fl and gl:
            both = max(int(se[fl]['day']), int(se[gl]['day']))
            for i in items:
                said = {x.replace(',', '') for x in numbers(i['stem'])}
                m = next((mm for c in (split(i['compute']) if i['compute'] else [])
                          for mm in [re.fullmatch(r'(\d+)-(\d+)', c)] if mm and {mm[1], mm[2]} <= said), None)
                if i['stretch'] != s or not m:
                    continue
                fg = one_ungrouping(int(m[1]), int(m[2]))
                if not fg:
                    continue
                if fg[0] == fg[1]:
                    fails.append('%s: %s gives %d both ways (smaller digit from the larger, error %s; the small 1 '
                                 'only, error %s): change a digit of the ungrouped place' % (i['item_id'], i['compute'],
                                                                                         fg[0], fl, gl))
                keyed = {w['error'] for w in wrongs if w['item_id'] == i['item_id']}
                if int(i['day']) >= both and len(keyed & {fl, gl}) == 1:
                    fails.append('%s: one ungrouping, past day %d, but its wrong answers key only error %s; key %s (%d) '
                                 'too' % (i['item_id'], both, ''.join(keyed & {fl, gl}),
                                          gl if fl in keyed else fl, fg[1] if fl in keyed else fg[0]))
        # 3f. notes from the unit 9 reads: an exit or fix that rehearses a worked example of its own day
        ex_rows = [x for x in items if x['stretch'] == s and x['check'] == 'example']
        for i in items:
            if i['stretch'] != s or i['check'] not in ('exit', 'fix') or not i['compute']:
                continue
            ops = re.fullmatch(r'(\d{3,})([+-])(\d{3,})', split(i['compute'])[0])
            for x in ex_rows:
                xo = re.fullmatch(r'(\d{3,})([+-])(\d{3,})', split(x['compute'])[0]) if x['compute'] else None
                if x['day'] != i['day'] or not (ops and xo) or ops[2] != xo[2]:
                    continue
                if i['check'] == 'fix' and {ops[1], ops[3]} == {xo[1], xo[3]}:
                    notes.append('%s: a fix on the numbers of the worked example %s; students copy, not find (day 73 read)'
                                 % (i['item_id'], x['item_id']))
                if i['check'] == 'exit' and trade_places(ops) == trade_places(xo):
                    notes.append('%s: carries or ungroupings in the same places as the worked example %s (day 72 read)'
                                 % (i['item_id'], x['item_id']))
        # 3g. a row coded to a standard the scope and sequence first teaches on a later day (day 73 read: 4 x 600 on day 73)
        for i in items:
            fd = FIRST_DAY.get(i['code'])
            if i['stretch'] == s and fd and i['day'].isdigit() and int(i['day']) < fd:
                notes.append('%s: coded %s, which the scope and sequence first teaches on day %d' % (i['item_id'], i['code'], fd))
        # 5. the error register is shown inside the unit
        for e in errors:
            if e['stretch'] == s and nums and int(e['day']) not in nums:
                fails.append('error %s: its example day %s is outside unit %s' % (e['letter'], e['day'], s))
            if e['stretch'] == s and 'memory' in e['source'].lower():
                notes.append('unit %s error %s rests on memory, not a source' % (s, e['letter']))
        # prose weight, outside the generated blocks
        # stretch C (course-level check days) has no unit plan file (ladder run, 2026-11-19)
        f = DOCS / course / ('s%02d.md' % int(s)) if s.isdigit() else None
        if f and f.exists():
            t = re.sub(r'<!-- gen:.*?<!-- /gen -->', '', f.read_text(encoding='utf-8'), flags=re.S)
            notes.append('unit %s: %d words of prose outside the generated tables (%s)' % (s, len(t.split()), f.name))

    # sources.csv: one primary source or interpretation a day prints, with its rights line (social studies probe,
    # 2026-11-15; ADOPTION-BAR-SUBJECTS item 2: a difficulty, a reason for its place, a rights line)
    dayset = {d['day'] for d in days}
    for r in rows(course, 'sources'):
        lab = 'sources.csv %s' % r['source_id']
        if not r['citation'].strip():
            fails.append(lab + ': no citation; a teacher must be able to find the source')
        if not re.match(r'(public domain|CC BY\b|CC0|ours|paraphrase only)', r['rights']):
            fails.append(lab + ': rights must start public domain, CC BY, CC0, ours or paraphrase only')
        if r['rights'].startswith('paraphrase only') and r['use'] in ('teach', 'exit', 'reserved'):
            notes.append(lab + ': paraphrase only, printed to students; check no sentence is quoted')
        if r['use'] not in ('teach', 'exit', 'reserved', 'packet', 'background'):
            fails.append(lab + ': use must be teach, exit, reserved, packet or background')
        if not r['difficulty'].strip() or not r['why'].strip():
            fails.append(lab + ': difficulty and why are required (ADOPTION-BAR-SUBJECTS item 2)')
        for x in r['days'].split():
            if x not in dayset:
                fails.append(lab + ': day %s is not in days.csv' % x)
        if r['use'] == 'reserved' and any(d['day'] in r['days'].split() and d['kind'] != 'Check' for d in days):
            fails.append(lab + ': a reserved source is printed only on its assessment day')
    trace(course, days, items, parts, wrongs, fails, notes)
    fails.extend(material_score_failures(materials, days))
    cross_day(course, days, items, materials, horizon, fails, notes)
    planned = sorted({int(m[1]) for f in (DOCS / course).glob('s[0-9][0-9].md') for m in [re.match(r's(\d+)', f.name)]})
    missing = [n for n in planned if str(n) not in stretches]
    if missing:
        notes.append('units planned in prose but not yet in data: %s' % ', '.join(map(str, missing)))
    # 9. a generator that serves a unit refuses the numbers the unit teaches or checks; its list must be current
    for (c, st), js in RESERVED.items():
        if c == course and (ROOT / js).exists():
            have = re.search(r'const RESERVED_S%s = (.*?);' % st, (ROOT / js).read_text(encoding='utf-8'), re.S)
            if not have or have.group(1) != reserved_js(items, st):
                fails.append('%s: RESERVED_S%s is out of date; run plan.py reserve %s %s' % (js, st, c, st))
    return fails, notes, len(items), len(wrongs)


# ------------------------------------------------------------------ new gates (L87 step 9, 2026-11-21)
# Each prints its own tagged line ("  FAIL one-ask: ...") after a course's old lines and is not counted in the course's
# "N failure(s)" line, so the old output stays as it was (filter these three tags to compare).
TWO_ASKS = re.compile(
    r'\band (?:then )?(?:explain|say why|tell why|tell me why|tell how|say how|give a reason|give one reason|justify'
    r'|describe why|write why|show why)\b|,? and (?:why|how come)\b|\bthen (?:explain|tell why|say why|write why)\b', re.I)
WORD_TASK = re.compile(r'\b(?:read|spell|sort|blend|segment)\b[^.?]{0,40}\bwords?\b|\bcheck words?\b|\bword check\b', re.I)


def stem_asks(stem):
    """(question marks, joined second ask) of one printed stem. A question inside a quoted card line is one prop and
    counts nothing; code spans are skipped."""
    x = re.sub(r'`[^`]*`', ' ', stem)
    x = re.sub(r'"[^"]*\?"', '"q"', x)
    # a choice between two questions ("... ? Or: ...?", "A? or B?") is one ask the teacher picks from, not two
    x = re.sub(r'\?\s+Or:?\s', ' or ', x)
    x = re.sub(r'\?\s+or\s', ' or ', x)
    q = max(seg.count('?') for seg in re.split(r'Or:\s', x))   # "Or:" opens an alternative ask the teacher chooses
    return q, bool(TWO_ASKS.search(x))


def word_list_present(stem):
    """True when a stem gives its words: two or more quoted words, or a colon list of three."""
    if len(re.findall(r'"[A-Za-z\' -]{1,20}"', stem)) >= 2:
        return True
    return bool(re.search(r':\s*[a-z\']+(?:,\s*[a-z\']+){2,}', stem))


def new_gates(course):
    """The L87 gates for one course, as 'tag: message' strings: one-ask (a stem asking two things), cold-words (an
    exit or end item about words that names none and gives no answer) and shape-note (a section plan day that has an
    exit but no 'Shared shape' note)."""
    out = []
    items = rows(course, 'items')
    for i in items:
        if i['check'] not in ('exit', 'end', 'readiness'):
            continue
        q, join = stem_asks(i['stem'])
        if q >= 2:
            out.append('one-ask: %s: the stem has %d question marks, so it asks %d things (one ask per item)'
                       % (i['item_id'], q, q))
        elif join:
            out.append('one-ask: %s: the stem joins a second ask to the first ("and explain", "and tell why"); split it'
                       % i['item_id'])
    for i in items:
        if i['check'] in ('exit', 'end') and WORD_TASK.search(i['stem']) and not word_list_present(i['stem']) \
                and not i.get('text_id', '').strip() and not i['answer'].strip():
            out.append('cold-words: %s: asks about words but names none and gives no answer, so a key reader cannot answer it cold'
                       % i['item_id'])
    exit_days = {i['day'] for i in items if i['check'] == 'exit'}
    for f in sorted((DOCS / course).glob('u[0-9][0-9]-[0-9]*.md')):
        blocks = re.split(r'^## Day (\d+)\s*$', plan_read(f), flags=re.M)
        for k in range(1, len(blocks) - 1, 2):
            d, body = blocks[k], blocks[k + 1]
            if d in exit_days and not re.search(r'\*\*(?:Shared shape|Shape)\b|\bshape note\b', body, re.I):
                out.append('shape-note: %s day %s: the day has an exit but no "Shared shape" note naming the practice shape against the exit\'s'
                           % (f.name, d))
    return out


# ------------------------------------------------------------------ generated tables
# ------------------------------------------------------------------ plan-lag notes (backlog B9, E2 and E9, 2026-12-22)
# Notes, never failures: a plan is read by people, and older plans lag their data in many courses.
ITEM_ID = re.compile(r'(?<![\w.-])\w+-[\w.-]*\w')       # any id-shaped word; only ids in items.csv count
QUOTED = re.compile('"([^"\n]+)"|\u201c([^\u201d\n]+)\u201d')
LAG_LOW = 0.6            # below this the quote is other words (a cue, a card line), not an older wording of the stem


def plain(s):
    return ' '.join(re.findall(r'[a-z0-9]+', re.sub(r"[\u2019']", '', s.lower())))


def wording_lag(text, stems):
    """[(item id, the plan's words, the item's words)] for each item whose stem a plan quotes in an older wording: a
    quote of five words or more after the item's id (and before the next id on the line) that is close to a sentence
    run of the stem but not in it. An id with any quote that matches is in step."""
    import difflib
    out, seen = [], set()
    for line in text.split('\n'):
        ids = [m for m in ITEM_ID.finditer(line) if m[0] in stems]
        for k, m in enumerate(ids):
            seg = line[m.end():ids[k + 1].start() if k + 1 < len(ids) else len(line)]
            stem = plain(stems[m[0]])
            best = None
            for q in (a or b for a, b in QUOTED.findall(seg)):
                n = plain(q)
                if len(n.split()) < 5 or not stem:
                    continue
                if n in stem or stem in n:
                    best = None
                    break
                w, sw = n.split(), stem.split()
                r = difflib.SequenceMatcher(None, w, sw, autojunk=False).ratio()
                if r >= LAG_LOW and (best is None or r > best[0]):
                    best = (r, q)
            if best and m[0] not in seen:
                seen.add(m[0])
                out.append((m[0], best[1], stems[m[0]]))
    return out


def field6_letters(text):
    """The letters of a unit plan's field 6 table, or None when the plan has no such table to compare with."""
    m = re.search(r'^## 6\. Error register[^\n]*\n(.*?)(?=^## |\Z)', text, re.S | re.M)
    got = set(re.findall(r'^\|[\s*`]*([A-Z]{1,2})[\s*`]*\|', m[1], re.M)) if m else set()
    return got or None


def letters_missing(registers, used):
    """[(unit, letter, where it is used first)] for each letter the data uses that the unit plan's register lacks.
    registers: {unit: set of letters or None}; used: [(unit, letter, where)]."""
    out, seen = [], set()
    for st, letter, where in used:
        if registers.get(st) and re.fullmatch('[A-Z]{1,2}', letter) and letter not in registers[st] \
                and (st, letter) not in seen:
            seen.add((st, letter))
            out.append((st, letter, where))
    return out


def lag_notes(course):
    """The plan-lag notes of one course: 'plan-wording: ...' (E2) and 'plan-letters: ...' (E9)."""
    out = []
    items = rows(course, 'items')
    stems = {i['item_id']: i['stem'] for i in items}
    for f in sorted((DOCS / course).glob('*.md')):
        if re.fullmatch(r's\d\d|u\d\d-\d+', f.stem):
            for iid, was, now in wording_lag(plan_read(f), stems):
                out.append('plan-wording: %s quotes %s as "%s"; items.csv says "%s"' % (f.name, iid, was[:90], now[:90]))
    regs = {}
    for f in (DOCS / course).glob('s[0-9][0-9].md'):
        regs[str(int(f.stem[1:]))] = field6_letters(plan_read(f))
    unit = {i['item_id']: i['stretch'] for i in items}
    of_day = {d['day']: d['stretch'] for d in rows(course, 'days')}
    used = [(e['stretch'], e['letter'], 'errors.csv') for e in rows(course, 'errors')]
    used += [(unit.get(w['item_id'], ''), w['error'], 'wrongs.csv, %s' % w['item_id']) for w in rows(course, 'wrongs')]
    # a hand back can return an earlier unit's error, so its letter is only read against the unit it comes from
    used += [(of_day.get(h['from_day'], ''), h['error'], 'handbacks.csv, from day %s' % h['from_day'])
             for h in rows(course, 'handbacks')]
    for st, letter, where in letters_missing(regs, used):
        out.append('plan-letters: s%02d.md field 6 has no error %s, which %s uses' % (int(st), letter, where))
    return out + day_list_lag(course)


def day_list_lag(course):
    """One note per written unit plan whose generated Day list differs from days.csv in any column (backlog B9:
    index.py reads only the kind column, so goals, codes and notes drifted unseen)."""
    import unit_skeleton as u
    out = []
    for f in sorted((DOCS / course).glob('s[0-9][0-9].md')):
        plan = f.read_text(encoding='utf-8')
        if u.DAYHEAD not in plan:
            continue
        try:
            n = lines_apart(plan, u.swap_day_list(plan, u.build(course, int(f.stem[1:]))))
        except (u.DataError, KeyError, ValueError):
            continue                     # a plan the generator cannot rebuild is unitplan.py's to report
        if n:
            out.append('plan-daylist: %s: %d Day list row(s) differ from days.csv (scripts/unit_skeleton.py --day-lists %s '
                       'rewrites them; the plan is then read again)' % (f.name, n, course))
    return out


def lines_apart(a, b):
    a, b = a.split('\n'), b.split('\n')
    return sum(x != y for x, y in zip(a, b)) + abs(len(a) - len(b))


def lag_self_test():
    stems = {'s01-X1': 'Invented for practice. A dog hears a gate click. Which part tells the neck to turn?',
             's01-X2': 'Count the red counters and write the number.'}
    now = '- **E1, s01-X1.** "A dog hears a gate click. Which part tells the neck to turn?" s01-X2: "Count the red counters"'
    old = '- **E1, s01-X1.** "A dog hears a gate click. Which organ makes the neck turn?" s01-X2: say "Look at me first, then begin."'
    reg = '# P\n## 6. Error register\n\n| | The error |\n|---|---|\n| A | x |\n| **B** | y |\n\n## 7. Next\n| C | z |\n'
    return [
        ('plan wording: an older quote of a stem is noted, a cue is not', [x[0] for x in wording_lag(old, stems)] == ['s01-X1']),
        ('plan wording: a quote that matches is quiet', wording_lag(now, stems) == []),
        ('plan letters: field 6 letters are read from field 6 only', field6_letters(reg) == {'A', 'B'}),
        ('plan letters: a letter the register lacks is noted once',
         letters_missing({'1': {'A', 'B'}}, [('1', 'A', 'w'), ('1', 'C', 'w'), ('1', 'C', 'h'), ('1', 'x', 'w'), ('2', 'C', 'w')])
         == [('1', 'C', 'w')]),
        ('plan day list: a changed goal and a missing row both count', lines_apart('a\n| 1 | old |\n| 2 | x |', 'a\n| 1 | new |') == 2),
    ] + words_self_test()


def cell(t):
    return t.replace('|', '\\|')


def table(head, body):
    out = ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)]
    out += ['| ' + ' | '.join(cell(c) for c in r) + ' |' for r in body]
    return '\n'.join(out)


def wrong_text(ws):
    out = []
    for w in ws:
        t = w['shown']
        if w['error']:
            t += ' (%s)' % w['error']
        if w['note']:
            t += (': ' if not w['error'] else '. ') + w['note']
        out.append(t)
    return '; '.join(out)


DAY_COLS = {'opens', 'holds', 'tool', 'mark', 'tool_use', 'by_hand', 'exit', 'check_min'}   # written-day columns a scope-stage days.csv lacks


def blocks(course, s, unit=None):
    """The generated tables of one unit; a section plan (uNN-N.md) gets its own section's days, exits and parts."""
    U = lambda r: unit is None or r.get('unit') == unit
    items = [i for i in rows(course, 'items') if i['stretch'] == s and (i['check'] != 'exit' or U(i))]
    wrongs = rows(course, 'wrongs')
    W = lambda i: wrong_text([w for w in wrongs if w['item_id'] == i['item_id']])
    b = {}
    b['readiness'] = table(['#', 'Code', 'The item', 'Key', 'Serves section'],
        [[i['n'], i['code'], i['stem'], i['answer'], i['unit']] for i in items if i['check'] == 'readiness'])
    b['end-check'] = table(['#', 'Practice', 'Part', 'The item', 'Answer', 'Wrong answers (error)'],
        [[i['n'], i['practice'] + (', teacher judged' if i['judged'] == 'teacher' else ''), '(%s)' % i['part'],
          i['stem'], i['answer'], W(i)] for i in items if i['check'] == 'end'])
    b['errors'] = table(['', 'The error', 'What it shows', 'Source', 'Wrong example beside a right one; day', 'If many made it'],
        [[e['letter'], e['error'], e['shows'], e['source'], '%s. Day %s' % (e['example'], e['day']), e['if_many']]
         for e in rows(course, 'errors') if e['stretch'] == s])
    ex = []
    for d in sorted({i['day'] for i in items if i['check'] == 'exit'}, key=int):
        its = [i for i in items if i['check'] == 'exit' and i['day'] == d]
        ex.append('- **E%s.** ' % d + ' '.join(i['stem'] for i in its) + ' Answers: ' + '; '.join(i['answer'] for i in its)
                  + '. Wrong: ' + '; '.join(x for x in (W(i) for i in its) if x) + '.')
    b['exits'] = '\n'.join(ex)
    b['days'] = table(['Day', 'Goal, in student words', 'Kind', 'Opens', 'Who holds it', 'Tool: part, mark, job, minutes', 'By hand', 'Exit'],
        [[d['day'], d['goal'], d['kind'] + (' (%s)' % d['check_min'].replace(';', ',') if d['check_min'] else ''), d['opens'], d['holds'],
          ('%s (%s): %s' % (d['tool'], d['mark'], d['tool_use'])) if d['tool'] else 'None', d['by_hand'],
          'The end-of-unit assessment' if d['exit'] == 'END' else d['exit']]
         for d in sorted((dict({k: '' for k in DAY_COLS}, **{k: v or '' for k, v in d.items()})
                          for d in rows(course, 'days') if d['stretch'] == s and U(d)), key=lambda d: int(d['day']))])
    b['parts'] = table(['Code', 'Part', 'Verb', 'What it is'],
        [[p['code'], '(%s)' % p['part'], p['verb'], p['text']] for p in rows(course, 'parts') if p['stretch'] == s and U(p)])
    return b


def tables(course):
    changed = 0
    for f in sorted((DOCS / course).glob('*.md')):
        m = re.match(r'([su])(\d+)(?:-(\d+))?', f.name)
        if not m:
            continue
        raw = io.open(f, encoding='utf-8', newline='').read()
        nl = '\r\n' if '\r\n' in raw else '\n'
        b = blocks(course, str(int(m[2])), '%d.%s' % (int(m[2]), m[3]) if m[1] == 'u' and m[3] else None)
        def sub(mm):
            name = mm.group(1)
            if name not in b:
                raise SystemExit('%s: unknown generated block "%s"' % (f.name, name))
            return '<!-- gen:%s (from data/plans/%s; do not edit here) -->%s%s%s<!-- /gen -->' % (
                name, course, nl, b[name].replace('\n', nl), nl)
        new = re.sub(r'<!-- gen:([a-z-]+)[^>]*-->.*?<!-- /gen -->', sub, raw, flags=re.S)
        if new != raw:
            io.open(f, 'w', encoding='utf-8', newline='').write(new); changed += 1
            print('rewrote', f.relative_to(ROOT))
    print('%d file(s) changed' % changed)


# ------------------------------------------------------------------ reading pack
def pack(course, s):
    out = ['# Reading pack: %s, unit %s' % (course, s), '',
           'Built by scripts/plan.py on %s. Everything a writer or reader of this unit needs, and nothing else.' % datetime.date.today(),
           'Read in full first: docs/FOUNDATION.md, docs/courses/UNIT-PLAN.md (the rules), and for a lesson writer',
           'docs/courses/LESSON-DAY.md.', '']
    parts = [p for p in rows(course, 'parts') if p['stretch'] == s]
    items = [i for i in rows(course, 'items') if i['stretch'] == s]
    wanted = sorted({p['code'] for p in parts} | {i['code'] for i in items})
    std = ROOT / 'data' / 'standards' / 'ccss-math-standards.txt'
    out.append('## The standards, in their own words\n')
    if std.exists():
        for l in std.read_text(encoding='utf-8').splitlines():
            if l.split('\t')[0] in wanted:
                out.append('- **%s** %s' % tuple(l.split('\t')[:2]))
    b = blocks(course, s)
    for title, k in [('Parts of each standard this unit must teach and check', 'parts'), ('Days', 'days'),
                     ('Readiness check', 'readiness'), ('End-of-unit assessment', 'end-check'), ('Exit questions', 'exits'),
                     ('Error register', 'errors')]:
        out += ['', '## ' + title, '', b[k]]
    tools = sorted({d.get('tool', '') for d in rows(course, 'days') if d['stretch'] == s and d.get('tool')})
    asks = DOCS / course / 'TOOL-ASKS.md'
    if tools and asks.exists():
        text = asks.read_text(encoding='utf-8')
        for t in tools:
            name = t.replace('-', ' ').title()
            m = re.search(r'^## %s.*?(?=^## |\Z)' % re.escape(name), text, flags=re.S | re.M)
            out += ['', '## Tool asks: ' + name, '', m.group(0).split('\n', 1)[1].strip() if m else '(no section in TOOL-ASKS.md)',
                    '', 'Spec: tools/%s/spec.md' % t]
    for f in [DOCS / course / ('s%02d.md' % int(s))] + sorted((DOCS / course).glob('u%02d-*.md' % int(s))):
        if f.exists():   # the unit plan, then each section plan: a day writer needs the section's prose too
            prose = re.sub(r'<!-- gen:.*?<!-- /gen -->', '(table above)', plan_read(f), flags=re.S)
            out += ['', '## The plan\'s prose (%s)' % f.name, '', prose]
    open_d = [d for d in rows_defects() if d['course'] == course and d['status'] == 'open' and ('s%02d' % int(s)) in d['artifact']]
    if open_d:
        out += ['', '## Open defects on this unit', ''] + ['- %s (%s, %s): %s' % (d['artifact'], d['found_by'], d['date'], d['summary']) for d in open_d]
    print('\n'.join(out))


# ------------------------------------------------------------------ defect ledger
DEF = PLANS / 'defects.csv'
DEF_COLS = ['date', 'course', 'artifact', 'layer', 'found_by', 'kind', 'summary', 'status', 'ref', 'made_at']
MADE_AT = {'prework', 'progression', 'frame', 'scope', 'unit-plan', 'section-plan', 'plan-data', 'keys', 'day', 'finish', 'kit'}
# made_at (COURSE-RUN section 4): the stage that made the fault, beside found_by/layer, the stage that found it; old rows blank


def rows_defects():
    with io.open(DEF, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def defect_add(a):
    status = 'open'
    made_at = ''
    for x in [x for x in a if x.startswith('--made-at=')]:
        made_at = x.split('=', 1)[1]
        a = [y for y in a if y != x]
    if made_at and made_at not in MADE_AT:
        raise SystemExit('made_at must be one of: ' + ', '.join(sorted(MADE_AT)))
    for x in [x for x in a if x.startswith('--status=')]:
        status = x.split('=', 1)[1]
        a = [y for y in a if y != x]
    if status not in ('open', 'fixed', 'rejected'):
        raise SystemExit('status must be open, fixed or rejected')
    if len(a) < 6:
        raise SystemExit(__doc__)
    if a[3] not in READERS:
        raise SystemExit('found_by must be one of: ' + ', '.join(sorted(READERS)))
    row = [str(datetime.date.today())] + a[:6] + [status, a[6] if len(a) > 6 else '', made_at]
    with io.open(DEF, encoding='utf-8', newline='') as f:   # an old file lacks the made_at column: add it, old rows blank
        head = next(csv.reader(f), [])
    if head and 'made_at' not in head:
        old = rows_defects()
        with io.open(DEF, 'w', encoding='utf-8', newline='') as f:
            w = csv.writer(f, lineterminator=chr(10))
            w.writerow(head + ['made_at'])
            for r in old:
                w.writerow([r.get(h, '') for h in head] + [''])
    with io.open(DEF, 'a', encoding='utf-8', newline='') as f:
        csv.writer(f, lineterminator='\n').writerow(row)
    print('logged:', row)


def defects():
    d = rows_defects()
    print('%d defects logged, %d open' % (len(d), sum(1 for x in d if x['status'] == 'open')))
    tally = {}
    for x in d:
        tally[(x['found_by'], x['layer'])] = tally.get((x['found_by'], x['layer']), 0) + 1
    for (who, layer), n in sorted(tally.items(), key=lambda t: -t[1]):
        print('  %-8s layer %-12s %d' % (who, layer, n))
    made = {}
    for x in d:
        if (x.get('made_at') or '').strip():
            made[x['made_at']] = made.get(x['made_at'], 0) + 1
    if made:
        print('made at: ' + ', '.join('%s %d' % kv for kv in sorted(made.items())))


def same_day_failures(lab, h, d, byid):
    """A hand-back on the day it was made is allowed only when the written page says each slip is returned."""
    ids = h['what'].split()
    if d is None or not ids or any(x not in byid for x in ids):
        return ['%s: to_day %s is not later than from_day; a same-day return needs item ids and a written day'
                % (lab, h['to_day'])]
    import lesson
    return ['%s: to_day %s is the same day, but its page never says the slip of %s is returned' % (lab, h['to_day'], x)
            for x in ids if not lesson.returned_same_day(d, x)]


def self_test():
    row = {'made_day': '2', 'used_days': '2 4 5 6'}
    check_days = {4, 6}

    def selection(material):
        try:
            return material_score_days(material, check_days, range(1, 9))
        except ValueError:
            return 'invalid'

    cases = [
        ('legacy materials have no score days in the table', row, None),
        ('scored yes uses later assessment days', dict(row, scored='yes'), {4, 6}),
        ('explicit score days can select a later response day', dict(row, scored='yes 5'), {5}),
        ('scored no has no score days', dict(row, scored='no'), set()),
        ('blank scored is invalid', dict(row, scored=''), 'invalid'),
        ('unknown scored value is invalid', dict(row, scored='maybe'), 'invalid'),
        ('score days cannot include made_day', dict(row, scored='yes 2'), 'invalid'),
        ('a named score day can be outside used_days', dict(row, scored='yes 7'), {7}),
        ('a named score day must be a course day', dict(row, scored='yes 9'), 'invalid'),
        ('score days cannot repeat', dict(row, scored='yes 4 4'), 'invalid'),
        ('scored yes needs a later assessment day', dict(row, used_days='2 5', scored='yes'), 'invalid'),
    ]
    bad = 0
    for name, material, expected in cases:
        ok = selection(material) == expected
        print('%s  %s' % ('ok   ' if ok else 'FAIL ', name))
        bad += not ok
    material = dict(row, material='essay folder', scored='')
    fails = material_score_failures([material], [{'day': '4', 'assess': 'end'}])
    ok = len(fails) == 1 and fails[0].startswith('materials.csv row 2 (essay folder): mark scored')
    print('%s  the plan check names the row with a blank mark' % ('ok   ' if ok else 'FAIL '))
    bad += not ok
    row = dict(what='X6a', from_day='6', to_day='6')
    page = lambda text: {'blocks': [(5, 'Exit ticket', text)]}
    for name, what, day, count in (
            ('a same-day return the page states is allowed', 'X6a', page('[[X6a]] Mark and return each slip.'), 0),
            ('a same-day return the page never states fails', 'X6a', page('[[X6a]] Collect the slips.'), 1),
            ('a same-day return on an unwritten day fails', 'X6a', None, 1),
            ('a same-day return of no known item fails', 'the slips', page('[[X6a]] Return each slip.'), 1)):
        ok = len(same_day_failures('row', dict(row, what=what), day, {'X6a': {}})) == count
        print('%s  %s' % ('ok   ' if ok else 'FAIL ', name))
        bad += not ok
    import tempfile
    ready = [{'stretch': '5', 'check': 'readiness'}] * 3
    for name, its, page_there, want in (
            ('a unit with readiness questions only and no day page is skipped', ready, False, {'5'}),
            ('the same unit with one day page is checked', ready, True, set()),
            ('the same unit with one exit question is checked', ready + [{'stretch': '5', 'check': 'exit'}], False, set())):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / 'courses' / 'x' / 'u05-1'
            home.mkdir(parents=True)
            if page_there:
                (home / 'd097.md').write_text('a day', encoding='utf-8')
            ok = unwritten_units('x', [], its, Path(tmp)) == want
        print('%s  %s' % ('ok   ' if ok else 'FAIL ', name))
        bad += not ok
    for name, ok in lag_self_test():
        print('%s  %s' % ('ok   ' if ok else 'FAIL ', name))
        bad += not ok
    print('all passed' if not bad else '%d failed' % bad)
    return bad


def main(a):
    if not a:
        raise SystemExit(__doc__)
    cmd, rest = a[0], a[1:]
    if cmd == '--self-test':
        sys.exit(1 if self_test() else 0)
    if cmd == 'check':
        bad = 0
        import sequence   # scope and sequence stage (added 2026-11-14)
        for c in (rest[:1] or courses()):
            if sequence.stage(c) == 'scope':
                fl, nt = sequence.check(c)
                materials = rows(c, 'materials')
                if materials:
                    fl.extend(material_score_failures(materials, rows(c, 'days')))
                print('sequence %s: %d failure(s)' % (c, len(fl)))
                for x in fl: print('  FAIL', x)
                for x in nt: print('  note', x)
                bad += len(fl)
                continue
            # a course whose days.csv keeps the scope layout (one row per day of the year, an assess column) while its
            # first unit is planned keeps its scope gate (social studies probe, us-history-i unit 5, 2026-11-15)
            if 'assess' in (rows(c, 'days')[:1] or [{}])[0]:
                fl, nt = sequence.check(c)
                print('sequence %s: %d failure(s)' % (c, len(fl)))
                for x in fl: print('  FAIL', x)
                bad += len(fl)
            fails, notes, ni, nw = check(c)
            print('%s: %d items and %d wrong answers checked, %d failure(s)' % (c, ni, nw, len(fails)))
            for x in fails:
                print('  FAIL', x)
            for x in notes:
                print('  note', x)
            bad += len(fails)
            ng = new_gates(c)
            for x in ng:
                print('  FAIL', x)
            bad += len(ng)
            for x in lag_notes(c):
                print('  note', x)
        if not rest:
            import progression
            for s in [s for s in progression.STD_FILES if progression.load(s) is not None]:
                pf, pn, n = progression.check(s)
                print('progression %s: %d rows, %d failure(s)' % (s, n, len(pf)))
                for x in pf: print('  FAIL', x)
                for x in pn: print('  note', x)
                bad += len(pf)
            import frame   # course frames (added 2026-11-13)
            cal = frame.calendar_rows()
            gf = frame.check_global()
            print('frames: %d course(s), %d catalogue failure(s)' % (len(frame.found()), len(gf)))
            for x in gf: print('  FAIL', x)
            bad += len(gf)
            for s in frame.found():
                ff, fn = frame.check(s, cal)
                print('frame %s: %d failure(s)' % (s, len(ff)))
                for x in ff: print('  FAIL', x)
                for x in fn: print('  note', x)
                bad += len(ff)
        sys.exit(1 if bad else 0)
    elif cmd == 'tables':
        for c in (rest[:1] or courses()):
            tables(c)
    elif cmd == 'pack':
        pack(rest[0], str(int(rest[1])))
    elif cmd == 'defect':
        defect_add(rest)
    elif cmd == 'reserve':
        reserve(rest[0], str(int(rest[1])))
    elif cmd == 'defects':
        defects()
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
