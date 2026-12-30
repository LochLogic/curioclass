---
piece: blank
course: computer-science-grade-4
unit: 3.1
version: draft 2, not yet taught
credit: ours
---
# Tile count

Work code __________    Invented for practice.

Tile shape: most common

<svg xmlns="http://www.w3.org/2000/svg" width="600" height="139" viewBox="0 0 600 139" role="img" aria-label="Mixed tiles, then round and square piles with two and six strokes. Table shows Round 2 and Square blank."><g stroke="#183847" stroke-width="2" fill="white"><circle cx="15" cy="27" r="7"/><rect x="33" y="20" width="14" height="14" fill="white"/><circle cx="65" cy="27" r="7"/><rect x="83" y="20" width="14" height="14" fill="white"/><rect x="108" y="20" width="14" height="14" fill="white"/><rect x="8" y="56" width="14" height="14" fill="white"/><rect x="33" y="56" width="14" height="14" fill="white"/><rect x="58" y="56" width="14" height="14" fill="white"/><path d="M134 60h30l-8 -7M164 60l-8 7M454 60h27l-8 -7M503 60l-8 7" fill="none"/><circle cx="182" cy="23" r="7"/><circle cx="206" cy="23" r="7"/><path d="M380 12v20" fill="none"/><path d="M388 12v20" fill="none"/><rect x="486" y="6" width="110" height="35" fill="white"/><text x="490" y="30" font-size="19" font-family="sans-serif" stroke="none" fill="#183847">Round</text><text x="578" y="30" font-size="19" font-family="sans-serif" stroke="none" fill="#183847">2</text><rect x="175" y="59" width="14" height="14" fill="white"/><rect x="199" y="59" width="14" height="14" fill="white"/><rect x="223" y="59" width="14" height="14" fill="white"/><rect x="247" y="59" width="14" height="14" fill="white"/><rect x="271" y="59" width="14" height="14" fill="white"/><rect x="295" y="59" width="14" height="14" fill="white"/><path d="M380 55v20" fill="none"/><path d="M388 55v20" fill="none"/><path d="M396 55v20" fill="none"/><path d="M404 55v20" fill="none"/><path d="M376 74l32 -18" fill="none"/><path d="M428 55v20" fill="none"/><rect x="486" y="49" width="110" height="35" fill="white"/><text x="490" y="73" font-size="19" font-family="sans-serif" stroke="none" fill="#183847">Square</text><text x="578" y="73" font-size="19" font-family="sans-serif" stroke="none" fill="#183847"></text></g></svg>



<svg xmlns="http://www.w3.org/2000/svg" width="600" height="212" viewBox="0 0 600 212" role="img" aria-label="Blank square grid with label space."><g stroke="#183847" stroke-width="2" fill="white"><path d="M65 4v170" fill="none"/><path d="M82 4v170" fill="none"/><path d="M99 4v170" fill="none"/><path d="M116 4v170" fill="none"/><path d="M133 4v170" fill="none"/><path d="M150 4v170" fill="none"/><path d="M167 4v170" fill="none"/><path d="M184 4v170" fill="none"/><path d="M201 4v170" fill="none"/><path d="M218 4v170" fill="none"/><path d="M235 4v170" fill="none"/><path d="M252 4v170" fill="none"/><path d="M269 4v170" fill="none"/><path d="M286 4v170" fill="none"/><path d="M303 4v170" fill="none"/><path d="M320 4v170" fill="none"/><path d="M337 4v170" fill="none"/><path d="M354 4v170" fill="none"/><path d="M371 4v170" fill="none"/><path d="M388 4v170" fill="none"/><path d="M405 4v170" fill="none"/><path d="M65 4h340" fill="none"/><path d="M65 21h340" fill="none"/><path d="M65 38h340" fill="none"/><path d="M65 55h340" fill="none"/><path d="M65 72h340" fill="none"/><path d="M65 89h340" fill="none"/><path d="M65 106h340" fill="none"/><path d="M65 123h340" fill="none"/><path d="M65 140h340" fill="none"/><path d="M65 157h340" fill="none"/><path d="M65 174h340" fill="none"/></g></svg>

Question ______________________________________

How the counts reached the table ______________________________________

 ______________________________________

Chart finding ______________________________________

## Tile count for words only

Work code __________    Invented for practice.

Tile shape: most common

<svg xmlns="http://www.w3.org/2000/svg" width="600" height="139" viewBox="0 0 600 139" role="img" aria-label="Mixed tiles, then round and square piles with two and six strokes. Table shows Round 2 and Square blank."><g stroke="#183847" stroke-width="2" fill="white"><circle cx="15" cy="27" r="7"/><rect x="33" y="20" width="14" height="14" fill="white"/><circle cx="65" cy="27" r="7"/><rect x="83" y="20" width="14" height="14" fill="white"/><rect x="108" y="20" width="14" height="14" fill="white"/><rect x="8" y="56" width="14" height="14" fill="white"/><rect x="33" y="56" width="14" height="14" fill="white"/><rect x="58" y="56" width="14" height="14" fill="white"/><path d="M134 60h30l-8 -7M164 60l-8 7M454 60h27l-8 -7M503 60l-8 7" fill="none"/><circle cx="182" cy="23" r="7"/><circle cx="206" cy="23" r="7"/><path d="M380 12v20" fill="none"/><path d="M388 12v20" fill="none"/><rect x="486" y="6" width="110" height="35" fill="white"/><text x="490" y="30" font-size="19" font-family="sans-serif" stroke="none" fill="#183847">Round</text><text x="578" y="30" font-size="19" font-family="sans-serif" stroke="none" fill="#183847">2</text><rect x="175" y="59" width="14" height="14" fill="white"/><rect x="199" y="59" width="14" height="14" fill="white"/><rect x="223" y="59" width="14" height="14" fill="white"/><rect x="247" y="59" width="14" height="14" fill="white"/><rect x="271" y="59" width="14" height="14" fill="white"/><rect x="295" y="59" width="14" height="14" fill="white"/><path d="M380 55v20" fill="none"/><path d="M388 55v20" fill="none"/><path d="M396 55v20" fill="none"/><path d="M404 55v20" fill="none"/><path d="M376 74l32 -18" fill="none"/><path d="M428 55v20" fill="none"/><rect x="486" y="49" width="110" height="35" fill="white"/><text x="490" y="73" font-size="19" font-family="sans-serif" stroke="none" fill="#183847">Square</text><text x="578" y="73" font-size="19" font-family="sans-serif" stroke="none" fill="#183847"></text></g></svg>

<svg xmlns="http://www.w3.org/2000/svg" width="600" height="150" viewBox="0 0 600 150" role="img" aria-label="Tile shape by number of tiles. Scale from zero to six by ones. Round reaches two and Square reaches six."><g font-family="sans-serif" font-size="18" fill="#183847"><text x="12" y="20">Tile shape</text><text x="250" y="20">Number of tiles</text><text x="12" y="59">Round</text><text x="12" y="100">Square</text><path d="M120 31v84" stroke="#183847" stroke-width="1.5"/><text x="115" y="138">0</text><path d="M190 31v84" stroke="#183847" stroke-width="1.5"/><text x="185" y="138">1</text><path d="M260 31v84" stroke="#183847" stroke-width="1.5"/><text x="255" y="138">2</text><path d="M330 31v84" stroke="#183847" stroke-width="1.5"/><text x="325" y="138">3</text><path d="M400 31v84" stroke="#183847" stroke-width="1.5"/><text x="395" y="138">4</text><path d="M470 31v84" stroke="#183847" stroke-width="1.5"/><text x="465" y="138">5</text><path d="M540 31v84" stroke="#183847" stroke-width="1.5"/><text x="535" y="138">6</text><rect x="120" y="38" width="140" height="28" stroke="#183847" stroke-width="2" fill="#94bac3"/><rect x="120" y="80" width="420" height="28" stroke="#183847" stroke-width="2" fill="#94bac3"/></g></svg>

Question ______________________________________

How the counts reached the table ______________________________________

 ______________________________________

Chart finding ______________________________________
