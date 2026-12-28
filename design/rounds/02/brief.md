# Brief: round 2, build the folded map

Direction: **B, Fold the map** (Evan's choice; rounds/01/directions.md has the words he picked). Seeing how the universes connect comes first. Written by the orchestrator, because the direction was settled in round 1.

## A-02: the folded map is the first thing you see
**On a phone (390x844), with nothing tapped, one screen shows every place where universes touch.**
- All 16 titles that touch another world, on the lines they belong to, with the crossings drawn between them. Read them from the page's own data (`f.to`, `U`, `T`, `tie`), never a second hand-typed list of facts.
- Everything between them is folded into a small count on the line, such as "12 stops". Tapping a fold opens it: the titles inside, each able to open its detail. It can be closed again.
- The universes that touch nothing wait in a yard at the edge: named or counted, reachable, and clearly not connected.
- Today's full map is one tap away, and the fold is one tap back. The control says where it goes.
- It still reads as the same transit map: same line colors, stops, interchange rings, type and dashed crossings. Release order still runs left to right or top to bottom.
- Every stop on it can be named without tapping, and tapped with a thumb (44px).
- Desktop opens on the folded map too, laid out for its width.

## A-03: connections first
- Tapping a dashed crossing rides it to its other end, on the folded map and on the full map. You can see where you landed and get back.
- Opening an interchange shows, on the map itself, which lines it joins.

## A-05: name who crossed (added by Evan mid-round)
- Riding a crossing shows a small card: who made the trip, from which universe, to which. See rounds/01/amplifier.md and its sketch.
- All 17 crossings have one. Names come from the page's own notes or a file in `sources/`. If neither names anyone, the card says which universes and no name.
- The Doomsday crossings use only the public note. Nothing sealed appears.
- The card can be dismissed, doesn't cover either end of the crossing it describes, and is announced to screen readers.

## A-06: less on the phone's first screen (added by Evan after seeing it)
"It is definitely too dense on a phone. I like the changes but very dense." Asked how, he chose **show less**: still one screen, keeping only what shows connections.
- On a phone's fold, at rest: no stop counts on the lines or in the tags, and no small branch rings.
- Universe tags get shorter. Use a name people know, still true to the page's own `k`, and never one that could mean two universes.
- Nothing is lost: tapping a line or its tag lists all its titles, in release order, and opening a title still names its side branches.
- Spend the freed space on calm, not on more things: title names at 15px or more, tags at 13px or more, clear air around each stop, and no name touching a line, tag or another name. The top right corner is the worst spot today.
- All 16 titles and 17 crossings stay in view at 390x844. If that and calm can't both hold, let it scroll a little instead of shrinking type.
- Desktop has the room, so it keeps its counts and branches.
- This replaces the parts of A-02 about counts, for phones only.

## A-04: small fixes accepted with B
- Search finds "spiderman", "spider man" and "xmen", and still finds everything it did before.
- Search results with the same name can be told apart in words, not only by a dot's color.
- Labels that fade when a stop or line is open: either readable (4.5:1) or gone. These are the 5 faults in `../01/gate.md`.
- Phone controls are at least 44px: Films, Series, Specials, and the hero tracker's three buttons.

## What must keep working
- Links to a stop or universe (`#loki`), search, heroes, the seen list and its code, year replay, the Films/Series/Specials filter, dark mode, reduced motion, keyboard use and visible focus. Someone opening a link to a stop lands on that stop.
- The Doomsday ending stays sealed until asked for, on the fold too. Nothing on the fold may give it away.
- The full map looks and behaves as it does today, apart from A-03 and A-04.
- One file, no build step, no dependency, nothing sent anywhere. Titles, universes, Earth numbers and notes are unchanged.

## Conflicts and calls
- Filters, year replay and hero tracking were made for the full map. If one can't work well on the fold, using it may take you to the full map. It must not break, or do nothing.
- "Fits on one phone screen" beats decoration, and readable names beat fitting. If all three can't hold, say so in `maker.md`. Don't shrink the type below 12px.

## Not in this round
The routes from direction A. The case study.

## How we'll know
- The gate passes with nothing waived.
- The four phone tasks (what universe, what next, where they touch, follow a hero) are run on the old page and the new one, and compared.
