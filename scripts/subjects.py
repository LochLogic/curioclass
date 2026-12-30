"""Subject ids and grade bands, one place for the curriculum scripts (consolidation 4.H).

The four core subjects keep three names: the subject id (course-list.csv `subject`, ledger and progression file
name), the course id prefix, and the words used in prose. Grade bands come from data/bands.csv.

    import subjects
    subjects.CORE                      ('ela', 'social-studies', 'math', 'science')
    subjects.PREFIX['ela']             'english-language-arts'
    subjects.progression_file('ela')   Path to data/progressions/ela.csv
    subjects.ladder('science')         the subject's courses in teaching order (course-list.csv row order, not shelved)
    subjects.band_of('4')              '35' (a band_id of data/bands.csv; grades k, 1 ... 12)

Readers: ledger.py (LADDER), coursegen.py (SUBJECTS), plan_flow.py (PFILE), front_office.py (PROG_FILE),
course_status.py and defaults.py (band_of, each with its own label table; later.csv L128).

Kit profiles (data/kits/subjects.csv, 2026-12-08): one row per frames.csv subject, the data every kit reads (the
skeleton's subject words and standards files, the brief slots, the adapter, the pilot). scripts/kit.py renders and
checks them; unit_skeleton.py reads its judgement lines and standards files from them.

    subjects.profiles()                {subject: row} in file order
    subjects.profile('library')        one row (KeyError for a subject with no profile)
"""
import csv
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLANS = ROOT / 'data' / 'plans'

CORE = ('ela', 'social-studies', 'math', 'science')
PREFIX = {'ela': 'english-language-arts', 'social-studies': 'social-studies', 'math': 'math', 'science': 'science'}
WORDS = {'ela': 'English language arts', 'social-studies': 'social studies', 'math': 'math', 'science': 'science'}

# Course-run subjects outside the core four (2026-12-11, the Codex waterfall run): the course-list.csv subjects of the
# generic chain families, whose sections and days run by the same kit (coursegen.py) and ledger (ledger.py). The id is
# the course-list subject (health and physical education share health-pe); frames.csv names the profile subject.
CHAIN_RUN = ('library', 'computer-science', 'health-pe', 'sel', 'eld', 'cte')
# Arts sections and days run by the same kit and ledger (2026-12-24), but by Gemini: never in CHAIN_RUN, which makes
# Codex lanes (codex_lane.py).
SECTION_SUBJECTS = CORE + CHAIN_RUN + ('arts',)
PREFIX.update({'library': 'library-and-research-skills', 'computer-science': 'computer-science', 'health-pe': '',
               'sel': 'social-and-emotional-learning', 'eld': 'english-language-development', 'cte': 'career-', 'arts': ''})
WORDS.update({'library': 'library and research skills', 'computer-science': 'computer science',
              'health-pe': 'health and physical education', 'sel': 'social and emotional learning',
              'eld': 'English language development', 'cte': 'career education', 'arts': 'Arts and Music'})
FAMILY_OF = {'health': 'health-pe', 'physical-education': 'health-pe'}   # frames.csv subject -> course-list subject


def progression_file(subject):
    return ROOT / 'data' / 'progressions' / ('%s.csv' % subject)


def ladder(subject):
    return ladders((subject,))[subject]


def ladders(subjects=CORE):
    """Each subject's courses in teaching order: the row order of data/plans/course-list.csv (kept in grade order,
    and within a grade in the order the courses are taken), shelved courses left out."""
    out = {s: [] for s in subjects}
    with open(PLANS / 'course-list.csv', encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            if r['subject'] in out and r['status'] != 'shelved' and not r['status'].startswith('folded'):
                out[r['subject']].append(r['id'])
    return out


def arts_courses():
    """Every Arts and Music course id, from the subject column of course-list.csv, and the retired ones
    (retired-courses.csv, whose reports and branches may still be about). Never told from a name's first word: the
    courses are called acting, design, short-film (2026-12-29)."""
    out = set()
    for name, keep in (('course-list.csv', lambda r: r['subject'] == 'arts'), ('retired-courses.csv', lambda r: True)):
        p = PLANS / name
        if p.exists():
            with open(p, encoding='utf-8', newline='') as f:
                out |= {r['id'] for r in csv.DictReader(f) if keep(r)}
    return out


@lru_cache(None)
def bands():
    """band_id -> list of grades (k, 1 ... 12), from data/bands.csv."""
    with open(ROOT / 'data' / 'bands.csv', encoding='utf-8', newline='') as f:
        return {r['band_id']: [g.strip().lower() for g in r['grades'].split(';')] for r in csv.DictReader(f)}


def band_of(grade):
    g = str(grade).strip().lower()
    for b, gs in bands().items():
        if g in gs:
            return b
    return None


KITS = ROOT / 'data' / 'kits' / 'subjects.csv'


@lru_cache(None)
def _profiles():
    with open(KITS, encoding='utf-8', newline='') as f:
        return tuple(dict(r) for r in csv.DictReader(f))


def profiles():
    """subject -> profile row, in data/kits/subjects.csv order (a fresh dict each call; callers may not edit rows)."""
    return {r['subject']: dict(r) for r in _profiles()}


def profile(subject):
    return profiles()[subject]
