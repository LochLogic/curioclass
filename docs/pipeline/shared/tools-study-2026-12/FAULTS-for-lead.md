# Faults found in live tools, for the lead

Found by playing on 2026-12-22. Nothing was changed. "Confirmed" means I saw it myself or found it in the tool's own code after the player reported it. The rest are one player's report, with steps.

## Wrong or misleading facts

| Tool | What it says or shows | What is right | Status |
|---|---|---|---|
| Germ Spread Sim | Title "How colds spread"; the "Flu shots in the class" switch makes children 60% less likely to catch the cold | Flu shots do not stop colds. Change the illness to flu, or remove the switch | Confirmed |
| Vanishing Point Studio, Find it | Any two crossing lines get "That is the vanishing point" | Only lines along edges running away from you meet there. My two random lines met beside a locker and passed | Confirmed |
| Nations of North America | The Great Lakes are missing; that area is filled as land | Draw the lakes. The tool's own text speaks of wild rice around them | Confirmed |
| Chord Explorer, Build a chord | An augmented chord reads "Home. This chord feels settled", and the text below it says unsettled | Unsettled | Reported |
| Career Match Quiz | "Not for me" on all 36 cards still gives "Mostly a Doer", with every score at 0 | Say there is no match yet | Reported |
| Career Match Quiz | Architect listed as "Grad school" | Often a five-year bachelor's degree plus a license; check the source | Reported |
| Field Lines | From the middle, "Double distance" moves the probe next to the other object. The field jumps 108 times while the text says one quarter | The rule holds for one object only. Limit the move or change the words | Reported |
| Lunch Tray Builder | The milk picture has an orange pastry on the carton | New picture | Confirmed |
| Animal Moves | "like a eagle", "like a elephant" | "an" | Confirmed in code |
| Habit Hero | "When do we wash your hands?" | "When do you wash your hands?" | Reported |

**To check, not sure:** Market Time Machine (gold falls about 18 percent in 1931, though its card says the price was fixed by law until 1971); Library Adventure ("Nonfiction books are true", with fairy tales in that section); Size of Everything ("An atom is about 60,000 times wider than its nucleus" fits hydrogen, not every atom); Outbreak Model ("more people than exist" beside the United States limit); Classifier Scenes (the flat hand for a table is drawn upright; needs a signer); Melody Maker (Hot Cross Buns rhythm); Me on the Map (North America view cuts off Mexico and Central America); Smoothie Lab (order 2 says 12 scoops fill the blender, elsewhere 24).

## Broken or blocked controls (laptop, 1366 by 768)

| Tool | Steps | Status |
|---|---|---|
| Note Ninja | Fresh visit, tap the C6 key: it jumps to bass clef, lines run up over the tabs and no note shows | Confirmed |
| Calm Corner | Shelly's speech bubble covers the lower half of the stretch card; clicks there do nothing | Reported |
| Feelings Faces | Show the clues: labels sit behind the child's picture | Reported |
| Concert Ticket Market | Price cap on: the "Legal price cap" label hides under the price tag | Reported |
| State Quest | Florida, Hawaii and south Texas are below the screen | Reported |
| Loop Garden | Garden 4 runs off the bottom | Reported |
| Undo Machine | Graph, then Puzzles: the puzzle picker is scrolled out of view | Reported |
| Sight Words | Spaces are lost round the bold words in the instruction line | Reported |
| Factor Forge | The button says "No more matches: melt it" while matches remain | Reported |

## One shared fault: the upright phone

**34 of 83 live tools cannot be used on an upright phone.** The picture is drawn at one fixed size and shrunk to fit, so buttons end up 8 to 17 pixels wide.

animal-moves, art-passport, beat-buddies, beat-lab, calm-corner, chord-explorer, classroom-phrases-game, community-map-words, contraction-crusher, corner-store, factor-forge, feelings-faces, feelings-weather-report, frame-it, germ-spread-sim, habit-hero, how-animals-see, i-spy-science, label-detective, library-adventure, line-safari, loop-garden, lunch-tray-builder, melody-maker, melt-or-not, mind-map, note-ninja, paint-mixer, resource-detective, safety-street, shape-talk, size-of-everything, sound-elevator, wonder-wall.

47 of the 81 tools with readable source shrink a fixed picture, and 34 of those carry their own copy of the shrinking code. (That these two counts are both 34 is chance; the lists differ.) Until it is repaired, a line such as "Turn your phone sideways" may help. Sideways was not tested.

Players also logged one missing file (a 404) on most first visits. Nothing visible was lost, and two tools I opened again showed none, so it may only be the page icon.
