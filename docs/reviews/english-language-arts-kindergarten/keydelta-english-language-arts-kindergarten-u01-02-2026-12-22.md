STATUS: PASS
RIPPLE: none
Nodes read: day:english-language-arts-kindergarten:3, day:english-language-arts-kindergarten:11, day:english-language-arts-kindergarten:15, day:english-language-arts-kindergarten:20, day:english-language-arts-kindergarten:23, day:english-language-arts-kindergarten:25, day:english-language-arts-kindergarten:26, day:english-language-arts-kindergarten:28, day:english-language-arts-kindergarten:29, day:english-language-arts-kindergarten:30, day:english-language-arts-kindergarten:31, day:english-language-arts-kindergarten:32, day:english-language-arts-kindergarten:33, day:english-language-arts-kindergarten:38, day:english-language-arts-kindergarten:39, day:english-language-arts-kindergarten:41, day:english-language-arts-kindergarten:44, day:english-language-arts-kindergarten:45, day:english-language-arts-kindergarten:46, day:english-language-arts-kindergarten:47, day:english-language-arts-kindergarten:48, day:english-language-arts-kindergarten:51, day:english-language-arts-kindergarten:54, day:english-language-arts-kindergarten:55, day:english-language-arts-kindergarten:57, day:english-language-arts-kindergarten:59, day:english-language-arts-kindergarten:61, day:english-language-arts-kindergarten:64, day:english-language-arts-kindergarten:65, day:english-language-arts-kindergarten:66, day:english-language-arts-kindergarten:68, day:english-language-arts-kindergarten:69, day:english-language-arts-kindergarten:70, day:english-language-arts-kindergarten:71, day:english-language-arts-kindergarten:72, day:english-language-arts-kindergarten:73, day:english-language-arts-kindergarten:75, day:english-language-arts-kindergarten:76, day:english-language-arts-kindergarten:77, day:english-language-arts-kindergarten:78, day:english-language-arts-kindergarten:79, section:english-language-arts-kindergarten:1.1, section:english-language-arts-kindergarten:1.3, section:english-language-arts-kindergarten:1.4, section:english-language-arts-kindergarten:1.5, section:english-language-arts-kindergarten:1.6, section:english-language-arts-kindergarten:1.7, section:english-language-arts-kindergarten:2.1, section:english-language-arts-kindergarten:2.2, section:english-language-arts-kindergarten:2.3, section:english-language-arts-kindergarten:2.4, section:english-language-arts-kindergarten:2.5, section:english-language-arts-kindergarten:2.6, section:english-language-arts-kindergarten:2.7, section:english-language-arts-kindergarten:2.8, section:english-language-arts-kindergarten:2.9, section:english-language-arts-kindergarten:2.10, unit:english-language-arts-kindergarten:1, unit:english-language-arts-kindergarten:2

No FIRM. I read every changed line of the diff, the item rows behind them, and the page lines around them. The changed questions match their rows, cards, day pages and plans, and no answer is given away. The minutes still fit: the day 28 battery turn is 90 + 10 + 12 + 18 + 24 + 12 + 24 + 24 + 11 = 225 seconds, and eight turns are 30 minutes. No em dash in the course's unit 1 and 2 pages or plans.

## Findings

| Place | Grade | What | Exact fix |
|---|---|---|---|
| errors.csv, unit 2, letter N, `example` | SOFT, for the lead | The example is still "Em" for the first sound of map. That is now AY, whose row has the same example, so one answer sits under two letters. | Change the N example to: "/t/" for the first sound of "sit", beside the sound /s/ |
| errors.csv, unit 2, letter U, `example` | SOFT, for the lead | U is a sound given when the name is asked. The example is a name given when the sound is asked, which is AY. | Change the U example to: Says "/v/" when asked for the letter's name, beside "vee" |
| u02-9.md, repair table (and u02-10.md) | SOFT, for the lead | There are rows for N to W, but none for AY. The repair is in s02.md field 6 and in the day 71 to 73 warm-ups, so nothing is stuck. | Add to u02-9.md after N: AY, Day 71, "ess" beside /s/ first in sun, Say the name, then isolate the sound. |
| d073.md, class exit and home exit | SOFT | The tag for s02-X73a (pictures) prints before s02-X73b (words), though the words come first. The text beside the tags gives the right order. | Swap the two tags in both places |
| d028.md, battery paragraph | SOFT | "drawing, tracing, oral games, familiar print every eight minutes" lost its "and". | "drawing, tracing, oral games and familiar print every eight minutes" |
| u02-6.md, E55 and E57 | SOFT | The quoted prompts paraphrase the item rows ("Tell what happened in a sentence with a detail."; "Put the four pictures from these pages in order."). The day pages and cards use the rows' words. | Copy the stems of s02-X55b and s02-X57v2 |

## The new letter AY

AY means one thing everywhere it stands: a letter name given when a sound was asked. It is in s02.md (P1 row, field 6, response groups), u02-9.md, u02-10.md, days 70 to 73, 75 and 76, and wrongs.csv for s02-P1a. U is still the reverse. Days 70 to 73 and 75 left AY out of some of their own lists, and days 71 to 73 still sent letter names to the N notes. I fixed those (below). What is left is the two CSV examples and the repair table row above.

## Small slips fixed

1. u02-1/cards-exits-35-38.md, key, day 38: added "or the goat sitting then lying down", as the item row accepts.
2. u02-1.md, E38: the quoted question was "How did the weather change?", though the key accepts the goat's change. It is now the item's own question, "Tell me what changed between the two pictures."
3. d070, d071, d072, d073 and u02-9.md (four places): "Keep N, O, P, Q, R, S, T and AY separate for days 77 and 78."
4. d071, d072, d073 and u02-9.md (three places): "Use the last sound notes for N and AY."
5. d071 and u02-9.md: a missing space after "letter name."
6. d075, fifth six: added "a letter name for a sound (error AY)" to the signs.

No CSV was changed. s01-B5 was left alone, as asked.

## Not checked

- How drawn pictures look. For card 3 I saw only that one arrow's transform changed.
- Days 77 to 79 and their check cards: the diff adds only a filing mark there, so I read just the lines on sounds and names.
- Days 29 and 30: only their use of the battery and book-kind cards.
- The gate was not run, since the brief forbids it. It should be run after these page fixes.
