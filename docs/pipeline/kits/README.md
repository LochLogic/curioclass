# Kit templates (profile-driven)

One template per layer and role, rendered for any course from its subject's profile in data/kits/subjects.csv by
`scripts/kit.py` (Lemay, 2026-12-08: one generic kit, not hand kits per subject).

| Template | Roles | Renders |
|---|---|---|
| unit-write.md | write | the unit-plan writer brief for generic subjects (arts keeps docs/pipeline/briefs/plan-arts.md) |
| unit-read.md | read, final | the contributor read and Claude's trusted final read of unit plans, every subject |

Arts and Music also has section and day briefs, filled from docs/pipeline/kit/ by `scripts/arts_brief.py`:
`python -X utf8 scripts/kit.py brief section write visual-arts-grades-k-to-2 1` (or `day`, or `read`).

    python -X utf8 scripts/kit.py brief unit write library-and-research-skills-kindergarten 1
    python -X utf8 scripts/kit.py brief unit final math-grade-3 1 2 3

Tokens are `{name}` (kit.py `slots()`); a block between `<!-- role:final -->` and `<!-- /role -->` is kept only for
the roles it names. kit.py's self-test renders every template for every profile and fails on an unfilled token.

Rules: what differs by subject lives in the profile and the documents it names (APPROACH, STANDARD, lens), never in
a template. A pilot's lessons go into the template so every subject gets them. Section, day and key kits stay in
docs/pipeline/kit/ (coursegen.py, core subjects) until the social studies kit lock lifts; they move here next.

Never open (data/homes.csv kinds never-touch, state, blind; scripts/homes.py briefs keeps this line): .claude/, docs/Return/, Gemini/, Gemini.*, data/media-manifest.txt, any path containing ela-6, docs/reviews/*reconcile*.
