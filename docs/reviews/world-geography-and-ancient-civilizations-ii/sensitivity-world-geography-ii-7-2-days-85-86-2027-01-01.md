# Sensitivity read: World Geography and Ancient Civilizations II, section 7.2, days 85 and 86, 2027-01-01

Read whole: d085.md, d086.md, atlas.md, documents.md, transfer.md, boards-86.md, flaps-86.md, opener.md, the day 85 and 86 questions in items.csv and their rows in wrongs.csv. The drawings in atlas.md, transfer.md and boards-86.md were also looked at as pictures. For days 82 to 84 only the changes since the 2026-12-30 read were checked.

## What I studied

Opened as pages:

- Polynesian Voyaging Society, Polynesian Wayfinding (https://hokulea.com/polynesian-wayfinding/). The community's own. Navigators cross open ocean by stars, sun and swells, without instruments. Mau Piailug of Satawal taught Nainoa Thompson, who began training new navigators in 1992.
- International Meridian Conference proceedings, 1884 (https://www.gutenberg.org/cache/epub/17759/pg17759-images.html), searched in full text. The delegates' own words, France and Hawaii among them. The three extracts on sheet S match it. The Final Act vote was 22 for, San Domingo against, Brazil and France abstaining. Resolutions are worded as proposals to governments.
- Royal Museums Greenwich, What is the prime meridian (https://www.rmg.co.uk/stories/topics/what-prime-meridian-why-it-greenwich). The observatory's own museum. Nearly two-thirds of ships already used Greenwich charts. Other zero lines were in use for centuries.
- Royal Museums Greenwich, H4 (https://www.rmg.co.uk/collections/objects/rmgc-object-79142). Dates Harrison's watch to 1759, as the pages do.
- International Bureau of Weights and Measures, Time metrology (https://www.bipm.org/en/time-metrology). Many national laboratories send clock data. The page names no single place that sets world time.
- Time and Date, International Date Line (https://www.timeanddate.com/time/dateline.html). Countries choose their side. Kiribati, Samoa and Tokelau moved. East subtracts a day, west adds one.
- REL Pacific, Lessons from the canoe (https://ies.ed.gov/learn/blog/lessons-canoe-blog-series-blog-1). An education guide. Voyaging is taught today in schools and communities across the Pacific.
- Introduction to Human Geography, A Short History of Geography (LibreTexts). Environmental determinism said climate made some peoples superior and put Europeans in the ideal place. It was tied to eugenics. This is the main error to look for on day 85.
- Wikipedia, Timbuktu and Bria, for coordinates only.

Seen only through a search summary: news and law pages on Samoa's 2011 date line change.

## Verdict

Pass with fixes. The pages treat zero as an agreed choice that ranks no one, and mark "Climate fixes every job" and "Terrain decides every settlement" as wrong. One practice question puts a buoy inside a landlocked African country and needs correcting.

## Must fix

1. data/plans/world-geography-and-ancient-civilizations-ii/items.csv:1128, s07-P86-79. Now: "A buoy lies on meridian 22° E and parallel 8° N. Give latitude first, then longitude." Key "8° N, 22° E."
   - Why: that point is on land in the Central African Republic, about 160 km north of Bria (6.5° N, 22.0° E). A student who checks a globe finds the page has treated part of Africa as sea. The course teaches students to check.
   - Fix: change E to W, which puts the buoy in the open Atlantic west of Africa. No length changes.
   - Stem: "A buoy lies on meridian 22° W and parallel 8° N. Give latitude first, then longitude."
   - Answer: "8° N, 22° W." Steps: "Unscored. Needed for has it: 8° N, 22° W." Samples: "8° N, 22° W. / 22° N, 8° W."
   - wrongs.csv:1319: "22° N, 8° W."
   - boards-86.md:48, check column: "8° N, 22° W."

Question touched: s07-P86-79 (stem and key). It needs a fresh blind key read.

## Small points, not required

- boards-86.md:15, first practice map. The capital of a made-up country sits at 17° N, 3° W, about 25 km from Timbuktu in Mali (16.8° N, 3.0° W). The sheet says "Made-up maps", so nothing is false. Suggested teacher_note addition: "The grid is real. The first capital is near Timbuktu, Mali. Say so if a student finds it." A move to open ocean would also change s07-P86-18 and its key.
- transfer.md:17, Orin. The grid (25 to 27° S, 33 to 35° E) falls on or just off southern Mozambique by my own reading of a map, not checked against a source. The sheet says "Made up." The same kind of note would do.
- d085.md:42, "why does the world set its clocks there?" Read strictly, the world does not set its clocks in Europe, and s07-E4a2 marks "Greenwich rules national time" as wrong. The question is the frame's own and has been posted since 7.1, and the key rewards correcting it, so I do not call it a fault. If the lead reopens the frame: "why do many of the world's maps and clocks count from there?"
- items.csv, s07-E5 answer. "Delegates could propose, not command everyone’s clocks or represent everyone." A student may well name who was absent, as day 82 teaches. Suggested addition: "Accept peoples under colonial rule, who had no delegates of their own." This touches the key of s07-E5, not its stem.
- d086.md, Words and supports. Partners discuss claims of cultural rank (s07-P86-34, s07-X86u), but the plan for slurs is only on days 82 and 83. Suggested: "Use day 82’s plan if anyone ranks a people or says a slur." The page is long already, so trim elsewhere.

## Days 82 to 84 since the last read

- d082.md, d083.md, d084.md, the case sheets, boards-82.md, work-82.md and work-83.md have not changed. The earlier fixes on delegates, wayfinding and slurs are still there.
- s07-P82-6, answer. It now reads "Neither account tells us what every sailor or every community under colonial rule wanted." That is accurate and keeps the absent peoples in view. Day 82 still teaches that they had no delegates.
- work-84.md, opener.md and the other changed questions bring no sensitivity problem.

## Looked for and not found

- Climate or land as destiny. s07-E3 asks for a limit, and the sheet adds "Consider migration, infrastructure, policy."
- Disputed borders. The Europe map shows coasts only. The political map shows Austria and Hungary only.
- Role play, a student asked to speak for a people, or a question on home, family or money.
- A made-up place used to mock a real people.
- Public display of who missed what. Scores, cues and routes are returned privately.

## Could not settle

Browser checks owed, because the site refused automated access:

- https://www.icpdr.org/danube-basin/danube-river-basin for "About 80 million residents" and the uses of water on sheet R. The repository records it as checked on 2026-12-31.
- https://whc.unesco.org/en/list/119/ for Timbuktu, only if the note above is used.
- https://teara.govt.nz/en/canoe-navigation for a Māori account of wayfinding. Nothing on these days depends on it.

Not checked: the lower Rhine report, the population and climate figures on sheet P, the day 85 clock offsets against their data file, other keys as a blind read, printed copies, and what a Pacific, African or Central European reader would say.

## Applied after the read

- Must fix 1 is in, as written: stem, answer, steps, samples, wrong answer and the check on boards-86.md.
- s07-E5: the key now adds "Peoples under colonial rule had no delegates of their own."
- Day 86 points to day 82's plan for slurs and cruel jokes.
- Left as they are: the map near Timbuktu, Orin's grid and the frame's clock question.
- Owed: a blind key read of s07-P86-79 and s07-E5, and the browser checks above.
