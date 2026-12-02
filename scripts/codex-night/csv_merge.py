"""Three-way, cell-by-cell merge of a CSV in a conflicted git merge (fix pool, 2026-12-02).

merge_text(base, ours, theirs) -> (text, conflicts). Rows are matched by position when all three versions have the
same ids in the same order, else by id (a header column named id or ending in _id, or the first column) when every
id is unique. Per cell: a side that changed wins; both sides making the same change is kept; different changes on
both sides are a conflict, and then nothing is written. Rows the merge did not change keep their raw text, so quoting
and line endings are left as they were.
"""
import csv
import difflib
import io
import re


def records(text):
    """[(fields, raw text of the record)] for a CSV text, the header included."""
    lines = text.splitlines(keepends=True)
    out, i = [], 0
    rd = csv.reader(iter(lines))
    prev = 0
    for row in rd:
        n = rd.line_num
        out.append((row, ''.join(lines[prev:n])))
        prev = n
    return out


def eol(text):
    return '\r\n' if '\r\n' in text else '\n'


def id_col(header):
    for i, h in enumerate(header):
        h = h.strip().lower().lstrip('﻿')
        if h == 'id' or h.endswith('_id'):
            return i
    return 0


def serial(fields, nl):
    b = io.StringIO()
    csv.writer(b, lineterminator=nl, quoting=csv.QUOTE_MINIMAL).writerow(fields)
    return b.getvalue()


def sentences(s):
    return [x for x in re.split(r'(?<=\. )', s) if x != '']


def merge_cell(b, o, t):
    """Both sides changed one cell differently: carry ours' sentence-level changes (base -> ours) into theirs, each
    applied only where its old block occurs exactly once in theirs. None when that cannot be done."""
    bs, os_ = sentences(b), sentences(o)
    res = t
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, bs, os_, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        old, new = ''.join(bs[i1:i2]), ''.join(os_[j1:j2])
        if not old:                                   # pure insertion: anchor on a neighbouring base sentence
            if i1 > 0:
                old, new = bs[i1 - 1], bs[i1 - 1] + new
            elif i1 < len(bs):
                old, new = bs[i1], new + bs[i1]
            else:
                return None
        if res.count(old) != 1:
            return None
        res = res.replace(old, new, 1)
    return res


def merge_row(b, o, t):
    """(fields, conflict cells) for one row."""
    n = max(len(b), len(o), len(t))
    pad = lambda r: r + [''] * (n - len(r))
    b, o, t = pad(list(b)), pad(list(o)), pad(list(t))
    res, bad = [], []
    for i in range(n):
        if o[i] == t[i] or t[i] == b[i]:
            res.append(o[i])
        elif o[i] == b[i]:
            res.append(t[i])
        else:
            m = merge_cell(b[i], o[i], t[i])
            if m is None:
                res.append(o[i])
                bad.append(i)
            else:
                res.append(m)
    return res, bad


def merge_text(base, ours, theirs):
    B, O, T = records(base), records(ours), records(theirs)
    nl = eol(theirs)
    if not (B and O and T):
        return None, ['empty file']
    k = id_col(T[0][0])
    key = lambda r: r[0][k] if len(r[0]) > k else ''
    conflicts = []
    out = []

    def emit(b, o, t, label):
        if o[0] == t[0]:
            out.append(t[1] if t[1].endswith(('\n', '\r')) or t is T[-1] else t[1])
            return
        if o[0] == b[0]:
            out.append(t[1])
            return
        if t[0] == b[0]:
            out.append(o[1])
            return
        row, bad = merge_row(b[0], o[0], t[0])
        if bad:
            conflicts.append('%s: column(s) %s changed differently on both sides' % (label, ', '.join(
                (T[0][0][i] if i < len(T[0][0]) else str(i)) for i in bad)))
        out.append(serial(row, nl))

    if [key(r) for r in B] == [key(r) for r in O] == [key(r) for r in T]:
        for i, (b, o, t) in enumerate(zip(B, O, T)):
            emit(b, o, t, 'row %d (%s)' % (i + 1, key(t)))
    else:
        ids = [[key(r) for r in X] for X in (B, O, T)]
        if any(len(set(x)) != len(x) for x in ids):
            return None, ['ids are not unique and the rows moved; left for a person']
        bm, om, tm = ({key(r): r for r in X} for X in (B, O, T))
        order = list(ids[2])
        for i, x in enumerate(ids[1]):                # rows ours added: after their predecessor in ours
            if x not in tm and x not in bm:
                prev = ids[1][i - 1] if i else None
                order.insert(order.index(prev) + 1 if prev in order else len(order), x)
        for x in order:
            b, o, t = bm.get(x), om.get(x), tm.get(x)
            if t is not None and o is None:
                if b is not None and b[0] == t[0]:
                    continue                          # ours deleted it, theirs left it alone
                if b is not None:
                    conflicts.append('row %s: deleted on one side, changed on the other' % x)
                out.append(t[1])
            elif t is None:
                if b is not None:                     # theirs deleted it
                    if o[0] != b[0]:
                        conflicts.append('row %s: deleted on one side, changed on the other' % x)
                    continue
                out.append(o[1])                      # ours added it
            elif b is None:
                if o[0] != t[0]:
                    conflicts.append('row %s: added differently on both sides' % x)
                out.append(t[1])
            else:
                emit(b, o, t, 'row %s' % x)
    text = ''.join(r if r.endswith(('\n', '\r')) else r + nl for r in out[:-1]) + (out[-1] if out else '')
    if theirs.endswith(('\n', '\r')) and not text.endswith(('\n', '\r')):
        text += nl
    return (None if conflicts else text), conflicts
