STATUS: FAIL
RIPPLE: none
# Delta read: WG I frame, paper path and map tool marker
Reader: Claude (fresh delta reader)

## What changed

One bullet of docs/courses/world-geography-and-ancient-civilizations-i/frame.md ("Paper path", lines 66 to 71). The bullet keeps its old text and adds two sentences:

- "In a room with no device, the paper path meets D2.Geo.3.6-8's digital part by decision; where a device is in the room, the electronic route runs."
- "Pending(tools/region-map-maker/region-map-maker.html): the Curio Class map tool for that route is issue #690; until it lands, the electronic route uses a web map that needs no sign-in."

The parent diff is empty.

I checked the new text against these:
- The progression row ss6-africa-geography (data/progressions/social-studies.csv line 147). It asks for "one simple electronic map with a tool that needs no account and stores nothing off the device (a Curio Class single-file map tool, or a web map that needs no sign-in), with a paper path".
- The C3 file's D2.Geo.3.6-8 ("Use paper and digital mapping and graphing...").
- The rest of the frame (the paper-path bullet, the WHST.6-8.6 sentence, unit 9's table row).
- scripts/stale.py, docs/TOOL-CONTRACT.md, docs/KIT.md and .gitignore.

The content matches the row and the rest of the frame:
- "Paper path meets the digital part" fits the row's "with a paper path".
- The interim "web map that needs no sign-in" is one of the two tools the row itself names.
- "Where a device is in the room, the electronic route runs" fits "no day needs a device".
- The WHST.6-8.6 sentence still holds, because it speaks of the paper path.

The new lines also pass stale.py today:
- The marker's path has a "/" and the file is absent, so the marker counts as still waiting.
- "until it lands" is not matched by the work-status pattern, and it falls inside the Pending clause in any case.

## Findings

1. **The marker names a build output that is never committed, so the stale check will not catch the note once issue #690 lands.** The exact text is `Pending(tools/region-map-maker/region-map-maker.html):`.
   - **What the check tests.** stale.py resolves a path marker "once the file exists".
   - **Why that file will not be there.** .gitignore lines 12 to 16 say "tool bundles are build output (build_site.py and check_tools.py remake them from src.html)" and ignore `tools/*/*.html`. They make exceptions only for `src.html` and two older tools (state-quest, elements-inspector). New tools start from `kit/starter/src.html` (docs/KIT.md), so what #690 will commit is `tools/region-map-maker/src.html` and `tool.json`, not `region-map-maker.html`. This checkout shows the pattern: 250 tools have `src.html`, and no tool has a committed `<id>.html` beyond the two exceptions.
   - **Effect.** In a clean checkout, the marker stays unresolved after the tool merges. "until it lands, the electronic route uses a web map" would then go stale without the check failing. It would fire only on a machine that happened to bundle the tool locally.
   - **Rule broken.** The stale-note rule (docs/HANDOFF.md line 184, the stale.py docstring) needs a marker the checker can test for the work landing. This marker cannot reliably be tested, and it defeats the purpose the brief gives it.
   - **Fix.** Point the marker at a committed file every built tool must have. Per docs/TOOL-CONTRACT.md, "A folder with `tool.json` turns that concept ... into a built tool", so use `Pending(tools/region-map-maker/tool.json)`. `src.html` also works if #690 is built on the kit.
   - **Not checked.** The tool id `region-map-maker` is not yet in data/tools-concepts.csv, and I could not see issue #690. Confirm the id matches what #690 will create.

Not failed (noted only): "by decision" names no one and no date. The only record I found is docs/reviews/unit-reads-open-items-2026-12-07.md, which lists it under "For the owner" ("The frame now says that the paper path meets D2.Geo.3.6-8's digital part, by decision"). The other decisions in this frame carry a name and date, for example "(Cory, 2026-11-14; ...)". If the owner has made the call, adding that attribution would make it traceable. A teacher can act on the wording as it stands.

## For the lower layers

- **The unit 9 plan (s09.md) already agrees.** Day 130's row says "without one, the paper path stands for the electronic part, as the frame sets". The record sheet says "Without a device, P c and P d record the paper path, not a miss". Nothing to fix.
- **The scope and sequence and days.csv already agree.** The scope (line 104) and days.csv days 120 and 121 describe the device route as "a tool that needs no account and stores nothing off the device".
  - When section 9.1 and those days are written, they should name the interim tool the frame now sets: a web map that needs no sign-in and stores nothing off the device.
  - When the #690 tool lands, the day text naming the tool will need the same rewrite the marker forces on the frame.
<!-- read-kind delta -->
<!-- read-hashes {"frame:world-geography-and-ancient-civilizations-i": {"docs/courses/world-geography-and-ancient-civilizations-i/frame.md": "153ea9a6c54b9cdc"}} -->