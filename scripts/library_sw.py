"""Split the StoryWeaver export into one clean JSON per book.

Input: library/_sources/storyweaver/_all.json (saved from Cory's signed-in Chrome: {id: {meta, info, read}}).
Output: library/_sources/storyweaver/<id>.json with title, level, publisher, authors, illustrators, license,
attribution text, and pages [{text, image}] (largest illustration crop), plus _index.csv for curation.

The export folder is not in git, so the names a page must credit are kept in data/library/stories-sw-credits.csv
(book, author, illustrator, translator, license, copyright, link). scripts/build_site.py reads only that table and
stops on a blank or missing credit. A book with no translator says "none".

    python -X utf8 scripts/library_sw.py credits       write the table from the export (needs the export folder)
    python -X utf8 scripts/library_sw.py check         every book in stories-sw.csv has a full credit
    python -X utf8 scripts/library_sw.py --self-test
"""
import csv
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SW = ROOT / "library" / "_sources" / "storyweaver"


BOOKS = ROOT / "data" / "library" / "stories-sw.csv"
CREDITS = ROOT / "data" / "library" / "stories-sw-credits.csv"
FIELDS = ("id", "title", "author", "illustrator", "translator", "license", "copyright", "link")


def names(cell):
    """'Hlengiwe  Zondi ; Zimbili  Dlamini ' as 'Hlengiwe Zondi and Zimbili Dlamini'."""
    # the export repeats a last name once ("Karen Lilje Lilje"), beside the plain name
    out = list(dict.fromkeys(re.sub(r"\b(\w+)( \1\b)+", r"\1", " ".join(n.split())) for n in cell.split(";") if n.strip()))
    return " and ".join([", ".join(out[:-1]), out[-1]] if len(out) > 1 else out)


def credit_row(book_id, book):
    a = book["attribution"]
    own = re.search(r"Story Attribution:\n(.*?)Some rights reserved", a, re.S)
    own = " ".join(own[1].split()) if own else ""
    by = re.search(r"translated by (.+?) \.? ?©", own, re.I)
    holder = re.search(r"© ?(.+?) ?, (\d{4})", own)
    return dict(id=book_id, title=book["title"], author=names(book["authors"]), illustrator=names(book["illustrators"]),
                translator=names(by[1]) if by else "none", license=book["license"],
                copyright=f"{holder[1]}, {holder[2]}" if holder else "", link=book["url"])


def blanks(books, credits):
    """What is missing: a book with no row, a blank cell, or a license that differs from the book list."""
    out = []
    for b in books:
        c = credits.get(b["id"])
        if not c:
            out.append(f"{b['id']}: no credit row")
            continue
        out += [f"{b['id']}: {f} is blank" for f in FIELDS if not (c.get(f) or "").strip()]
        if c.get("license") != b["license"]:
            out.append(f"{b['id']}: license {c.get('license')!r} differs from the book list ({b['license']!r})")
    return out


def load_credits(books=None):
    """{book id: credit row}. Stops the build when any book's credit is missing or blank."""
    books = books if books is not None else list(csv.DictReader(open(BOOKS, encoding="utf-8")))
    credits = {r["id"]: r for r in csv.DictReader(open(CREDITS, encoding="utf-8"))} if CREDITS.exists() else {}
    bad = blanks(books, credits)
    if bad:
        raise SystemExit(f"{len(bad)} blank or missing book credits in {CREDITS.name}:\n  " + "\n  ".join(bad[:20]))
    return credits


def credit_line(c):
    by = f"Written by {c['author']}. Illustrated by {c['illustrator']}."
    if c["translator"] != "none":
        by += f" Translated by {c['translator']}."
    return f"{by} © {c['copyright']}. {c['license']}. Published on StoryWeaver."


def write_credits():
    rows = [credit_row(b["id"], json.loads((SW / f"{b['sw_id']}.json").read_text(encoding="utf-8")))
            for b in csv.DictReader(open(BOOKS, encoding="utf-8"))]
    with open(CREDITS, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return check()


def check():
    print(len(load_credits()), "book credits, none blank")
    return 0


def self_test():
    full = dict(id="a", title="T", author="A", illustrator="I", translator="none", license="CC BY 4.0", copyright="P, 2014", link="x")
    book = dict(id="a", license="CC BY 4.0")
    assert blanks([book], {"a": full}) == []
    assert blanks([book], {}) == ["a: no credit row"]
    assert blanks([book], {"a": dict(full, author=" ")}) == ["a: author is blank"]
    assert len(blanks([dict(book, license="CC BY 3.0")], {"a": full})) == 1
    assert names("Hlengiwe  Zondi ; Zimbili  Dlamini ") == "Hlengiwe Zondi and Zimbili Dlamini"
    assert names("Karen Lilje ; Karen Lilje Lilje") == "Karen Lilje"
    assert credit_line(full) == "Written by A. Illustrated by I. © P, 2014. CC BY 4.0. Published on StoryWeaver."
    load_credits()   # the committed table itself
    print("library_sw.py self-test: ok")
    return 0


def text_of(h):
    h = re.sub(r"<script.*?</script>", " ", h, flags=re.S)
    h = re.sub(r"<img[^>]*>", " ", h)
    h = re.sub(r"</p>|<br\s*/?>", "\n", h)
    t = html.unescape(re.sub(r"<[^>]+>", " ", h))
    lines = (" ".join(line.split()) for line in t.splitlines())
    return "\n".join(x for x in lines if x and not re.fullmatch(r"\d+/\d+", x))


def biggest(h):
    urls = re.findall(r'data-size(\d+)-src="([^"]+)"', h)
    return max(urls, key=lambda u: int(u[0]))[1] if urls else ""


def main():
    data = json.loads((SW / "_all.json").read_text(encoding="utf-8"))
    rows = []
    for sid, b in data.items():
        meta, pages = b["meta"], b["read"]["pages"]
        story = [{"text": text_of(p["html"]), "image": biggest(p["html"])} for p in pages if p["pageType"] == "StoryPage"]
        back = " ".join(text_of(p["html"]) for p in pages if p["pageType"] == "BackInnerCoverPage")
        lic = re.search(r"Released under (CC[ -][A-Z -]*?\d\.\d)", back)
        words = sum(len(p["text"].split()) for p in story)
        out = {
            "sw_id": sid, "slug": meta["slug"], "title": meta["t"], "level": meta["l"], "publisher": meta["pub"],
            "authors": meta["a"], "illustrators": meta["i"], "description": meta["d"], "reads": meta["r"],
            "license": lic.group(1).strip() if lic else "", "attribution": back, "words": words,
            "cover": biggest(pages[0]["html"]) if pages else "", "pages": story,
            "url": f"https://storyweaver.org.in/en/stories/{meta['slug']}",
        }
        (SW / f"{sid}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
        rows.append({k: out[k] for k in ("sw_id", "level", "title", "publisher", "license", "words", "reads", "description")})
    with open(SW / "_index.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "books")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    run = {"credits": write_credits, "check": check, "--self-test": self_test}
    sys.exit(run[cmd]() if cmd in run else main())
