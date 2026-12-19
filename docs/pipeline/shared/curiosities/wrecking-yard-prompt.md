Build a new Curio Class Curiosity: The Wrecking Yard (tools/wrecking-yard/, Curiosity No. 14).

Follow docs/agents/CODEX-CURIOSITY.md for everything it covers: the shape, the look, the kit, the files, the checks and the report. There is no spec.md. This prompt is the spec, so save it as tools/wrecking-yard/spec.md before you start. Where an older repo habit pushes toward lessons, levels or goals, the brief and this prompt win.

THE REAL THING
An engineer's failure yard. Engineers learn by breaking things: every collapse shows where the forces were going. The student builds anything they like, then breaks it any way they like, and watches exactly why it failed.

THE FEEL WE WANT
A kid opens it with no assignment and spends an afternoon building towers just to knock them down, and an adult does the same. Free-form, satisfying and a little ridiculous. The breaking is the payoff, and seeing why it broke is the learning. No people or animals are ever in it, and nothing is gory.

WHAT IT HAS TO DO
- The yard: one big side-on 2D lot that scrolls and zooms, with ground, a water channel at one end, and room for several builds at once. There is no grid: you draw beams, posts, walls, cables and slabs freely, and they snap only to each other's ends and to the ground.
- Materials with real behavior: wood, steel, brick or masonry, concrete, rope or cable, and glass. Each has its own density, stiffness and breaking strength, scaled from real values (cite them in the Manual). Rope only pulls. Brick and glass are strong when squeezed and weak when pulled. Steel bends before it snaps.
- Physics: write your own 2D engine in src.html (for example position-based or Verlet constraints), with no libraries. Every joint carries a force. When the force passes the material's limit, the joint breaks and the pieces fall, tumble and pile up as debris. It must hold 60 fps on a school Chromebook with a few hundred pieces. If it drops, degrade honestly (merge distant debris, put settled pieces to sleep).
- Stress you can see: every member glows from cool to hot by how close it is to its limit, all the time, not only during a break. Tapping a member shows its live force in newtons and the percentage of its limit, in a monospace readout.
- Wreckers, each a real way things fail, any of them usable on any build at any time:
  - Quake table: a section of ground that shakes, with strength and rhythm controls and a short jolt or long roll preset.
  - Wrecking ball: a crane with a pendulum ball. Set the mass, the cable length and the release angle.
  - Wave flume: send a flood surge or wave down the water channel. The force grows with the square of the speed, and the readout says so.
  - Wind: a steady wind or gusts, with a speed dial in m/s.
  - Catapult or trebuchet: fling a stone at any angle and power.
  - Your own hands: grab and drag any piece, or pull one beam out (load path, Jenga-style).
- Slow-motion replay: after any collapse, scrub back through the last few seconds at 1/8 speed, with stress colors, and see which joint went first. Mark it on the replay.
- Save and load builds on the device. A small shelf of starter builds to load and wreck: a brick wall, a truss bridge over the channel, a tall thin tower, a braced tower, a house on stilts, and an arch.
- A light game touch is fine if it adds fun and play stays open: for example a logbook that records the biggest collapse, the strongest wind a build survived, and the first joint to fail. No goals, levels, scores, stars, timers or pass/fail stamps.

THE LOOK
An engineering test yard at dusk: blueprint-blue ground lines, yellow crane steel, safety striping, stress colors glowing on the members, and a clipboard-style readout panel. Controls look like the real thing: a crane lever, a wave paddle, a dial anemometer. Include the maker's plate ("Curio Class Curiosities · No. 14 · The Wrecking Yard"), the Manual drawer, and Motion, Sound and Read on the yard's own power panel, all as the brief says. Use satisfying sound with Sound on: creaks as stress rises, cracks, thuds, water.

PARTS BIN (read, never edit)
- tools/earthquake-table/source/earthquake-table.html is an older build of the quake idea. Take anything that works, like its quake presets or stress meter. Leave out its numbered Tests ladder and fixed grid: those are why it is being replaced.
- tools/span-and-spire/ is No. 01. Take its family marks only.

ANCHOR AND REACH (for tool.draft.json, role "curiosity", claims no code)
Anchor: middle school engineering design, plus forces and interactions. Reach: grade 3 balanced and unbalanced forces, grade 4 energy, middle school energy transfer, high school engineering and natural hazards.

DONE WHEN
- A first-time kid builds and topples something in under two minutes, with nothing to read.
- Every wrecker works on every starter build and on a free-drawn build.
- Nothing freezes, explodes to infinity or lies at the extremes: 500 pieces, max wind with a big ball and a wave all at once, a build of only rope, a build floating in the air.
- It holds 60 fps on a mid-range Chromebook profile (throttle the CPU 4x in Chrome and report the frame rate).
- The short test, answered honestly in codex-report.md.
