"""Reading-level report for Curio Class student pages (report only).

Reads the student-facing text of course day files under courses/<course>/u*/dNNN.md
(plus any student question stems, worked-example steps, and figure notes pulled from
data/plans/<course>/items.csv) and computes a Flesch-Kincaid Grade Level (FKGL) for
each day. Never modifies any file and always exits with code 0.

Usage:
    python -X utf8 scripts/reading_level.py --course <course>
    python -X utf8 scripts/reading_level.py --all
    python -X utf8 scripts/reading_level.py --course <course> --margin 2.0
    python -X utf8 scripts/reading_level.py --course <course> --flagged-only

Formula:
    Flesch-Kincaid Grade Level (Kincaid et al., 1975):
        FKGL = 0.39 * (words / sentences) + 11.8 * (syllables / words) - 15.59

    Words are alphabetic tokens extracted after stripping teacher pages, answer keys,
    HTML, CSS, SVG figures, markdown markup, and fill-in-the-blank lines. Syllables
    are estimated with a standard-library English vowel-group heuristic (minimum 1
    syllable per word). Each standalone student prompt, list item, or paragraph is
    kept as a sentence boundary so short worksheet headings and numbered items do not
    merge into artificially long sentences.

Grade bands and flagging:
    Each course is mapped to its Curio Class grade band from data/plans/frames.csv:
        K-2  (grades K to 2, band ceiling 2.0)
        3-5  (grades 3 to 5, band ceiling 5.0)
        6-8  (grades 6 to 8, band ceiling 8.0)
        9-12 (grades 9 to 12, band ceiling 12.0)
    A day is flagged when its FKGL exceeds (band_ceiling + margin), with a default
    margin of 2.0 grade levels.

Known limits for K to 2 text:
    Flesch-Kincaid was calibrated on upper-elementary and adult prose (roughly
    grades 4 and up) and is noisy on K to 2 student pages:
    1. Small word counts: K to 2 student pages often contain fewer than 30 to 50
       words because most work is oral or hands-on; small samples produce wide
       score swings from a single sentence.
    2. Read-aloud text: K to 2 pages include "I can" lines, labels, and prompts
       that a teacher or parent reads aloud rather than expecting the child to
       decode independently.
    3. Oral content vocabulary: domain words taught aloud (for example,
       "centimeter", "community", "caterpillar", "experiment") carry 3 to 4
       syllables and push FKGL up sharply even in very short sentences.
    4. Non-prose worksheet fragments: numbered prompts, tables, blanks, and math
       expressions do not follow continuous prose syntax.
    Treat K to 2 flags as a prompt for human review, not a mechanical failure.
"""

import argparse
import csv
import html as html_lib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson  # noqa: E402
import plan  # noqa: E402
import vocabulary  # noqa: E402

ROOT = plan.ROOT
COURSES_DIR = lesson.COURSES
DEFAULT_MARGIN = 2.0
MIN_WORDS_TO_FLAG = 10  # skip flagging graphic-organizer pages with fewer than 10 words

# Grade-band ceilings matching docs/GLOSSARY.md (K-2, 3-5, 6-8, 9-12).
BAND_CEILING = {
    'K-2': 2.0,
    '3-5': 5.0,
    '6-8': 8.0,
    '9-12': 12.0,
}

# Patterns for cleaning student-facing markdown and HTML.
STYLE_OR_SCRIPT = re.compile(r'<(style|script)\b[^>]*>.*?</\1>', re.I | re.S)
HTML_COMMENT = re.compile(r'<!--.*?-->', re.S)
HTML_TAG = re.compile(r'</?[A-Za-z][^<>]*>')
MD_IMAGE = re.compile(r'!\[[^\]]*\]\([^)]*\)')
MD_LINK = re.compile(r'\[([^\]]+)\]\([^)]*\)')
BLANKS = re.compile(r'_{2,}')
LAYOUT_TOKENS = re.compile(r'\{(?:sketch|work|small|tall)\}')
TABLE_RULE = re.compile(r'^\s*\|?[\s:|-]+\|?\s*$')
LIST_PREFIX = re.compile(r'^\s*(?:[-*+]|\d+[.)])\s+')
HEADING_PREFIX = re.compile(r'^\s*#{1,6}\s+')
WORD_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
VOWEL_GROUPS = re.compile(r'[aeiouy]+')
HIATUS_RE = re.compile(r'(?:ia|io|iu|eo|ua|uo|ii)')
SILENT_ED_PRE = re.compile(r'[td]ed$')
SIBILANT_ES_PRE = re.compile(r'(?:s|x|z|ch|sh|ce|ge)es$')


def course_band(course):
    """Return (grade_label, band_name, band_ceiling) for a course slug."""
    cm = plan.course_meta(course)
    raw = cm[1] if cm else None
    if raw is None:
        g = lesson.grade(course)
        if g is not None:
            raw = 'K' if g == 0 else str(g)
    if not raw:
        return ('?', 'unknown', None)

    norm = raw.strip().lower()
    if norm in ('k-2', 'k to 2'):
        return ('K-2', 'K-2', BAND_CEILING['K-2'])
    if norm in ('3-5', '3 to 5'):
        return ('3-5', '3-5', BAND_CEILING['3-5'])
    if norm in ('6-8', '6 to 8'):
        return ('6-8', '6-8', BAND_CEILING['6-8'])
    if norm in ('9-12', '9 to 12'):
        return ('9-12', '9-12', BAND_CEILING['9-12'])

    g_num = 0 if norm == 'k' else (int(norm) if norm.isdigit() else None)
    if g_num is None:
        return (raw, 'unknown', None)
    if g_num <= 2:
        return ('K' if g_num == 0 else str(g_num), 'K-2', BAND_CEILING['K-2'])
    if g_num <= 5:
        return (str(g_num), '3-5', BAND_CEILING['3-5'])
    if g_num <= 8:
        return (str(g_num), '6-8', BAND_CEILING['6-8'])
    return (str(g_num), '9-12', BAND_CEILING['9-12'])


def load_items_by_id(course):
    """Load data/plans/<course>/items.csv as {item_id: row} without modifying anything."""
    p = ROOT / 'data' / 'plans' / course / 'items.csv'
    if not p.exists():
        return {}
    with p.open(encoding='utf-8', newline='') as f:
        return {row['item_id']: row for row in csv.DictReader(f) if row.get('item_id')}


def extract_student_text(day_path, byid):
    """Extract plain student-facing prose from a day file.

    Uses only the "## Student page" section (excluding teacher notes, At home blocks,
    and answer keys). Expands student-facing [[id]], [[steps:id]], [[note:id]], and
    [[word:...]] tokens, drops SVG figures and layout boxes, and strips HTML/CSS and
    markdown syntax.
    """
    d = lesson.parse(day_path)
    if not d:
        return ''

    if d['sides']:
        raw = '\n\n'.join(body for _, body in d['sides'])
    else:
        raw = d['student']

    if not raw.strip():
        return ''

    # Remove SVG figure placeholders; expand student-facing item references (stems only, never answers).
    text = lesson.FIG.sub(' ', raw)
    text = lesson.NOTE.sub(
        lambda m: lesson.note(byid[m[1]]) if m[1] in byid and byid[m[1]].get('figure') else '',
        text,
    )
    text = lesson.STEPS.sub(
        lambda m: ('\n' + '\n'.join(lesson.steps(byid[m[1]])) + '\n') if m[1] in byid else '',
        text,
    )
    text = vocabulary.WORD.sub(lambda m: m[2] or vocabulary.shown_from(m[1]), text)
    text = lesson.REF.sub(lambda m: (' ' + lesson.stem(byid[m[1]]) + ' ') if m[1] in byid else '', text)

    # Strip HTML/CSS, comments, images, links, blanks, and layout boxes.
    text = STYLE_OR_SCRIPT.sub(' ', text)
    text = HTML_COMMENT.sub(' ', text)
    text = HTML_TAG.sub(' ', text)
    text = html_lib.unescape(text)
    text = MD_IMAGE.sub(' ', text)
    text = MD_LINK.sub(r'\1', text)
    text = LAYOUT_TOKENS.sub(' ', text)
    text = BLANKS.sub(' ', text)

    # Clean line by line so headings, list items, and table rows stay separated.
    lines = []
    for line in text.splitlines():
        s = line.strip()
        if not s or TABLE_RULE.match(s):
            lines.append('')
            continue
        if s.startswith('|') and s.endswith('|'):
            cells = [c.strip() for c in s.strip('|').split('|') if c.strip()]
            s = '. '.join(cells)
        s = HEADING_PREFIX.sub('', s)
        s = LIST_PREFIX.sub('', s)
        s = re.sub(r'[*_`~>]', '', s)
        s = re.sub(r'\s+', ' ', s).strip()
        if s:
            lines.append(s)

    return '\n'.join(lines)


def count_syllables(word):
    """Estimate English syllable count for a single alphabetic word (minimum 1)."""
    w = re.sub(r'[^a-z]', '', word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1

    # Strip trailing silent 'e' (keep syllabic '-le' after a consonant, e.g. 'table').
    if w.endswith('e'):
        if w.endswith('le') and len(w) > 2 and w[-3] not in 'aeiouy':
            pass
        elif not w.endswith(('ee', 'ye', 'oe')):
            w = w[:-1]

    # Adjust common silent '-ed' and '-es' inflections.
    if w.endswith('ed') and len(w) > 3 and not SILENT_ED_PRE.search(w):
        w = w[:-2]
    elif w.endswith('es') and len(w) > 3 and not SIBILANT_ES_PRE.search(w):
        if not w.endswith(('ies', 'oes', 'ees')):
            w = w[:-2]

    groups = VOWEL_GROUPS.findall(w)
    count = len(groups)

    # Add 1 for common two-syllable vowel hiatuses (e.g. 'idea', 'radio', 'create', 'quiet').
    if HIATUS_RE.search(w) and not re.search(r'(?:tion|sion|cious|tious)$', w):
        count += 1

    return max(1, count)


def analyze_text(text):
    """Return dict with words, sentences, syllables, and Flesch-Kincaid grade (or None)."""
    if not text or not text.strip():
        return {'words': 0, 'sentences': 0, 'syllables': 0, 'fk_grade': None}

    # Split into non-empty lines/blocks, then into sentences within each line.
    sentence_list = []
    for block in text.splitlines():
        b = block.strip()
        if not b:
            continue
        parts = re.split(r'(?<=[.!?])(?:\s+|(?=[A-Z]))', b)
        for p in parts:
            w = WORD_RE.findall(p)
            if w:
                sentence_list.append(w)

    all_words = [tok for sent in sentence_list for tok in sent]
    word_count = len(all_words)
    sent_count = len(sentence_list)
    if word_count == 0 or sent_count == 0:
        return {'words': 0, 'sentences': 0, 'syllables': 0, 'fk_grade': None}

    syllable_count = sum(count_syllables(w) for w in all_words)
    fk = 0.39 * (word_count / sent_count) + 11.8 * (syllable_count / word_count) - 15.59
    return {
        'words': word_count,
        'sentences': sent_count,
        'syllables': syllable_count,
        'fk_grade': round(fk, 2),
    }


def course_days(course):
    """Return sorted day files for one course."""
    cdir = COURSES_DIR / course
    if not cdir.exists():
        return []
    return sorted(cdir.glob('u*/d[0-9][0-9][0-9].md'))


def all_courses_with_days():
    """Return sorted list of course directory names that contain at least one day file."""
    found = sorted({p.parts[-3] for p in lesson.day_files()})
    return found


def report_course(course, margin=DEFAULT_MARGIN, flagged_only=False):
    """Analyze every day in one course and return (meta, rows)."""
    grade_label, band_name, ceiling = course_band(course)
    threshold = (ceiling + margin) if ceiling is not None else None
    byid = load_items_by_id(course)
    rows = []
    for path in course_days(course):
        text = extract_student_text(path, byid)
        stats = analyze_text(text)
        fk = stats['fk_grade']
        flagged = (
            fk is not None
            and threshold is not None
            and stats['words'] >= MIN_WORDS_TO_FLAG
            and fk > threshold
        )
        if flagged_only and not flagged:
            continue
        rows.append({
            'day': path.stem,
            'section': path.parent.name,
            'words': stats['words'],
            'sentences': stats['sentences'],
            'fk_grade': fk,
            'flagged': flagged,
        })
    meta = {
        'course': course,
        'grade': grade_label,
        'band': band_name,
        'ceiling': ceiling,
        'threshold': threshold,
        'total_days': len(course_days(course)),
    }
    return meta, rows


def print_course_report(course, margin=DEFAULT_MARGIN, flagged_only=False):
    meta, rows = report_course(course, margin=margin, flagged_only=flagged_only)
    if meta['total_days'] == 0:
        print(f'{course}: no day files found under courses/{course}/')
        return

    thresh_str = f"{meta['threshold']:.1f}" if meta['threshold'] is not None else 'n/a'
    print(
        f"Course: {course}  |  Grade: {meta['grade']}  |  Band: {meta['band']}  |  "
        f"Flag threshold: FK > {thresh_str} (band ceiling + {margin:.1f})"
    )
    if meta['band'] == 'K-2':
        print('Note: K to 2 scores are noisy (small word counts, read-aloud prompts, oral vocabulary).')
    print(f"{'Day':<8} {'Section':<9} {'Words':>6} {'Sents':>6} {'FKGL':>6}  Status")
    print('-' * 52)

    flagged_count = 0
    scored = []
    for r in rows:
        fk_str = f"{r['fk_grade']:.2f}" if r['fk_grade'] is not None else 'n/a'
        if r['flagged']:
            status = 'FLAG (above band)'
        elif r['words'] < MIN_WORDS_TO_FLAG:
            status = f'low-words (<{MIN_WORDS_TO_FLAG})'
        else:
            status = 'ok'
        if r['flagged']:
            flagged_count += 1
        if r['fk_grade'] is not None:
            scored.append(r['fk_grade'])
        print(f"{r['day']:<8} {r['section']:<9} {r['words']:>6} {r['sentences']:>6} {fk_str:>6}  {status}")

    if scored:
        avg_fk = sum(scored) / len(scored)
        max_fk = max(scored)
        print('-' * 52)
        print(
            f"Summary: {len(scored)}/{meta['total_days']} days scored, "
            f"mean FK {avg_fk:.2f}, max FK {max_fk:.2f}, flagged {flagged_count}"
        )


def print_all_summary(margin=DEFAULT_MARGIN):
    courses = all_courses_with_days()
    print(
        f"{'Course':<36} {'Band':<5} {'Days':>4} {'MeanFK':>7} {'MaxFK':>6} "
        f"{'Thresh':>6} {'Flagged':>8}"
    )
    print('-' * 78)
    total_days = 0
    total_flagged = 0
    for course in courses:
        meta, rows = report_course(course, margin=margin, flagged_only=False)
        scored = [r['fk_grade'] for r in rows if r['fk_grade'] is not None]
        flagged = sum(1 for r in rows if r['flagged'])
        total_days += len(rows)
        total_flagged += flagged
        mean_s = f"{(sum(scored) / len(scored)):.2f}" if scored else 'n/a'
        max_s = f"{max(scored):.2f}" if scored else 'n/a'
        thr_s = f"{meta['threshold']:.1f}" if meta['threshold'] is not None else 'n/a'
        print(
            f"{course:<36} {meta['band']:<5} {len(rows):>4} {mean_s:>7} {max_s:>6} "
            f"{thr_s:>6} {flagged:>8}"
        )
    print('-' * 78)
    print(f"Total: {len(courses)} courses, {total_days} days, {total_flagged} flagged (margin +{margin:.1f})")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description='Report-only Flesch-Kincaid reading-level check for Curio Class student pages.'
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--course', help='Course slug under courses/ (for example, math-kindergarten)')
    group.add_argument('--all', action='store_true', help='Print one summary line per course with day files')
    parser.add_argument(
        '--margin',
        type=float,
        default=DEFAULT_MARGIN,
        help=f'Grade levels above band ceiling to flag (default: {DEFAULT_MARGIN})',
    )
    parser.add_argument(
        '--flagged-only',
        action='store_true',
        help='With --course, print only days flagged above the threshold',
    )
    args = parser.parse_args(argv)

    if args.all:
        print_all_summary(margin=args.margin)
    else:
        print_course_report(args.course, margin=args.margin, flagged_only=args.flagged_only)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
