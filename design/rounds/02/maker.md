# Maker, round 2

Built direction B, Fold the map. This loop's changes aren't committed. The last section, Fix loop 3, is the current state. Fix loop 2 and A-06 explains the phone layout.

Files: `index.html`, `design/serve.py`, `design/harness.json`.
Gate: PASS, id 919bbcb10f, after fix loop 3. 0 fail, 0 unchecked, 54 look, 0 warn, 0 waived. Fix loop 2 passed as 3d0d84886f, fix loop 1 passed as d13cdc43f0, the first build as 7274ccf674.

## Changes

**A-02, the folded map opens first.**
- All 16 titles that touch another universe sit on their own lines, named, with the 17 crossings between them. At 390 by 844 it all fits on one screen.
- On desktop, titles in between fold into a count, such as "10 stops". Tap one for the list, tap a title for its detail, tap the count again to close it. A line's name tag opens that line's first fold. Phones have no counts: a line or its tag lists all its titles (A-06).
- "59 universes not linked on this map" is a bar under the map, drawn as parked trains. It opens a list, and each one opens on the full map.
- "Full map" in the header goes there, and the same button then says "Fold map". What you had open stays open.
- Titles, universes, joins, counts and side branches are read from the page's data. The list of 17 crossings was already in the page. I moved it into one list, `C`, that both maps draw from.
- Desktop opens folded too, left to right. Phones and windows under 1180px wide run top to bottom.

**A-03, ride a crossing.**
- Tap a dashed line on either map and a dot runs to the other end, which is then ringed. Tapping near one end takes you to the other. "Ride back" returns you.
- With reduced motion it jumps.
- Opening an interchange keeps its lines and crossings lit. On the full map each line it joins also gets a coloured name tag beside the pin.

**A-04, search and touch.**
- Search finds "spiderman", "spider man" and "xmen". For 20 searches I compared with the old page, every old result is still there.
- Each title result shows its universe under its name, so two called Spider-Man read differently.
- Faded labels are now hidden, not faint.
- Films, Series and Specials, and the hero tracker's three buttons, are 44px.

**A-05, who crossed.**
- Riding a crossing shows a card with who, from where and to where. It closes with its button or Escape and is announced to screen readers.
- I rode all 17 both ways, on both maps, at six window sizes. The card never covered either end.
- The label changes with what the note supports. Only eight say "Who crossed".

| Crossing | Card | Where it comes from |
|---|---|---|
| Tobey Maguire's Spider-Man, No Way Home | Who crossed: Peter, Green Goblin, Doc Ock and Sandman. Earth-96283 to Earth-616 | Universe note: "Its Peter, Green Goblin, Doc Ock and Sandman all reach the MCU in No Way Home." |
| Andrew Garfield's Spider-Man, No Way Home | Who crossed: Peter, the Lizard and Electro. Earth-120703 to Earth-616 | Universe note: "Its Peter, the Lizard and Electro all reach the MCU in No Way Home." |
| Sony's Venom universe, No Way Home | Who crossed: Eddie Brock. Earth-688 to Earth-616 | Let There Be Carnage: "Its credits scene drops Eddie Brock into Earth-616." |
| Main MCU, Morbius | Who crossed: The Vulture. Earth-616 to Earth-688 | Morbius: "The Vulture from Homecoming is transported here in the credits." |
| Main MCU, The Last Dance | Who crossed: Eddie Brock, on his way home. Earth-616 to Earth-688 | The Last Dance: "Opens in Earth-616, then sends Eddie home." |
| Sony's Venom universe, Across the Spider-Verse | Who's seen: Mrs. Chen. From Earth-688, in Across the Spider-Verse | `sources/crossings-wikipedia.md` |
| 2005 Fantastic Four, Deadpool & Wolverine | Who crossed: Johnny Storm. Earth-121698 to The Void | The Void: "Johnny Storm, Elektra, Blade and a Gambit are all stranded here." |
| Daredevil and Elektra, Deadpool & Wolverine | Who crossed: Elektra. Earth-701306 to The Void | The Void, same note. Universe note: "She survives in the Void" |
| Wesley Snipes' Blade, Deadpool & Wolverine | Who crossed: Blade. Earth-26320 to The Void | The Void, same note. Universe note: "Blade returns in the Void." |
| Main MCU, Deadpool & Wolverine | Who visited: Wade. Earth-10005 to Earth-616 | Deadpool & Wolverine: "Wade is recruited by the TVA, visits Earth-616" |
| First Steps Fantastic Four, Thunderbolts* | What arrived: A Fantastic Four ship. Earth-828 to Earth-616 | Thunderbolts*: "In the credits scene, a Fantastic Four ship arrives from Earth-828." |
| The 1967 cartoon, Into the Spider-Verse | Who visited: Miguel O'Hara. In Earth-67, at the end of Into the Spider-Verse | 1967 cartoon: "Miguel O'Hara drops in on it at the end of Into the Spider-Verse." |
| The Spectacular Spider-Man, Across the Spider-Verse | Who's seen: The Spectacular Spider-Man. From Earth-26496, in Across the Spider-Verse | Spectacular: "He turns up in Across the Spider-Verse." |
| Spider-Man Unlimited, Across the Spider-Verse | Who's seen: The Spider-Man from Spider-Man Unlimited. From Earth-751263, in Across the Spider-Verse | Unlimited: "This Spider-Man also appears in Across the Spider-Verse." |
| What If...?, Marvel Zombies | Same world: The zombie world from What If...? carries on in its own series. Earth-89521 | `sources/crossings-wikipedia.md` and the Marvel Zombies universe note |
| X-Men, Doomsday | Who meets: The X-Men and the Avengers. Earth-10005 and Earth-616 | Doomsday's public note: "The Avengers, the X-Men and the Fantastic Four meet as three universes come together." |
| First Steps Fantastic Four, Doomsday | Who meets: The Fantastic Four and the Avengers. Earth-828 and Earth-616 | Doomsday, same public note |

The main MCU to Deadpool & Wolverine line is drawn from the MCU, but the note says Wade visits it. The card follows the note. The 1967 card has no "from", because the note doesn't say where Miguel came from.

**States added:** `full`, `full-stop`, `full-dark`, `fold-open`, `fold-open-dark`, `yard`, `ride`, `ride-dark`, `ride-full`, `ride-end`, at both sizes. The fold is not in `pan`. The panel and card take their own space, so nothing sits over the map.

## Tested
- With touch at 360, 375, 390 and 430 wide: every fold opens and closes, crossings ride both ways, full map and back, the yard, heroes, year replay. Every one of the 16 stops was opened too. I ran it with reduced motion on (light) and off (dark).
- `#loki` and six other links, on phone and desktop.
- Each of Films, Series and Specials turned off. This found a real bug: riding to the full map with an end of the crossing filtered out broke the page. It now turns the filter back on.
- Seen marks and counts on the fold. Keyboard only, with focus returning where it was.
- Doomsday stays sealed on the fold, on both its cards and in its detail until asked, and seals again.
- No label crosses a line or another label on the fold at 12 window sizes, from 360 to 1920 wide.
- This was a browser emulating touch, not a real phone.

## What doesn't fully meet the brief
- **Shorter windows scroll.** One screen holds at 390 by 844. A real phone's browser bars take some of that height, so it will often scroll. It scrolls 96px at 360 by 740 and 169px at 375 by 667. Laptops scroll too: 44px at 1366 by 768, 92px at 1280 by 720. Fitting would mean type below 12px or stops too close to tap.
- **Side branches aren't named on the phone fold at rest.** They're named when you open the title.
- **Order.** Each line runs in release order. Across lines it's only roughly by date. What If...? and Marvel Zombies sit in a corner on their own.
- **Positions are placed by hand.** The facts come from the data, but a new crossing title needs a spot in both layouts.
- **Years and filters are only on the full map.** The fold always shows all 16 titles, even with a filter on. Tracking a hero takes you to the full map.
- **One join has no dashed line.** The data says Across the Spider-Verse also touches Earth-616, but the page never drew a crossing for it. I kept to the 17. Its ring shows the colour.
- **Full map changes beyond A-03 and A-04.** The header gained a subtitle and the map button, the guide has new entries, and a ridden crossing is drawn thicker.

## Fix loop 1

1. **The yard's claim.** The bar and the panel title now say "59 universes not linked on this map". The panel says "None of these connects to another line on this map." I found the same overclaim in five more places and reworded them: the guide's fold entry ("titles that stay in their own universe"), the guide's "showing only where universes touch", each fold's "all in Earth-616", and the screen-reader names of the fold and its button. I hadn't changed the page description, and it makes no such claim.
2. **Loki's rings.** Now 3. The count skipped the Void for every title, when it should only skip it for Deadpool & Wolverine, where the Void is drawn as its own stop. I checked all 16 titles against the data at nine sizes that show rings, and the rest were right. Desktop shows no rings, but had the same slip: opening Loki lit only the TVA. It now lights 2012 and the Void too.
3. **The two red crossings.** They now meet the MCU line at different heights, 24px apart at 390 by 844, with The Last Dance above Deadpool & Wolverine. No other pair lines up across a line this way.
4. **The "1 stop" pill.** It's now 21px below Miles Morales' tag, not touching it, and Sony's grey line starts above it, so it sits on its own line. No other pill touches another line's tag.
5. **The open title's universe.** On the fold, the panel's header now names it under the date, such as "Earth-688, Sony's Venom universe". It shows for every title, the four named and the folded ones, on phones and rotated phones. Larger windows already show it under "Set in".
6. **Sideways swipe.** The fold no longer moves. I checked a real swipe at 360, 390, 430 and 844 by 390, and that nothing opened or ridden brings it back on a phone.
7. **Loose lines.** The Spectacular Spider-Man's and Blade's lines now start from their tags at every width. The 2005 Fantastic Four's was 3px loose, and is fixed too. I checked both ends of all 17 crossings at 14 sizes, 360 to 2560 wide.
8. **Ride back by keyboard.** Riding with Enter or Space moves focus to "Ride back". Tab and Shift+Tab leave the card, and closing it returns to the crossing. The full map does the same. Touch and mouse don't move focus.

To make room for 3 and 4, some stops on the phone fold moved by up to 20px. With Let There Be Carnage open, "No Way Home" drops slightly so the ring doesn't cover it.

`design/serve.py`: the ride states now clear focus, so the renders show what a tap shows, not a keyboard focus ring.

**Rerun:** touch at 360, 390, 430 and 844 by 390, all 17 crossings tapped by finger both ways, keyboard, links, filters, search, seen marks, the Doomsday seal, and the check for labels crossing lines. All pass. Still an emulator, not a real phone.

**Not fully fixed, or worth knowing**
- On desktop at rest, Loki still shows one side branch. 2012 is drawn at Endgame and the Void at Deadpool & Wolverine, as on the full map. They light up when Loki opens.
- The extra header line takes about 23px from the panel on phones.

## Suggestions
- Try it on a real phone, with the browser bars showing.
- Decide whether Across the Spider-Verse and Earth-616 should get an eighteenth crossing. It would need a source.

## Fix loop 2 and A-06

### A-06, show less on a phone
I drew the phone fold again from an empty canvas. It isn't the old layout with parts removed.

- **New shape.** Main MCU starts top left, steps in to No Way Home, runs down the middle, then steps right to Thunderbolts* and Doomsday. Miles Morales has the top right to himself with his three feeder lines. Sony's Venom carries on below him. The X-Men lines turn the corner to Deadpool & Wolverine, with the Void straight below and its three lines fanning in. What If...? and Marvel Zombies have the last row.
- **Gone at rest:** all stop counts, on the lines and in the tags, and all small branch rings.
- **Tags** are short, and one or two lines. The full name is still in the panel and for screen readers.
- **Every line and every tag** lists all of its titles, in release order, with the list first. Tap the tag again to close it. That includes Miles Morales, whose tag used to be 34px tall and is now 44.
- **Opening a title** still names its side branches.
- **All 16 titles and 17 crossings fit at 390 by 844**, with no scroll.

| On the first screen at 390 by 844 | Before | After |
|---|---|---|
| Stops, with the Void | 17 | 17 |
| Title names | 16 | 16 |
| Universe tags | 14 | 14 |
| Counts inside tags | 13 | 0 |
| Count pills | 8 | 0 |
| Small branch rings | 18 | 0 |
| Crossings | 17 | 17 |
| Solid lines | 6 | 6 |
| **Total** | **109** | **70** |
| Words | 126 | 67 |

Smallest type on the phone fold: title names 15px (were 13, and 12 on narrow phones), tags and the Void 13px (were 12). The closest any name sits to another line, ring or tag is 6.5px at 390, where No Way Home clears the dashed line above it.

| Tag | The page's own name |
|---|---|
| Main MCU | The main MCU |
| Miles Morales | Miles Morales' Spider-Verse |
| 1967 Spider-Man | The 1967 Spider-Man cartoon. "1967 cartoon" would also fit the 1967 Fantastic Four |
| Spectacular | The Spectacular Spider-Man |
| Unlimited | Spider-Man Unlimited |
| Tobey Maguire | Tobey Maguire's Spider-Man |
| Andrew Garfield | Andrew Garfield's Spider-Man |
| Sony's Venom | Sony's Venom universe |
| Original X-Men | X-Men, original run |
| Rewritten X-Men | X-Men, after the 1973 rewrite |
| Snipes' Blade | Wesley Snipes' Blade |
| Daredevil & Elektra | Daredevil and Elektra |
| 2005 Fantastic Four | 2005 Fantastic Four |
| First Steps | First Steps Fantastic Four |

Tablets and rotated phones use this layout too. Desktop keeps its counts and branches.

### Fixes
1. **Must fix, wrong crossings lit.** An open universe now lights only crossings that leave it or reach one of its own titles. The main MCU no longer lights Sony's crossing to Across the Spider-Verse.
2. **Branch names off the screen.** They stay inside the screen or beside the panel at every size tested. Beside a panel, the tablet map narrows to fit, so nothing hides under it.
3. **Doomsday on the full map.** Its line names moved to the left of the stop, clear of the spoiler card and its button.
4. **Desktop panel hiding joins.** The map now slides so the open title, its name and everything it joins stay in view. A lit line's name holds at the edge if its own place slides off.
5. **The "16 titles" claim.** The header says "16 titles that link universes on this map", or "here" on phones, where the full line doesn't fit. The guide says "only the 16 titles that link universes on it". The guide no longer describes branch rings, and describes folds only on desktop. The page descriptions make no such claim, so I left them.
6. **Unnamed crossings on the full map.** The 1967 cartoon, The Spectacular Spider-Man and Spider-Man Unlimited are now named when their title is open. The camera also moves enough to keep all these names clear of the panel.

Two small desktop moves, for collisions I found on the way: Days of Future Past moved right, off its line's tag, and The Marvels' branch moved down, off another name. Both showed at 1180 wide.

`design/serve.py`: `fold-open` opens a fold on desktop and the Main MCU tag on a phone, since phones have no folds.

### Tested
- All 16 titles and all 16 universes opened on the fold at 13 sizes: 360 by 740 and 640, 375 by 667, 390 by 844 and 664, 430 by 932, 844 by 390, 820 by 1180, and five from 1100 to 1920 wide. Exactly the right crossings lit every time, nothing overlapped, and the list order was right.
- All 16 titles opened on the full map at six sizes. No name touches the spoiler card, the panel, another name or the edge.
- Again from before: touch at 360, 390, 430 and rotated, all 17 crossings ridden both ways on both maps, line ends, no sideways slide, keyboard, focus return, links, filters, search, seen marks and the Doomsday seal. All pass.
- This is still a browser emulating touch, not a real phone.

### Not fully met
- **At 360 by 640, two titles leave a lit line's name out of view.** Miles Morales' for Across the Spider-Verse, and Rewritten X-Men for Doomsday. The panel leaves too little map. The panel itself names both.
- **It scrolls more on short phones.** I chose that over smaller type: 96px at 360 by 740, 169px at 375 by 667, and 172px at 390 by 664.
- **Two joins drawn elsewhere.** On desktop, Into the Spider-Verse also visits Earth-65, which is drawn at Across the Spider-Verse and can sit off screen. On phones, Loki also lights the Void disc further down, but names it beside the stop.
- **No seen progress on the phone fold at rest.** It went with the counts. A line's list shows how many you've seen, and seen stops still have a tick.

## Fix loop 3

From verifier-3.md. Only `index.html` changed.

### Must fix
**Every landing is marked.** The Void now gets the same ring as every other stop, after a ride and when you tap it. All 17 crossings, both ways, on both maps, show exactly one mark, at the end you landed on.

### Small stuff
1. **The far stop lights.** Opening a universe lights and names the stop at the other end of each of its crossings.
   - The panels for the 1967 cartoon, Spectacular and Unlimited now name the Spider-Verse film they link to, under "Also touched by".
   - Same mistake elsewhere: Into and Across the Spider-Verse didn't name those three universes. They now do, under "Also linked on this map". Titles inside a count, such as Elektra, lit their crossing but not the Void. The full map also faded far stops. All fixed.
2. **Grey ring pieces.** A world with no line of its own is now a thin piece in `ink`, not a thick grey one.
   - Why `ink`: it is the strongest contrast in tokens.json in both light and dark, and no universe uses it. `grey`, `plain` and `line` were too faint, or too close to Sony's grey in dark mode. The thinner piece means color isn't the only difference.
   - Sony's pieces stay thick and grey. So does the Void's piece on Deadpool & Wolverine, because a grey line really does join them.
   - The branch tags on phones, and the branches on the desktop fold, are `ink` too, so they match their ring pieces.
   - The guide has one new row that explains a thin piece. Nothing was added to the first screen.
3. **Desktop panel hiding the far end.** The map now slides for universes as it already did for titles. Blade, Daredevil and Elektra, and the 2005 Fantastic Four keep the Void and Deadpool & Wolverine in view, with names, at 1280, 1440 and 1920.
4. **The notes.**
   - The Last Dance and its red dash moved down 12px, so the two dashes no longer meet at one height.
   - Sony's line moved left, so Let There Be Carnage's name is clear of the edge with its stop open. Other names and tags near the right edge moved in a few pixels too.
   - Days of Future Past and Spider-Man Unlimited no longer touch their neighbours at 1280 by 720. A new check of every name and tag against every line found more at 1180 wide, such as Tobey Maguire's tag on the 1967 crossing. Those moved too.
   - A direct link to What If...? or Marvel Zombies scrolls to its stop and marks it.

**Page description.** `claude:search` now says the page opens on the titles that link universes, and that a full map adds the rest.

### Tested
- Every universe, side branch and title that sits on the folded lines, opened at 390 by 844, 360 by 740, 1280 by 720 and 1440 by 900, and at six more sizes from 390 by 664 to 1920 wide. Right crossings lit, both ends lit and named, nothing at the edge.
- All 73 universes and 208 titles opened on the full map at the first four sizes: no faded far stop. All 73 universe panels name every title that touches them.
- All 299 direct links at the first four sizes. Each opens with its stop or line in view.
- 408 rides, plus the earlier touch, filter, keyboard, search, seen and seal checks. All pass, except the 360 by 640 case below.
- The first screen still has 70 items and no scroll at 390 by 844.
- I looked at every render, light and dark. It is still a browser emulating touch, not a real phone.

### Not fully met
- **The main MCU can't show all its far stops at once.** It has nine crossings that run the width of the map. All of them light, but on phones and desktop some sit under or past the panel, and you scroll to them. On an 820 by 1180 tablet they all fit.
- **Short phones have the same limit in a few cases.** At 360 by 740, 390 by 664 and rotated, Sony's Venom leaves The Last Dance at least partly out of view, and Spider-Man: Homecoming does the same to Morbius. Rewritten X-Men does it to Doomsday at 390 by 664, rotated, and on a 1180 by 760 desktop window.
- **At 360 by 640, two titles still leave a lit line's name out of view,** as in fix loop 2. The panel names both.
- **Grey stays on the full map and in panel lists.** Branches there are drawn and named, so I left them alone.
