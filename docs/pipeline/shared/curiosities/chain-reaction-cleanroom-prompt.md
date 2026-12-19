From a cleanroom state, build a new Curiosity (exploration with a fun and exciting feel): Chain Reaction Workshop.

Do not use context or data from other folders on this machine. Work only in this empty folder. Deliver one self-contained index.html that runs offline with no network requests and no libraries, plus codex-report.md. You decide the look.

THE REAL THING An inventor's workbench for chain-reaction machines: a marble knocks a domino, which tips a lever, which pulls a string, which drops a bucket, which rings a bell. Real machines are made of simple machines, and every handoff passes energy along and loses a little.

THE FEEL WE WANT A kid builds a ridiculous machine that runs across the whole screen and plays it again and again, tweaking one ramp at a time. An adult gets hooked on making it longer and sillier. There is no target and no right machine. Watching it run is the reward. No people or animals are ever in it.

WHAT IT HAS TO DO
The workshop: one big side-on 2D space that scrolls and zooms. No grid: place parts anywhere; they snap gently to each other's edges.
Parts, as examples, not a complete list: balls of different materials, bendable ramps and tracks, dominoes, blocks, levers and seesaws, pulleys with string, wheels and axles, wedges, spiral chutes, springs and launchers, buckets, fans, a water tap, a bell, a balloon that pops, a pendulum, gears, and a start button. Every part can be sized, rotated and set to its material.
Physics: write your own 2D rigid-body engine, with no libraries: gravity, friction, bounce, rolling, rope and pulley constraints, hinges and springs. It must be deterministic, so the same machine runs the same way every time; that is what makes tweaking fun. It must hold 60 fps on a school Chromebook with a few hundred parts.
Energy you can see: an optional overlay shows each moving part's kinetic and potential energy, and a running total for the whole machine that drops at each bump and slide (lost to heat and sound). Tapping a part shows its speed, height and energy in a monospace readout. Levers and pulleys show their trade: effort, load and distance moved.
Run, pause, step one frame, slow motion and rewind. A camera that follows the action down the machine.
Save and load machines on the device. A small shelf of example machines to load, run and pull apart: a domino spiral, a marble run with a lever drop, a pulley lift, a seesaw launch, and one long silly machine that uses every part.
Sound is welcome: every part has its own clack, roll, ding or pop.
A light game touch is fine if it adds fun and play stays open: for example a counter after each run (handoffs, run time, distance traveled). No goals, levels, scores, stars, timers or puzzles to solve.
Keep input and motion behind one layer so keyboard control and a reduced-motion mode can be added later without a rewrite.

DONE WHEN
A first-time kid puts a ball on a ramp, hits start, and knocks something over in under two minutes, with nothing to read.
Every example machine runs the same way ten runs in a row.
Nothing freezes, tunnels through parts or creates energy at the extremes: 400 dominoes, a heavy ball at max launch, a pulley loop, a machine with no start, a part dropped in mid-run.
It holds 60 fps on a mid-range Chromebook profile (throttle the CPU 4x in Chrome and report the frame rate).
The short test, answered honestly in codex-report.md: would a kid open it with no assignment? Would an adult play with it for fun? Is the real physics the interface itself? Does it work with no score and no finish line?
