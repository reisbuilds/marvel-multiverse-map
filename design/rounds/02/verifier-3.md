VERDICT: FAIL
GATE: 3d0d84886f

One must-fix, and it looks like a one-line fix: riding into the Void leaves no mark where you landed. Everything else asked for is there. The phone's first screen is now calm, and it shows every place universes touch with no taps.

Judged by running both pages in Chromium with touch emulation, not on a real phone. I opened the renders in before/ and after/ as contact sheets. My own findings came before I read the two earlier reports.

## The first phone screen, as a stranger
- **Calm:** yes. The red line leads, the names have air, and nothing shouts. The top right corner is no longer crowded.
- **Clear which universes touch, and where:** yes for every colored line. No Way Home plainly pulls in three others.
- **Ambiguous:** the grey ring pieces. Endgame, Loki, Multiverse of Madness and The Marvels have them, but nothing on screen shows what they link to (should fix 2).

## Asks

| ID | Answered | Evidence |
|---|---|---|
| A-02 | Yes | home@390x844, home@1440x900: 16 interchanges and 17 crossings, no scrolling. Full map and back are one tap each. |
| A-03 | Partly | ride, ride-full, ride-end, full-stop: all 17 crossings ride both ways on both maps. On the fold, the three that end in the Void don't show where you landed (must fix). |
| A-04 | Yes | search, stop, full, tracking. 707 searches on both pages, none lost a result. "spiderman" 0 to 111, "spider man" 0 to 111, "xmen" 0 to 27. No two title matches read the same. Filter and tracker buttons are at least 44 x 44. |
| A-05 | Yes | ride, ride-full, ride-end: all 17 cards are supported, dismissible and announced. None covers either end of its crossing at 390x844 or 1440x900, on both maps. |
| A-06 | Yes | home, home-dark, fold-open@390x844. No counts or branch rings at rest. Names 15px, tags 13px. No name within 4px of a line, or 2px of a tag, stop or other name, at 360, 375, 390 and 430 wide. Every tag lists all its line's titles in order. Opening a title names its branches. |

## The shortened tags
All 14 fit only one of the page's 75 lines, and all are true to its own name for it.

| Tag | The page's name |
|---|---|
| Main MCU | The main MCU |
| Miles Morales | Miles Morales' Spider-Verse |
| 1967 Spider-Man | The 1967 Spider-Man cartoon |
| Spectacular | The Spectacular Spider-Man |
| Unlimited | Spider-Man Unlimited |
| Tobey Maguire | Tobey Maguire's Spider-Man |
| Andrew Garfield | Andrew Garfield's Spider-Man |
| Sony's Venom | Sony's Venom universe |
| Original X-Men | X-Men, original run |
| Rewritten X-Men | X-Men, after the 1973 rewrite |
| Snipes' Blade | Wesley Snipes' Blade |
| Daredevil & Elektra | Daredevil and Elektra |
| 2005 Fantastic Four | The same |
| First Steps | First Steps Fantastic Four |

What If...? and Marvel Zombies have no tag. Each has one title, and its stop carries the name.

## Earlier findings

| Finding | Status | Evidence |
|---|---|---|
| Second check, must: a universe lit other universes' crossings | Fixed | All 16 universes, all 16 titles and the Void light exactly the crossings in the old page's data, at 390, 360 and 1440 wide. |
| Second, should 1: branch names off the phone screen | Fixed | None is cut on a phone or tablet, at eight sizes from 360x640 to 1024x768. On desktop, one is: with Into the Spider-Verse open at 1440 wide, "Earth-65, Spider-Gwen" loses 59px to the panel, which names it. |
| Second, should 2: line names over the spoiler card | Fixed | They now sit on the left of Doomsday, clear of the card, phone and desktop. |
| Second, should 3: desktop panel hides what a title joins | Fixed for titles | What If...?, Deadpool & Wolverine and the rest show everything they join. Universes still have it (should fix 3). |
| Second, should 4: the "16 titles" line overclaims | Fixed | "16 titles that link universes here", or "on this map" on desktop. |
| Second, should 5: full map doesn't name three crossings | Fixed | The 1967 cartoon, The Spectacular Spider-Man and Spider-Man Unlimited are all named. |
| First check, both musts: yard wording, Loki's rings | Hold | The yard says "not linked on this map". The rings are gone on phones, and opening Loki names all three branches. |
| First, should: "1 stop" under Miles Morales, universe name in the panel, sideways sliding, loose dashed lines | Hold | The count is gone, the name is in the panel's header, and the map doesn't slide. |
| First, should: a crossing that isn't there | Mostly holds | See notes. |
| First, should: not one screen with browser bars | Partly | At 390x664, 12 of 16 stops fit and the rest scroll. The brief's 390x844 is met. |

## Facts, against the old page's data
- Titles, universes, Earth numbers, notes and heroes are identical. The full map's 17 crossings are drawn identically.
- 16 interchanges, 17 crossings, 59 universes in the yard plus 16 on the fold.
- 17 cards: 15 rest on the page's own notes. Mrs. Chen and Marvel Zombies rest on sources/crossings-wikipedia.md, and neither card says anyone crossed.
- Doomsday is sealed. I compared all the text and screen-reader labels with what the spoiler button reveals: on the fold, six open pages, both Doomsday rides, the yard and the full map. Nothing leaks.

## The tasks, by touch at 390x844

| Task | Old page | New page |
|---|---|---|
| Interchanges in view, cold | 3 of 16 | 16 of 16 |
| No Way Home to the far end of Tobey Maguire's crossing | The end is 11.6 screens away | Already in view. 1 tap rides it, 1 more rides back |
| Find Morbius's universe | 2 taps by search | 1 tap on its stop. By search, the first result names it after 1 tap |
| Follow Wolverine | 3 taps to the first of 10 titles | The same, same 10 titles |
| What to watch next | 2 taps: mark one seen, get the next three | The same |

## Must fix
1. **Riding into the Void doesn't show where you landed.** Every other landing gets a heavy ring. The Void gets none, on phone, desktop, light or dark. The card reads the same in both directions, so once the moving dot is gone nothing on screen says you're at the Void end. It affects Johnny Storm, Elektra and Blade: 3 of 17 crossings. The brief for A-03 says "You can see where you landed". Opening the Void by tapping it has the same gap. Cause: the `.now` ring style in index.html covers `.fst`, `.fch`, `.ph` and `#here`, but not `.fvo`. The earlier checks, and the version before this one, had it too. The full map is fine.

## Should fix
1. **Three universes lose the name of the title they touch when opened.** Tap Spectacular, Unlimited or 1967 Spider-Man: the crossing lights, but the stop at its other end fades and its name disappears. For Spectacular and Unlimited the panel doesn't name it either. Tobey Maguire's does both. Where: the fold, any size.
2. **Nothing explains the grey ring pieces on phones.** Grey means a side branch, and the branches are now hidden until you tap. It's also almost the same grey as Sony's Venom line (#4b5058 and #4a5560), so Loki can look linked to Venom. One line in the guide would do.
3. **On desktop, opening Blade, Daredevil and Elektra or the 2005 Fantastic Four hides what they join.** The panel cuts the Void in half and covers Deadpool & Wolverine's name. Seen at 1440 and 1280 wide. At 1920 only the name is cut. Scrolling the map sideways shows it.

## Notes
- Deadpool & Wolverine's red dash and The Last Dance's red dash stop at the same height on either side of the red line. The solid line runs between them, so I read them as two. A few pixels apart would settle it.
- Let There Be Carnage's name ends 1px from the screen edge when its stop is open, at 390 and 360.
- At 1280x720 on desktop, "Days of Future Past" touches the 1970 branch, and the Spider-Man Unlimited tag touches Tobey Maguire's dashed line.
- A link straight to the What If...? or Marvel Zombies universe opens with its stop below the fold on a phone.

## Held up
All 299 links to stops and universes, Back, hero tracking, seen list, its code and reload, year replay, filters, dark mode, visible focus on every tab stop, Enter and Escape with focus returned, rotating mid-ride, 360 and 430 wide, 390x664, 844x390 and desktop. Every tap target on the phone fold is at least 44px. No script errors, and no requests to other sites.
