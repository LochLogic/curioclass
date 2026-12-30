"""The kit generator: one subject profile per row of data/kits/subjects.csv, briefs rendered from one template per
layer and role (docs/pipeline/kits/), and a readiness check that opens a layer to outside work (Lemay, 2026-12-08:
"one profile-driven kit, not hand kits per subject").

    python -X utf8 scripts/kit.py brief <layer> <role> <course> [unit ...]   print a brief (layer unit; role write,
                                                                             read or final)
    python -X utf8 scripts/kit.py check [subject ...] [--build]             profiles complete, files named exist,
                                                                             briefs render; --build also builds every
                                                                             course's unit skeleton into a scratch folder
    python -X utf8 scripts/kit.py ready <subject> <layer>                    yes or no, and why
    python -X utf8 scripts/kit.py --self-test

What the profile holds: the subject's words and family (the course-list subject the chain uses), the adapter (core:
math, science, ELA and social studies keep their own code paths; arts its own; generic: the shared core with the
profile's lines), the named unitplan.py checks it switches on, the progression, standards, lens, approach, standard
and rubric files, the read slots (controls, arc, facts), the skeleton's judgement lines (hook, supq, claim, carried)
and field 10 lines (sources, reads), the unit writer brief, and the pilot.

The core subjects' skeletons are a regression baseline: their profile lines were copied from unit_skeleton.py's old
TXT dict and every core and arts skeleton was rebuilt byte for byte the same (2026-12-08). The self-test pins the
social studies lines, which are frozen.

Outside work (chain.py): a chain layer goes to `outside-ok` only when ready(subject, layer) says yes and the
subject's pilot course has finished that layer (green). The pilot course itself is the lead's.
"""
import csv
import hashlib
import io
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import subjects  # noqa: E402

ROOT = subjects.ROOT
KITS = ROOT / 'docs' / 'pipeline' / 'kits'
LAYERS = ('unit',)                     # layers the kit renders briefs for (sections, days, keys: after the SS kit lock)
ARTS_LAYERS = ('section', 'day')        # Arts and Music only, from the core kit (arts_brief.py, 2026-12-24)
# (subject, layer) -> (pilot course, its layer issue): a pilot that is open to outside work, not the lead's. None now:
# the arts one retired with its course on 2026-12-29, and the new arts courses have no unit plans to prove one on yet.
OUTSIDE_PILOTS = {}
ROLES = {'write': 'unit-write.md', 'read': 'unit-read.md', 'final': 'unit-read.md'}
NEED = ('subject', 'words', 'family', 'adapter', 'progression', 'lens', 'rubric', 'controls', 'arc', 'facts')
NEED_GENERIC = ('approach', 'standard', 'standards', 'hook', 'supq', 'claim', 'carried', 'sources', 'reads', 'checks',
                'unit_brief')
FILES = ('progression', 'lens', 'approach', 'standard', 'unit_brief')
TOKEN = re.compile(r'\{([a-z_]+)\}')
ROLE_BLOCK = re.compile(r'<!-- role:([a-z, ]+) -->\n(.*?)<!-- /role -->\n', re.S)
# sha256 of the social studies judgement lines (hook, supq, claim, carried joined by newlines): frozen text
SS_PIN = '539826f2a5a2cf36'


def profiles():
    return subjects.profiles()


def subject_of(course):
    with open(ROOT / 'data' / 'plans' / 'frames.csv', encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            if r['course'] == course:
                return r['subject']
    raise SystemExit('kit: not a course in data/plans/frames.csv: %s' % course)


def courses_of(subject):
    with open(ROOT / 'data' / 'plans' / 'frames.csv', encoding='utf-8', newline='') as f:
        return [r['course'] for r in csv.DictReader(f) if r['subject'] == subject]


def _first(path_text):
    """The first repo path in a profile cell ("docs/RUBRIC-MATH-K8.md (K to 8) or ..." -> the first path)."""
    m = re.search(r'[\w./-]+\.(?:md|csv|txt)', path_text or '')
    return m.group(0) if m else ''


def grade_of(course):
    with open(ROOT / 'data' / 'plans' / 'frames.csv', encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            if r['course'] == course:
                return r['grade']
    return ''


def rubric_for(prof, course):
    """A profile's rubric cell may name a K to 8 and a high school file ("A (K to 8) or B (high school)"): pick one."""
    paths = re.findall(r'[\w./-]+\.md', prof['rubric'])
    if len(paths) == 2 and '(high school)' in prof['rubric']:
        g = grade_of(course)
        hs = not (g.upper() == 'K' or (g.isdigit() and int(g) <= 8))
        return paths[1] if hs else paths[0]
    return prof['rubric']


def slots(prof, course, units=()):
    us = [int(u) for u in units] or []
    std = ' '.join('data/standards/' + s for s in prof['standards'].split())
    return {
        'course': course, 'subject': prof['subject'], 'subjname': prof['words'], 'family': prof['family'],
        'progression': prof['progression'], 'standards': std or 'the standards files the frame names',
        'lens': prof['lens'], 'approach': prof['approach'] or prof['rubric'], 'standard': prof['standard'] or prof['rubric'],
        'rubric': rubric_for(prof, course), 'controls': prof['controls'], 'arc': prof['arc'], 'facts': prof['facts'],
        'units': ', '.join(str(u) for u in us) or '{units}', 'unit': str(us[0]) if us else '{unit}',
        'uu': '%02d' % us[0] if us else '{uu}', 'outdir': '/tmp/unit-reads',
        'approach_ctx': ('%s (what a %s unit carries, field by field), ' % (prof['approach'], prof['words'])
                         if prof['approach'] else ''),
        'carries_check': ('What %s says every unit carries is there (each field it names).' % prof['approach']
                          if prof['approach'] else 'Every field docs/courses/UNIT-PLAN.md asks for is filled.'),
    }


def render(template, values, role):
    """Fill {tokens}; keep the <!-- role:a, b --> blocks that name this role, drop the others."""
    def keep(m):
        roles = {x.strip() for x in m.group(1).split(',')}
        return m.group(2) if role in roles else ''
    t = ROLE_BLOCK.sub(keep, template)
    missing = sorted({k for k in TOKEN.findall(t) if k not in values})
    if missing:
        raise ValueError('unknown tokens in the template: %s' % ', '.join(missing))
    return TOKEN.sub(lambda m: values[m.group(1)], t)


def brief(layer, role, course, units=()):
    if layer in ARTS_LAYERS and profiles()[subject_of(course)]['adapter'] == 'arts':
        import arts_brief
        return arts_brief.brief(layer, role, course, units)
    if layer not in LAYERS:
        raise SystemExit('kit: no brief for layer %s yet (layers: %s)' % (layer, ', '.join(LAYERS)))
    if role not in ROLES:
        raise SystemExit('kit: role is one of %s' % ', '.join(ROLES))
    prof = profiles()[subject_of(course)]
    if role == 'write' and prof['adapter'] != 'generic' and prof['unit_brief']:
        return (ROOT / prof['unit_brief']).read_text(encoding='utf-8')     # arts keeps its own writer brief (PR 657)
    # Core subjects had no writer brief (the lead wrote their units). Lemay 2026-12-12: the Codex unit lanes write the
    # core electives' units (precalculus, calculus, statistics, earth and space, environmental science, psychology)
    # from the same unit-write kit, filled from the core profile; Claude final reads follow.
    t = (KITS / ROLES[role]).read_text(encoding='utf-8')
    out = render(t, slots(prof, course, units), role)
    if role in ('read', 'final'):     # ELD and library reads carry the late-lean pack (AGENTS.md, Lemay 2026-12-07)
        import school_year
        out += school_year.read_pack(course)
    return out


def problems(subject, build=False):
    """What keeps a subject's kit from being ready: profile fields, named files, rules, briefs, skeleton builds."""
    import unitplan
    prof = profiles().get(subject)
    if not prof:
        return ['no profile row in data/kits/subjects.csv']
    out = ['profile field %s is empty' % k for k in NEED if not prof.get(k, '').strip()]
    generic = prof['adapter'] == 'generic'
    if generic:
        out += ['profile field %s is empty' % k for k in NEED_GENERIC if not prof.get(k, '').strip()]
    if prof['adapter'] not in ('core', 'arts', 'generic'):
        out.append('adapter %r is not core, arts or generic' % prof['adapter'])
    for k in FILES + ('rubric',):
        p = _first(prof.get(k, ''))
        if p and not (ROOT / p).exists():
            out.append('%s names %s, which does not exist' % (k, p))
    for s in prof['standards'].split():
        if not (ROOT / 'data' / 'standards' / s).exists():
            out.append('standards file data/standards/%s does not exist' % s)
    for name in prof.get('checks', '').split():
        if name not in unitplan.RULES:
            out.append('check %r is not a rule in unitplan.py RULES' % name)
    cs = courses_of(subject)
    if not cs:
        out.append(NO_COURSE)
    if cs:
        for role in ROLES:
            try:
                b = brief('unit', role, cs[0], [1])
                if TOKEN.search(re.sub(r'`[^`]*`', '', b)) and generic:
                    out.append('the %s brief keeps an unfilled {token}' % role)
            except (ValueError, SystemExit) as e:
                out.append('the %s brief does not render: %s' % (role, e))
    if build and cs:
        out += build_all(subject)
    return out


def build_all(subject):
    out = []
    with tempfile.TemporaryDirectory() as d:
        for c in courses_of(subject):
            r = subprocess.run([sys.executable, '-X', 'utf8', str(ROOT / 'scripts' / 'unit_skeleton.py'), c, '--out', d],
                               capture_output=True, text=True)
            if r.returncode and 'has no days.csv yet' not in (r.stderr + r.stdout):
                out.append('%s: the unit skeleton does not build: %s' % (c, (r.stderr or r.stdout).strip().splitlines()[-1][:200]))
    return out


def ready(subject, layer):
    """(yes, why): a layer's kit is ready when the layer has templates and the subject's profile passes the cheap
    checks (no builds; `kit.py check --build` and the gate build them)."""
    if layer in ARTS_LAYERS and profiles().get(subject, {}).get('adapter') == 'arts':
        import arts_brief
        p = problems(subject) + arts_brief.missing()
        return (not p), ('; '.join(p) if p else 'profile complete, files present, briefs render')
    if layer not in LAYERS:
        return False, 'the kit has no %s briefs yet' % layer
    p = problems(subject)
    return (not p), ('; '.join(p) if p else 'profile complete, files present, briefs render')


NO_COURSE = 'no course of this subject in data/plans/frames.csv'


def no_frame_yet(subject):
    """True when the subject has active courses in course-list.csv and not one of their frames is written (Arts and Music
    from 2026-12-29 until its first frame). The profile stays not ready for unit work; it is just not a fault."""
    with open(ROOT / 'data' / 'plans' / 'course-list.csv', encoding='utf-8', newline='') as f:
        cs = [r['id'] for r in csv.DictReader(f) if r['subject'] == subject and r['status'] == 'active']
    return bool(cs) and not any((ROOT / 'docs' / 'courses' / c / 'frame.md').exists() for c in cs)


def pilot_course(subject):
    return profiles()[subject].get('pilot_course', '')


def check(names=(), build=False):
    bad = 0
    for s in names or profiles():
        p = problems(s, build=build)
        print('%-20s %s' % (s, 'ok' if not p else 'NOT READY'))
        for x in p:
            print('    ' + x)
        bad += bool(p)
    return 1 if bad else 0


def self_test():
    pr = profiles()
    ss = pr['social-studies']
    pin = hashlib.sha256('\n'.join(ss[k] for k in ('hook', 'supq', 'claim', 'carried')).encode('utf-8')).hexdigest()[:16]
    assert pin == SS_PIN, 'the social studies skeleton lines changed (frozen): %s' % pin
    assert pr['science']['supq'] == '', 'science asks its question board once, in the Storyline line'
    t = 'A {course} B\n<!-- role:final -->\nFINAL\n<!-- /role -->\n<!-- role:read, write -->\nOTHER\n<!-- /role -->\n'
    assert render(t, {'course': 'x'}, 'final') == 'A x B\nFINAL\n'
    assert render(t, {'course': 'x'}, 'write') == 'A x B\nOTHER\n'
    try:
        render('{nope}', {}, 'final')
        raise AssertionError('an unknown token must fail')
    except ValueError:
        pass
    for s, p in pr.items():
        assert p['adapter'] in ('core', 'arts', 'generic'), s
    bad = [(s, x) for s in pr for x in problems(s) if not (x == NO_COURSE and no_frame_yet(s))]
    assert not bad, bad
    # the core section kit (docs/pipeline/kit/notes, read by coursegen.py) has a grade note for every core course's grade
    # and a subject note for each core subject (science grade 7 had none, PR 692)
    import coursegen
    notes = ROOT / 'docs' / 'pipeline' / 'kit' / 'notes'
    missing = sorted({g for g in (coursegen.grade_token(r['course']) for r in csv.DictReader(
        (ROOT / 'data' / 'plans' / 'frames.csv').open(encoding='utf-8')) if r['subject'] in ('math', 'ela', 'science',
        'social-studies')) if g and not (notes / ('grade-%s.txt' % g)).exists()})
    assert not missing, 'section kit grade notes missing: %s' % missing
    import unit_skeleton as u
    assert u.SUBJECTS[:4] == ['social-studies', 'math', 'ela', 'science'] and u.PLAN_ONLY == ['arts']
    # the arts briefs render on the first arts course whose units, sections and defaults are written (none at first)
    ready_courses = [c for c in subjects.ladder('arts') if (ROOT / 'docs' / 'courses' / c / 'DEFAULTS.md').exists()
                     and (ROOT / 'docs' / 'courses' / c / 's01.md').exists()]
    for la in ARTS_LAYERS:
        ok, why = ready('arts', la)
        assert (ok or (why == NO_COURSE and no_frame_yet('arts'))) and not ready('library', la)[0], why
        for role, pc in ((r, c) for r in ('write', 'read') for c in ready_courses[:1]):
            assert '{COURSE}' not in brief(la, role, pc, ['1']) and pc in brief(la, role, pc, ['1'])
    print('kit.py self-test: ok (%d profiles)' % len(pr))
    return 0


def main(a):
    if a[:1] == ['--self-test']:
        return self_test()
    if a[:1] == ['brief'] and len(a) >= 4:
        print(brief(a[1], a[2], a[3], a[4:]), end='')
        return 0
    if a[:1] == ['check']:
        build = '--build' in a
        return check([x for x in a[1:] if x != '--build'], build)
    if a[:1] == ['ready'] and len(a) == 3:
        ok, why = ready(a[1], a[2])
        print('%s: %s' % ('yes' if ok else 'no', why))
        return 0 if ok else 1
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
