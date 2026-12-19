Build a new Curio Class Curiosity: Chain Reaction Workshop (tools/chain-reaction/, Curiosity No. 15).

Follow docs/agents/CODEX-CURIOSITY.md for everything it covers: the shape, the look, the kit, the files, the checks and the report. There is no spec.md. This prompt is the spec, so save it as tools/chain-reaction/spec.md before you start. Where an older repo habit pushes toward lessons, levels or goals, the brief and this prompt win.

THE REAL THING
An inventor's workbench for chain-reaction machines: a marble that knocks a domino, which tips a lever, which pulls a string, which drops a bucket, which rings a bell. Real machines are made of the six simple machines, and every handoff passes energy along and loses a little.

THE FEEL WE WANT
A kid builds a ridiculous machine that runs across the whole screen and plays it again and again, tweaking one ramp at a time. An adult gets hooked on making it longer and sillier. Open-ended: there is no target and no "right" machine. Watching it run is the reward.

WHAT IT HAS TO DO
- The workshop: one big side-on 2D wall and floor that scrolls and zooms. Place parts anywhere. There is no grid, but parts snap gently to each other's edges.
- Parts tray: marbles and balls (rubber, steel, wood), ramps and tracks you can bend, dominoes, blocks, levers and seesaws, pulleys with string, wheels and axles, wedges, screws or spiral chutes, springs and launchers, buckets and cups, fans, a water tap with a cup, a bell, a balloon that pops, a pendulum, a gear pair, and a candle-free "starter" button. Every part can be sized, rotated and set to its material.
- Physics: write your own 2D rigid-body engine in src.html with no libraries: gravity, friction, bounce, rolling, rope and pulley constraints, hinged levers, and springs. It must be deterministic, so the same machine runs the same way every time. That determinism is what makes tweaking fun. It must hold 60 fps on a school Chromebook with a few hundred parts.
- Energy you can see: an optional overlay shows each moving part's kinetic and potential energy as a small bar, plus a running total for the whole machine that drops at each bump and slide (lost to heat and sound). Tap any part for its speed, height and energy in a monospace readout. Levers and pulleys show their force trade: the effort, the load and the distance moved.
- Run, pause, step one frame, slow-motion and rewind. A follow-camera that tracks the action down the machine.
- Save and load machines on the device. A small shelf of example machines to load, run and pull apart: a domino spiral, a marble run with a lever drop, a pulley lift, a seesaw launch, and one long silly machine that uses every part.
- A light game touch is fine if it keeps play open: for example a machine counter (how many handoffs, how long it ran, how far it traveled) shown after a run. No goals, levels, scores, stars, timers or puzzles to solve.

THE LOOK
A tinkerer's garage wall: pegboard, worn wood, brass and painted tin parts, chalk marks, warm work-light glow. Controls look like the real thing: a big red start plunger, a slow-motion crank, labeled bins for the parts tray. Include the maker's plate ("Curio Class Curiosities · No. 15 · Chain Reaction Workshop"), the Manual drawer, and Motion, Sound and Read on the workshop's own power panel, all as the brief says. Each part makes its own sound with Sound on: clacks, rolls, dings and pops.

PARTS BIN (read, never edit)
- If tools/wrecking-yard/src.html exists, read its physics engine and copy what helps into your own src.html. Do not edit that tool.
- tools/span-and-spire/ is No. 01. Take its family marks only.

ANCHOR AND REACH (for tool.draft.json, role "curiosity", claims no code)
Anchor: grade 4 energy transfer. Reach: K-2 pushes and pulls, grade 3 forces and motion, middle school energy and simple machines, high school conservation of energy.

DONE WHEN
- A first-time kid places a ball on a ramp, hits start, and knocks something over in under two minutes, with nothing to read.
- Every example machine runs the same way ten runs in a row.
- Nothing freezes, tunnels through parts or creates energy at the extremes: 400 dominoes, a steel ball at max launch, a pulley loop, a machine with no start, and a part dropped mid-run.
- It holds 60 fps on a mid-range Chromebook profile (throttle the CPU 4x in Chrome and report the frame rate).
- The short test, answered honestly in codex-report.md.
