# Build plan: the bench, one fresh agent at a time

> **Record, not current (2026-12-21):** the old tool build waves; the catalog is a parts bin (DESK-ANSWERS 2026-12-09) and tool order is ROADMAP Track 1. Kept for its history and inbound links; for the current state read docs/HANDOFF.md.

Agreed with Cory 2026-10-25. 532 concepts are on the bench. They get built in waves, each tool by its own fresh
agents, so nothing drifts over a long run and the 300th tool gets the same care as the first.

**Tools only.** This file covers interactive tools. Courses (sections and days) run by docs/COURSE-RUN.md and the
kit in docs/pipeline/kit/, not by these waves.

## Why fresh agents

A long session that builds tool after tool starts to blur them: it misremembers what it built, repeats ideas and
invents facts. Here no agent ever sees more than one tool, and everything it needs is in files, not in memory:
the concept catalog, the neighbors script, the kit, the family specs and the briefs below.

## Names for each step (Cory, 2026-11-08)

"Review" alone is never used: it could mean five different moments. Each check has its own name, and the files keep
their old names so nothing breaks (a flattened tool keeps them as part names inside tool.md, below).

| # | Who | Name | File it leaves |
|---|---|---|---|
| 1 | Codex (or a helper) | **Build** | codex-report.md |
| 2 | Codex (or a helper) | **Self-check**: the builder checks its own build | codex-review.md |
| 3 | Claude | **Refine**: three lenses and a fix list | refine/*.md, refine.md (OPEN) |
| 4 | Codex (or a helper) | **Fix** | polish.md |
| 5 | Claude | **Exit check**: PASS, or another round of Fix | refine.md (PASS or ROUND 2) |
| 6 | Claude | **Art and voice** | art/*.webp, voice/ |
| 7 | Claude | **Finish check**: the finished tool, with its art and voice (REFINE.md, "Final look") | final.md |
| 8 | Cory | **Sign-off**, on the Desk (the Review Desk) | the Desk |

The Desk is where Cory signs off and answers question cards. A tool that fails a check goes back to Fix. Before Build come
**Idea** (the catalog line) and **Spec**; the board (`scripts/board.py`) and the Desk's stats count each tool under the last
step it has finished, in this same order, so the columns read Idea, Spec, Build, Self-check, Refine, Fix, Exit check, Art
and voice, Finish check, Your sign-off, Live.

## The pipeline for one tool

| Step | Who | Brief | Output |
|---|---|---|---|
| 1. Spec | fresh spec agent | `docs/agents/SPEC.md` | `tools/<id>/spec.md` (one idea, not-like list, content, art, voice, sources, done-when) |
| 2. Spec check | the integrating session (Claude) | this file | a batch read of the wave's specs for overlap and fit; Cory may skim |
| 3. Build | fresh build agent | `docs/agents/BUILD.md` | draft tool: src.html, tool.draft.json, notes.md, art/prompts.json, voice/lines.json |
| 4. Refine | three fresh lens agents, cold, then the build agent polishes, then a fresh exit check | `docs/agents/REFINE.md` | `tools/<id>/refine/<lens>.md`, then `tools/<id>/refine.md` with PASS or ROUND 2 first |
| 5. Round 2 | only if the exit check fails (at most 2 rounds) | refine.md | then another exit check |
| 5b. Lesson plan | fresh plan agent, after a PASS | `docs/agents/PLAN.md` | `tools/<id>/plan.md`, checked by `scripts/check_plans.py` (docs/LESSON-PLANS.md) |
| 6. Integrate | the integrating session | this file | commit, board, art and voice queues |
| 7. Art | daily rhythm (docs/ART.md) | | Cloudflare, local FLUX, Codex, Gemini for people |
| 8. Voice | daily rhythm (scripts/voice.py) | | Gemini or the local voice |
| 9. Sign-off | Cory, on the Desk | | approve, or notes back to step 5 |
| 10. Live | rename tool.draft.json to tool.json, make the card art (`python scripts/preview.py <id>`, look at it), deploy | | preview.svg |

`python scripts/board.py` shows where every tool is (docs/BUILD-BOARD.md). The stage comes from data/tool-stages.csv,
its one home: the step that moves a tool runs `python -X utf8 scripts/tool_stages.py set <id> <stage> --record <file>`,
naming the file that proves it, and `tool_stages.py check` (in `gate.py --all`) fails a row whose record is gone and
notes where the files look like another stage.

## One record per tool (consolidation step 5 item 5, 2026-11-25)

idea.md and spec.md stay as they are. Everything after Spec (the "File it leaves" column above: build report,
self-check, refine and its lens reports, fix, the exit check inside refine.md, the art plan, finish check, handoff)
belongs in one file, `tools/<id>/tool.md`, one part per old file name with a dated log at the end; a super-check
script goes in `tools/<id>/checks/`. `python -X utf8 scripts/tool_record.py flatten <id>` folds a tool's old files in
(`--dry-run` first) and moves earlier rounds (polish-1.md, refine-2026-10-28.md) to the archive. Every tool that had record
files was flattened on 2026-11-25 (194 tools, Cory, Desk q-tool-record-1); a new part is written into tool.md by the
step that makes it. Readers (board.py, refine_pack.py) read through `tool_record.part` and `has`, which also take an
old loose file, so a stray one still reads; `tool_record.py check` fails a part that is in both places. The briefs in docs/agents/ still name the old files; they
change when tool work resumes, with steps 2 to 4 and 6 of the consolidation's step 5 (later.csv). Teacher pages stay
their own files: notes.md, plan.md, exit.md.

## Overlap: kit, family engine, tool

See `docs/KIT.md`. The kit is what every tool does the same way. A family engine (`docs/families/`) is the shared
mechanic of a collection, designed once; its first tool builds it, its siblings reuse it and differ in content and
framing. The tool is its one idea. The spec agent's "Not like" section, fed by `scripts/neighbors.py`, keeps two
tools from teaching the same thing the same way. Family engines specced so far: number-line, data-desk, graphing.

## Variety

Already enforced by the concept catalog (`scripts/check_concepts.py`): no format above 25% of a subject, at least 8
formats per subject, no three of a format in a row within a grade, unique titles. Cory: no notes.

## Waves

`data/waves.csv` assigns tools to waves.

- **Wave 0 (done 2026-10-25):** the kit, the starter, the briefs, neighbors.py, board.py, three family specs.
- **Wave 1 (pilot, 20 tools):** two from each of the three families (the first builds the engine, the second proves
  reuse) and 14 standalone tools across subjects, grades K-12 and 14 formats. It measures cost per tool, the
  verifier's catch rate and how often Cory sends one back. Decide the wave size after it.
- **Then waves of 30 to 50**, grouped by family and grade band so engines land before their siblings.

Held back from early waves: ASL (graphics only, no video or photos; design path docs/agents/roadmap/ASL-SIGN-STRIP.md; needs Deaf
educator review), Spanish (needs a
native-speaker review), and hard history (needs extra care and teacher guidance). They get their own waves.

## Sign-off tiers

Cory signs off on every K-2 tool and every sensitive one (hard history, health, mental health) in full. For other tools
the Refine lenses do the deep check and Cory spot-checks about one in four, plus anything the verifier flagged.

## Voice

Gemini's daily quota (about 150 lines a day) can't voice 500 tools, so each tool gets ONE Gemini line in its own
voice and style, and `scripts/localvoice.py` (Qwen3-TTS on this PC, no limit) clones that voice for every other line.
Cory compared them 2026-10-25: the clone of the Gemini voice is good; Qwen's own designed voices sounded wrong for
children's tools and are not used. See docs/TOOL-CONTRACT.md (Polish, Sound and voice) and docs/ART.md for the art rhythm.

## Running a wave (for the integrating session)

1. `python scripts/board.py --wave N` for the list.
2. Spec agents in parallel (they only write spec.md). Read all the specs together; send back overlaps.
3. Build agents, then Refine (lenses, polish, exit check), then plan agents for each PASS, one tool each. Builds only touch their own tool folder, so they can run in
   parallel; a family's first tool runs before its siblings (it writes the engine).
4. Integrate: check_tools, commit, board, queue art and voice, add to the Review Desk when art and voice are in.
5. Cross-link (every build, not just tools): link the new piece from where a teacher or child would look for it, and
   link out from it to what it pairs with. A tool links to its topic, word wall, anchor chart, games, research cards and
   worksheets; a Supply Closet item (word wall words, research cards, games, printables) is mapped to the topics it
   serves so topic pages show it; a new collection links to and from its members. Ask: where would someone expect to
   find this, and where should they go next? Check the topic page and the closet shelf both show it.
   A new topic also gets a row in data/sequence.csv (its stop on the Teaching map; the build warns until it has one).
