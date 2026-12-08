STATUS: PASS
RIPPLE: none
# Delta re-check: WG I frame, paper path and map tool marker
Reader: Claude (fresh delta reader, re-check)

## What changed

One bullet of docs/courses/world-geography-and-ancient-civilizations-i/frame.md ("Paper path", lines 66 to 72). Since the earlier delta read (r1, frame hash 153ea9a6c54b9cdc), two things in it changed:
- "by decision" now carries who decided and when: "(Claude, 2026-12-07; kept by Lemay, 2026-12-08, with the tool asked for in issue #690)".
- The marker now reads `Pending(tools/region-map-maker/tool.json):` and no longer names `region-map-maker.html`.

The rest of the added text is the same as in r1: the paper path meets D2.Geo.3.6-8's digital part in a room with no device, and the electronic route runs where there is a device. Until #690 lands, that route uses a web map that needs no sign-in. The parent diff is empty.

## Earlier finding

Fixed. The r1 finding was that the marker named a build bundle, `tools/*/*.html`, which .gitignore ignores, so in a clean checkout it would never resolve.
- docs/TOOL-CONTRACT.md lists `tool.json` as required (line 10) and says "A folder with `tool.json` turns that concept ... into a built tool" (line 16). Every built tool commits one: `git ls-files 'tools/*/tool.json'` lists 92.
- .gitignore ignores `tools/*/*.html` (except src.html and two older bundles), `tools/*/host.html`, `tools/*/art/raw/`, `tools/*/voice/raw/` and `tools/*/pipeline/raw/`. None of these covers `tool.json`. `git check-ignore -v tools/region-map-maker/tool.json` returns nothing (exit 1).
- The marker keeps to the stale.py docstring form: `Pending(<path>): <note>`, with a path from the repository root. The path has a "/", and `tools/region-map-maker/` does not exist yet, so the marker counts as still waiting. `python -X utf8 scripts/stale.py check` on the frame reports 0 failures. "until it lands" does not match the work-status pattern, and it falls inside the Pending clause in any case.
- The r1 note about the missing name and date on "by decision" is also addressed. The new attribution follows the frame's own pattern ("(Cory, 2026-11-14; ...)"). Lemay is the owner name that docs/HANDOFF.md uses for decisions of the same days (lines 25, 37 and 50).

## Findings

None. I found no hard fault in the diff:
- **No contradiction with the progression row.** Row ss6-africa-geography (data/progressions/social-studies.csv line 147, D2.Geo.3.6-8) asks for "one simple electronic map with a tool that needs no account and stores nothing off the device (a Curio Class single-file map tool, or a web map that needs no sign-in), with a paper path".
  - The interim web map is one of the two tools the row itself names.
  - The #690 tool is the row's other option.
  - The paper path is the row's own "with a paper path".
- **No contradiction with the rest of the frame.** The bullet still opens "no day needs a device", and the device route runs only "where a device is in the room". The WHST.6-8.6 sentence ("the paper path keeps every product off a device") still holds.
- **No false claim found.** The attribution matches the owner-decision style in docs/HANDOFF.md. I cannot see GitHub issue #690 from here.
- **A teacher can act on it.** With no device, use the paper path. With a device, use a web map that needs no sign-in until the Curio Class tool lands.

Noted, not failed:
- The tool id `region-map-maker` is not yet in data/tools-concepts.csv. Its nearest neighbour is `map-maker`, a grade 3 studio concept. If #690 builds the tool under another id, the marker will never resolve. Whoever lands #690 should keep the id, or move the marker.
- The interim route says only "needs no sign-in". The row also asks that the tool store nothing off the device. Day text should carry both (see below).

## For the lower layers

- r1 found that the unit 9 plan (s09.md, day 130 and its record sheet) already agrees with "the paper path stands for the electronic part". Nothing in this change alters that.
- When section 9.1 and days 120 and 121 are written, they should name the interim tool as the row has it: a web map that needs no sign-in and stores nothing off the device. When #690 lands, they need the same rewrite the marker will force on the frame.
<!-- read-kind delta -->
<!-- read-hashes {"frame:world-geography-and-ancient-civilizations-i": {"docs/courses/world-geography-and-ancient-civilizations-i/frame.md": "e1c596d1ec143b7c"}} -->
