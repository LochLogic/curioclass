# Codex brief: science K picture art (PC run)

Owner's call, 2026-12-01: pictures may be made locally or with Codex.

## Before you start
- Pull main. PR #106 must be merged first. It adds `data/art/science-kindergarten/manifest.csv` and the lesson.py support.
- Work on a new branch, `art/science-kindergarten`. Do not edit any file under `courses/`, `docs/` or `scripts/`.

## What to make
For each row of `data/art/science-kindergarten/manifest.csv`:

- **kind = drawing:** make one image from the `prompt` column. Save it at the path in `file` (for example `art/science-kindergarten/u01-2-cards-repair-01.png`). Then set `status` to `made`.
- **kind = photo:** skip it. These are real photographs or dated records, so they must never be generated. Leave `status` as `to make`.
- **kind = check:** read the `description`.
  - If it describes something to draw, draw it and set `status` to `made`.
  - If it is a spoken prompt, a caption or a note, set `status` to `not a picture`.

## Drawing rules (the row's own "Piece rules" win where they differ)
- Plain black line drawing on a white background, with thick lines and no shading. Children should be able to read it at a glance.
- No printed words, letters or numbers, unless the description names a word to print (for example "Word under it: keep").
- No brand names or logos, and no recognizable real people.
- No characters from existing books, films or games. "Pip" is our own plain character, so keep Pip simple and consistent across images.
- Show people with a range of skin tones, and never attach them to a named child.
- Draw exactly what the description says, nothing extra. Where it says a gap, an arrow, a count or a position (for example "the long-arrow dot is clearly farther"), get it right. Each card's answer depends on those details.
- Use a 4:3 landscape PNG, 1024 px wide. Convert to grayscale and keep each file under 300 KB.

## Finish
- Run `python -X utf8 scripts/lesson.py build`. Spot-check five pages, such as `build/lessons/science-kindergarten/u01-2/cards-repair.html`.
- Commit the images and the updated manifest. Push and open a PR titled "Science K picture art".
- List any rows you could not draw, and say why.
- Afterwards, a blind reader compares each image with its description before the course goes live.
