VERDICT: FAIL
GATE: d13cdc43f0

The first check's two must-fixes are fixed, and the fold still answers "where do universes touch" with no taps. One new must-fix: opening a universe on the folded map lights crossings that belong to other universes. The old page and the new full map both get this right.

Judged by opening the renders (phone ones as contact sheets), then running both pages in Chromium with touch emulation, not on a real phone. My own findings were written down before I opened verifier-1.md. A-06 ("too dense on a phone") was added to the ledger while I was working. It isn't in this gate, and I didn't judge it.

## Asks

| ID | Answered | Evidence |
|---|---|---|
| A-02 | Yes | home@390x844 and home@1440x900: 16 of 16 interchanges, 17 crossings, 21 folds, no scrolling. Full map and back are one tap each, and the button says where it goes. |
| A-03 | Partly | ride, ride-full, ride-end, full-stop: all 17 crossings ride both ways on both maps. On the fold, each open title lights only its own crossings. An open universe doesn't (must fix). Some joined lines are cut off or unnamed (should fix 1, 3, 5). |
| A-04 | Yes | search, stop, full, tracking. 487 queries on both pages: none lost a result. "spiderman" 0 to 111, "spider man" 0 to 111, "xmen" 0 to 27. No two title matches read the same in 10 searches. Hero buttons are now at least 44 x 44. |
| A-05 | Yes | ride, ride-full, ride-end. All 17 cards are supported, dismissible and announced. None covers a visible end of its crossing, at six screen sizes on both maps. |

## The first check's eight findings

| Finding | Status | Evidence |
|---|---|---|
| Must 1: the yard overclaims | Fixed | Now "59 universes not linked on this map" and "None of these connects to another line on this map". The line under the title still makes a similar claim (should fix 4). |
| Must 2: Loki's rings | Fixed | 3 rings, 3 branches. Rings match the data on every stop. Deadpool & Wolverine has none because the Void is drawn in full. |
| Should 1: a crossing that isn't there | Fixed | The two red dashes are now 23px apart (y 596 and 573) and no longer read as one line. |
| Should 2: "1 stop" under Miles Morales | Fixed | The pill is 22px below his tag, on Sony's grey line, whose rounded end shows above it. |
| Should 3: panel hides the universe's name | Fixed | All 120 titles on the fold's lines show it without scrolling, at 10 sizes from 360x640 to 1440x900. |
| Should 4: phone map slides sideways | Fixed | No sideways movement at any of those 10 sizes. |
| Should 5: not one screen with browser bars | Partly | At 390x664, 11 of 16 fit whole. Deadpool & Wolverine is cut. Thunderbolts*, Doomsday, What If...? and Marvel Zombies need a scroll. The brief's 390x844 is met. |
| Should 6: dashed lines loose from their names | Fixed | No gap over 2px between a tag and its line at any of those sizes, including 820, 1024 and 844x390. |

## Counts, against the old page's data
- Titles, universes, Earth numbers and notes are identical in both files.
- 16 interchanges, and the same 17 crossings.
- 21 folds, every total right: 104 folded + 16 interchanges + 88 in the yard = 208.
- Yard: 59, plus 16 on the fold, is all 75 lines.

## The 17 cards
All supported. 15 rest on the page's own notes. Mrs. Chen and Marvel Zombies rest on sources/crossings-wikipedia.md, and neither card says anyone crossed. The two Doomsday cards use only the public note.

## Doomsday
Sealed. I searched the text and screen-reader labels of the fold, the open Doomsday stop, both Doomsday rides, four universe pages, the yard and the full map. The ending shows only after "Show Doomsday spoiler".

## The tasks, by touch at 390x844

| Task | Old page | New page |
|---|---|---|
| Interchanges in view, cold | 3 of 16 | 16 of 16 |
| No Way Home to the other end of Tobey Maguire's crossing | The end is 11.6 screens away: 14 drags. Or 2 taps and a short scroll through the panel. | Already in view. 1 tap rides it, 1 more rides back. |
| Find Morbius's universe | 1 tap | 1 tap |
| Follow Wolverine | 3 taps to the first of 10 titles, 12 to the last | The same |
| What to watch next | Next title in release order: 1 tap. Next three MCU titles: 2 taps, after marking one seen. | The same |

## Must fix
1. **Opening a universe lights crossings that aren't its own.** It happens for 9 of the 16 universes on the fold. Open Tobey Maguire's (tap his tag, then the line's row) and the map lights his crossing plus three others: The Vulture's to Morbius, Eddie Brock's to The Last Dance and Wade's to Earth-616. Andrew Garfield's and First Steps Fantastic Four do the same. Blade, Daredevil and Elektra, and the 2005 Fantastic Four light the X-Men's crossing to Doomsday. The X-Men, Sony and Miles Morales lines each light one or two extra. This is a wrong answer to the question the page exists to answer. Cause: `foldMark()` lights anything whose first id is a neighbouring line, crossings included. Where: the fold, any size. On phone, see `#earth-96283`.
   The main MCU also lights Sony's crossing to Across the Spider-Verse. That one is defensible, because the data links that film to Earth-616. I haven't counted it.

## Should fix
1. **Branch names run off the phone screen.** At 390: "Unnumbered, the X-Mansion world" loses 44px, and "Unnumbered, Sinister Strange" loses 16px. Worse at 375 and 360. At 820x1180, seven branch names are cut at the panel's edge. Where: the fold, The Marvels or Multiverse of Madness open.
2. **The new line names cover the spoiler card.** On the full map with Doomsday open, "X-Men, after the 1973 rewrite" sits across the card's headline and "First Steps Fantastic Four" across its "Show full spoilers" button. Phone and desktop.
3. **On desktop, the panel hides what a title joins.** At 1440x900, opening What If...? puts Marvel Zombies, its only connection, out of view. Deadpool & Wolverine's own name is cut to "Dead". Opening Across the Spider-Verse, Thunderbolts*, Doomsday or The Last Dance pushes the name "The main MCU" off the left, so the lit red line has no name on the map.
4. **"16 titles where universes touch" claims more than the notes support.** It's on every first screen. By their own notes, universes also meet in Spider-Man: The Animated Series and Ultimate Spider-Man, which are in the yard. The button's label already has the safe wording: "the titles this map connects".
5. **The full map doesn't name three crossings when their title is open.** Into the Spider-Verse doesn't name the 1967 cartoon. Across the Spider-Verse doesn't name The Spectacular Spider-Man or Spider-Man Unlimited. The fold names all three.

## Notes
- Miles Morales' name tag is 34px tall on a phone, as the gate says. It's the only target on the fold under 44px.
- Near its ends, a short crossing gives way to the stop or tag beside it. The middle of all 17 hits the right one on the fold.
- Turning off Series on the full map doesn't remove Loki or What If...? from the fold. Nothing breaks.

## Held up
Search, heroes, seen list and its code, saved list after reload, year replay, filters, all 299 links to stops and universes, Back between titles, dark mode, reduced motion, visible focus, Enter and Escape with focus returned. No script errors, and no requests to other sites.
