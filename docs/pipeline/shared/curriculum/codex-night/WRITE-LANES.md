# Four writing lanes, one clone each

Each lane commits and pulls main after every job, so each one runs in its own clone. S:\CurioClass stays as the frozen checkout for the read runners. Do not pull there while the readers run.

| Lane | Clone | Command | Pushes to |
|---|---|---|---|
| Math, section plans (math grade 3 and up) | S:\CurioClass-write-math | `python -X utf8 scripts/section_run.py run math` | lane/sections-math |
| ELA, section plans (ELA grade 4 and up) | S:\CurioClass-write-ela | `python -X utf8 scripts/section_run.py run ela` | lane/sections-ela |
| Science, course run (science grade 4 and up) | S:\CurioClass-write-science | `python -X utf8 scripts/codex_lane.py run science` | lane/science |
| Social studies, course run (grade 4 and up) | S:\CurioClass-write-ss | `python -X utf8 scripts/codex_lane.py run social-studies` | lane/social-studies |

## Set up each clone (PowerShell, once per lane)

Replace `<lane>` with math, ela, science or ss.

    git clone https://github.com/LochLogic/curioclass S:\CurioClass-write-<lane>
    robocopy S:\CurioClass\build\lanes    S:\CurioClass-write-<lane>\build\lanes    /E
    robocopy S:\CurioClass\build\sections S:\CurioClass-write-<lane>\build\sections /E

The copies carry each lane's progress, so it resumes where it stopped instead of starting over. Then fix the stop files in that clone:

- **Math and ELA clones.** section_run refuses to start while an old codex_lane lane for the same subject has no STOP file. Make sure `build\lanes\math\STOP` (or `build\lanes\ela\STOP`) exists. Delete `build\sections\STOP` and `build\sections\<subject>\STOP` if present. Delete any stale `build\sections\<subject>\RUNNING`.
- **Science and social studies clones.** Delete `build\lanes\STOP` and `build\lanes\<subject>\STOP` if present.

Section runs also use the Claude CLI for the Opus review, so sign in to it once in each of the math and ELA clones.

## Start

Run each command in its own terminal, from its own clone. To stop a lane gently, create a STOP file in its folder: `build\sections\<subject>\STOP` for math and ELA, or `build\lanes\<subject>\STOP` for science and social studies.

## What to expect

- No lane touches the units the three fix threads hold (science grades 2 and 3, social studies grades 1 to 3). Both ladders start at grade 4. Each lane also waits on any unit that has a `unit/` branch on GitHub.
- The science and social studies lanes write a unit's days only after its key read passes. Their next units are in grade 4, and most of those units have no recorded pass yet. These two lanes may stop at a key wait soon. That is by design: the lead records the passes, and the lane picks them up from main.
- Lane branches are merged into main by pull request, once each gate check is green.
