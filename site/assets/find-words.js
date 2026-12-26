/* What a search means, for /search/. A teacher types "times tables" or "3rd grade" and the page looks for the words the
   index really uses. ask(text) -> { wants, grades }: every want must be found; a want is a list of ways to say it, and one
   way is a list of words that must all be there. Checked by scripts/test_search.mjs. */
(function (root) {
  'use strict';
  const split = s => s.toLowerCase().split(/[\s,;()·|]+/).map(w => w.replace(/^[:."“”']+|[:.?!"“”']+$/g, '')).filter(Boolean);

  // Everyday words -> the words the catalog uses. The typed words are always tried too.
  const SAME = [
    ['times tables?|multiplication (?:tables?|facts?)|times facts', 'multiplication', 'multiply'],
    ['multiplying|multiplication', 'multiplication', 'multiply'],
    ['take ?aways?|taking away|minus|subtracting', 'subtraction', 'subtract'],
    ['plus|adding|adding up', 'addition', 'add', 'adding'],
    ['dividing|sharing equally', 'division', 'divide'],
    ['tell(?:ing)? (?:the )?time|clocks?', 'clock', 'telling time', 'tell time', 'time and money'],
    ['coins?|counting money', 'coin', 'money'],
    ['percents?|percentages?', 'percent'],
    ['word problems?|story problems?', 'word problem', 'story problem'],
    ['shapes?', 'shape', 'geometry'],
    ['abcs?|letters? of the alphabet', 'alphabet', 'letter'],
    ['phonics|sounding out|letter sounds?', 'phonics', 'letter sound', 'digraph', 'vowel'],
    ['handwriting|penmanship|cursive', 'handwriting', 'trace and write', 'trace the letter'],
    ['reading comprehension|comprehension', 'comprehension', 'key details', 'reading passage', 'passage questions'],
    ['vocab|vocabulary|flash ?cards?', 'vocabulary', 'word wall'],
    ['parts of speech', 'parts of speech', 'nouns', 'verbs', 'grammar'],
    ['punctuation', 'punctuation', 'commas'],
    ['essays?', 'essay', 'paragraph writing', 'argument writing'],
    ['coding|programming|code', 'code', 'programming', 'program'],
    ['computers?', 'computer'],
    ['pe|p\\.e\\.|gym|phys ed|physical education', 'health and pe'],
    ['esl|ell|english learners?|english language learners?', 'english learners'],
    ['sign language|asl', 'asl', 'sign language', 'fingerspelling'],
    ['sel|social emotional|social and emotional', 'sel', 'social-emotional', 'feelings'],
    ['emotions?|feelings?', 'feeling', 'emotion'],
    ['calm(?:ing)? down|mindfulness', 'calm', 'mindful', 'breathing'],
    ['planets?|solar system|outer space', 'planet', 'solar system', 'space'],
    ['dinosaurs?', 'dinosaur', 'fossil'],
    ['magnets?', 'magnet'],
    ['food (?:chains?|webs?)', 'food web', 'food chain'],
    ['maps?', 'map'],
    ['black history', 'black history', 'civil rights', 'african american'],
    ['native americans?|american indians?|indigenous', 'native american', 'indigenous', 'native'],
    ['government|civics', 'government', 'civics'],
    ['bill of rights|constitution', 'bill of rights', 'constitution'],
    ['money skills|budgeting|budgets?', 'budget', 'personal finance'],
    ['subs?|substitutes?|sub plans?', 'sub day', 'substitute'],
    ['posters?|anchor charts?', 'poster', 'anchor chart'],
    ['printables?', 'worksheet', 'printable'],
    ['games?', 'game', 'puzzle', 'race', 'arcade', 'showdown'],
    ['math|maths|mathematics', 'math'],
    ['ela|language arts', 'english language arts'],
    ['history', 'history'],
  ].map(([say, ...ways]) => [new RegExp('(^| )(?:' + say + ')(?= |$)'), ways.map(split)]);

  const NTH = ['', 'first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth'];
  const NUM = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve'];
  const num = x => /^k/.test(x) ? 0 : /^\d/.test(x) ? parseInt(x, 10) : Math.max(NTH.indexOf(x), NUM.indexOf(x));
  const nth = '(?:1[0-2]|[1-9])(?:st|nd|rd|th)|' + NTH.slice(1).join('|');
  const one = '1[0-2]|[1-9]|k|' + NUM.slice(1).join('|');
  const GRADES = [   // [pattern, first grade, last grade]; the first one found wins
    [new RegExp('(?:^| )grades? (' + one + ')(?: ?(?:-|to|through|and) ?(' + one + '))?(?= |$)'), m => [num(m[1]), num(m[2] || m[1])]],
    [new RegExp('(?:^| )(' + nth + ')(?: |-)?grad(?:e|er|ers|es)(?= |$)'), m => [num(m[1]), num(m[1])]],
    [new RegExp('(?:^| )(k|[1-9]) ?(?:-|to) ?(1[0-2]|[1-9])(?= |$)'), m => [num(m[1]), num(m[2])]],
    [/(?:^| )(?:kindergart(?:en|ener|eners|en\/k)|kinder|kinders)(?= |$)/, () => [0, 0]],
    [/(?:^| )(?:elementary|primary|grade)(?: school)(?= |$)/, () => [0, 5]],
    [/(?:^| )(?:middle school(?:ers?)?|junior high)(?= |$)/, () => [6, 8]],
    [/(?:^| )high school(?:ers?)?(?= |$)/, () => [9, 12]],
  ];
  const SMALL = new Set(('a an the of for to in on and or with my your our about some any kids kid students student class free fun best ' +
    'activity activities lesson lessons resource resources tool tools help learn learning teach teaching practice').split(' '));

  function ask(text) {
    let s = ' ' + String(text).toLowerCase().replace(/[’']s\b/g, 's').replace(/[?!"“”]/g, ' ').replace(/[\s,;]+/g, ' ').trim() + ' ';
    let grades = null;
    for (const [rx, get] of GRADES) {
      const m = rx.exec(s);
      if (m) { grades = get(m); if (grades[0] > grades[1]) grades.reverse(); s = s.replace(rx, ' '); break; }
    }
    s = s.trim();
    const wants = [];
    for (const [rx, ways] of SAME) {
      const m = rx.exec(s);
      if (!m) continue;
      wants.push([split(m[0]), ...ways]);
      s = (s.slice(0, m.index) + ' ' + s.slice(m.index + m[0].length)).trim();
    }
    const rest = split(s), big = rest.filter(w => !SMALL.has(w));
    // small words are dropped unless they are all there is ("practice" alone is a real search)
    (big.length || wants.length || grades ? big : rest).forEach(w => wants.push([[w]]));
    return { wants, grades };
  }

  // A word is found when an indexed word starts with it; a number or a single letter must match whole.
  // "fractions" also finds "fraction".
  const word = (d, t) => /^\d+$|^.$/.test(t) ? d.words.includes(t) : d.words.some(w => w.startsWith(t)) ||
    (/[a-z]{3}s$/.test(t) && !/(ss|us|is)$/.test(t) && d.words.includes(t.slice(0, -1)));
  const found = (d, want) => want.some(way => way.every(t => word(d, t)));
  // 0 to 3: the page whose own title says it comes first
  const rank = (d, wants) => wants.length ? wants.filter(w => w.some(way => way.every(t => d.title.some(x => x.startsWith(t))))).length / wants.length : 0;
  root.CurioFind = { split, ask, word, found, rank };
})(typeof window === 'undefined' ? globalThis : window);
