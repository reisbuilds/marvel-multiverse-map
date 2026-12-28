VERDICT: PASS
GATE: 919bbcb10f

No must-fix. The bug that failed the last check is fixed: every ride now marks where it lands, the Void included. Two should-fixes are left, both small.

Judged by running both pages in Chromium with touch emulation, not on a real phone. I opened the renders in before/ and after/ as contact sheets. My own findings came before I opened the earlier reports.

## The first phone screen, as a stranger
- **Calm and readable.** The red line leads, names have air, and nothing touches.
- **Answers the question.** You can see where universes touch without tapping. No Way Home plainly pulls in three others.
- **The thin ring pieces work.** They no longer look like Sony's grey line, and they read as "something smaller". What they mean needs a tap or the guide, which now says so.

## Asks

| ID | Answered | Evidence |
|---|---|---|
| A-02 | Yes | home@390x844, home@1440x900: all 16 interchanges and 17 crossings, no scrolling. Full map and back are one tap each. |
| A-03 | Yes | ride, ride-full, ride-end, full-stop: all 17 crossings, both directions, both maps, light and dark, at 390x844 and 1440x900. Each landing is marked, in view and clear of the card. One mark on phones is partly hidden (should fix 1). |
| A-04 | Yes | search, stop, full, tracking. 635 searches on both pages: none lost a result. "spiderman" 0 to 111, "spider man" 0 to 111, "xmen" 0 to 27. No two title matches read the same. Filter and tracker buttons are at least 44 x 44. |
| A-05 | Yes | ride, ride-full, ride-end: all 17 cards are supported, dismissible and announced. |
| A-06 | Yes | home, home-dark, fold-open@390x844. No counts or branch rings at rest. No name touches a line, tag, stop or other name at 360, 390 or 430 wide. |

## The last check's findings

| Finding | Status | Evidence |
|---|---|---|
| Must: no mark when landing in the Void | Fixed | Johnny Storm, Elektra and Blade all ring the Void, phone and desktop, light and dark. Opening the Void by tapping rings it too. |
| Should 1: Spectacular, Unlimited and 1967 Spider-Man lose the title they touch | Fixed | The title stays lit and named on the map, and the panel lists it under "Also touched by". |
| Should 2: grey ring pieces unexplained | Fixed | Every side branch is now a thin ink piece, on phone and desktop, and the guide explains it. Piece counts match the data on all 16 stops. |
| Should 3: desktop panel hides the Void | Fixed | Blade, Daredevil and Elektra, and the 2005 Fantastic Four show the Void and Deadpool & Wolverine in full at 1280, 1440 and 1920 wide. |
| Notes | Three of four fixed | The two red dashes now stop at different heights. Nothing overlaps at 1280x720. A link to What If...? opens with its stop in view. Let There Be Carnage's name still reaches the screen edge (see notes). |

Fixes from the first two checks still hold: the yard's wording, Loki's three branches, branch names on screen, the spoiler card clear of line names, and no sideways sliding.

## What lights up
I compared all 16 titles, 16 universes and every side branch on the fold with the old page. Nothing the old page lights is missing. The extras are all real: a universe's own crossings, the lines at their other ends, and the titles they reach. No universe lights another's crossing.

## Facts
- Titles, universes, Earth numbers, notes and heroes are identical to the old page. So is the full map's drawing.
- 16 interchanges, 17 crossings. 59 universes in the yard plus 16 on the fold is all 75 lines.
- 17 cards: 15 rest on the page's own notes. Mrs. Chen and Marvel Zombies rest on sources/crossings-wikipedia.md, and neither card says anyone crossed.
- Doomsday is sealed. I searched the text and screen-reader labels of every ride, every universe on the fold, five open stops and the yard, on both maps. The ending shows only after "Show Doomsday spoiler", and the guide hides it again.

## The tasks, by touch at 390x844

| Task | Old page | New page |
|---|---|---|
| Interchanges in view, cold | 3 of 16 | 16 of 16 |
| No Way Home to the far end of Tobey Maguire's crossing | Off screen | Already in view. 1 tap rides it, 1 more rides back |
| Find Morbius's universe | 2 taps by search: the title match shows only a dot until you open it | 1 tap on its stop, or read it in the search result |
| Follow Wolverine | 10 titles, in order | The same 10 |
| What to watch next | Mark Iron Man seen, get the next three | The same |

## Must fix
None.

## Should fix
1. **One landing mark is half hidden on phones.** Ride Deadpool & Wolverine's crossing up to the main MCU: the ring lands behind The Marvels, so it can look as if you arrived at that film. The card has the right universes. Where: the fold at 390 and 430 wide. Desktop is clear.
2. **Desktop tags look like totals but aren't.** "The main MCU, 42 stops" counts only the titles before Endgame. Open it and the panel says 78. Sony's says 1 and has 6, and the X-Men's says 7 and has 8. Beside "Tobey Maguire's Spider-Man, 3 stops", which is a total, they read as totals too. Where: home@1440x900.

## Notes
- Deadpool & Wolverine keeps a thick grey piece for the Void, close to Sony's grey. The Void is drawn right below it, so it reads correctly.
- On a phone, opening First Steps, Sony's Venom or Rewritten X-Men lights the red line but its name is off screen.
- On desktop, "Earth-65, Spider-Gwen" is still cut by the panel when Into the Spider-Verse is open. The panel names it.
- With Let There Be Carnage open, its name ends right at the screen edge at 390 wide, and 2px from it at 360. Nothing is cut.
- Shorter screens need a scroll: 12 of 16 stops fit at 390x664, 13 at 360x740 and 14 at 1280x720. The brief's 390x844 is met.

## Held up
All 299 links, Back, seen list and its code (the old page reads it), reload, year replay, filters, dark mode, keyboard focus, Enter and Escape with focus returned, rotating mid-ride, and every size asked for. No script errors, and no requests to other sites.
