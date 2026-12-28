VERDICT: FAIL
GATE: 7274ccf674

The fold does what Evan asked: it answers "where do universes touch" with no taps, where the old page showed 3 of 16. It fails on two factual errors in new text and marks, both small to correct. The page's own data contradicts them.

Judged by running both pages in Chromium with touch emulation, not on a real phone. I opened every render in before/ and after/, some as contact sheets.

## Asks

| ID | Answered | Evidence |
|---|---|---|
| A-02 | Yes, with two faults | home@390x844: all 16 interchanges, 17 crossings and 21 folds on one screen. Full map is one tap away and says so. The yard line and Loki's count are wrong (must fix). |
| A-03 | Yes | ride, ride-full, ride-end, full-stop. All 17 crossings ride both ways on both maps. A real touch on the middle of each one hits the right one at 390 and 360. Open interchanges name the lines they join. |
| A-04 | Yes | search, stop, full, tracking. "spiderman" 0 to 111 results, "spider man" 0 to 111, "xmen" 0 to 27. 22 queries tried, none lost a result. Same-name results now name their universe. Faded labels are gone. No filter or tracker button is flagged in the gate. |
| A-05 | Yes | ride, ride-full. All 17 cards are supported, dismissible and announced. None covers a visible end at 390x844. |

## The four tasks, old page and new
Phone, 390x844, touch, starting cold. Typing isn't counted as a tap.

| Task | Old page | New page | Verdict |
|---|---|---|---|
| See where universes touch | 3 of 16 interchanges in view at rest. The rest need panning. | 0 taps, 0 drags. 16 of 16 in view and named. | Much better |
| One end of a crossing to the other (No Way Home to Tobey Maguire's line) | 9 drags along the dashed line. Or 2 taps and 1 short scroll, through the title's panel. | 1 tap, 0 drags. The card names who crossed. 1 more tap rides back. | Much better |
| Find a film's universe (Morbius) | 2 taps. The panel shows "Earth-688, Sony's Venom universe" in full. | 1 tap: the search result names it. After opening it (2 taps), the name is cut off in the panel. | Better in search, worse in the panel |
| Follow a hero (Wolverine) | 3 taps to the first title, 12 to reach all 10. 0 drags. | The same. It moves to the full map and stays there. | No better, no worse |
| Decide what to watch next | 2 taps: mark Iron Man seen, and it lists the next three MCU titles. It suggests nothing until something is marked. | The same. | No better, no worse. Not in this round. |

## Counts, checked against the old index.html
- Interchanges: 16 in the data, 16 on the fold. Crossings: 17 and 17.
- Folds: 21, and each opens exactly the titles the data puts there. Folded plus interchanges equals every line's total. Main MCU: 71 + 7 = 78.
- Yard: 59 universes, plus 16 on the fold, is all 75 lines.
- Side-branch rings: Loki is wrong (below). Endgame, Multiverse of Madness, The Marvels and both Spider-Verse films are right.

## The 17 cards
Every name and direction is supported. 15 rest on the page's own notes. Mrs. Chen and Marvel Zombies rest on sources/crossings-wikipedia.md, and both cards avoid saying anyone crossed. The two Doomsday cards use only the public note.

## Doomsday
No leak found. I opened all 57 targets on the fold (stops, folds, crossings, branches and the yard) and five universe pages, and searched their text and screen-reader labels for the sealed ending. It shows only after "Show Doomsday spoiler", hides again from the guide, and is sealed after a reload.

## Must fix
1. **The yard says something the page contradicts.** It reads "No title here crosses into another universe." Two titles in it do, by their own notes: Ultimate Spider-Man ("takes him to meet Spider-people from other realities") and Spider-Man: The Animated Series ("ends with Spider-Men from several realities teaming up"). Howard the Duck's note also claims "a dimension hop". The first-screen label, "59 universes that touch no other", makes the same claim. What's true is that none connects to another line on this map. Where: yard, home, both sizes.
2. **Loki's count is wrong on phones.** It shows 2 small rings. The data has 3 side branches, and opening Loki names all three: 2012, the TVA and the Void. The new guide line says the rings count "the side branches a title visits". Where: home@390x844 against stop@390x844.

## Should fix
1. **A crossing that doesn't exist seems to.** Deadpool & Wolverine to the MCU and the MCU to The Last Dance are both red dashes at the same height. They read as one line from Deadpool & Wolverine to The Last Dance. This is the most misleading spot on the phone screen. Desktop is fine. Where: home@390x844, y 591.
2. **"1 stop" looks like Miles Morales' count.** The pill sits against the bottom of his name tag, the only tag with no count. It belongs to Sony's Venom line. Where: home@390x844, y 245 to 272.
3. **An open title can hide its universe's name.** The panel is shorter than before. At 390x844, Morbius, Let There Be Carnage, Across the Spider-Verse and What If...? show the name nowhere without scrolling. The old page showed it for all of them. For Morbius the only readable universe name is "The main MCU", which is the wrong one.
4. **The phone map slides sideways.** A swipe moves it 17px and cuts the X-Men names on the left. Invisible crossing buttons stick out past the right edge. Seen at 360, 375, 390 and 430.
5. **With browser bars showing, it isn't one screen.** At 390x664, 10 of 16 interchanges fit. Deadpool & Wolverine, The Last Dance, Thunderbolts*, Doomsday, What If...? and Marvel Zombies need a scroll. At 360x740 it's 13. The brief's 390x844 is met.
6. **Dashed lines come loose from their names on tablets and rotated phones.** From 768 to 1179 wide, and at 844x390, The Spectacular Spider-Man's line starts 17px from its tag and Blade's 10px.

## Notes
- At 360 wide, "Multiverse of" runs into the Morbius stop and "Across the Spider-Verse" into The Last Dance. Both can still be read. At 1180 wide, a few labels touch.
- Into the Spider-Verse (2018) sits below Endgame (2019), and What If...? (2021) at the foot. Order holds along each line, not across them.
- At 390x664 the two longest crossings, Spider-Man Unlimited and The Spectacular Spider-Man, can't show both ends at once. The end you land on is always in view.
- By keyboard, "Ride back" is over 60 tabs from the crossing. Pressing Enter on the crossing again also rides back, but nothing says so.
- Back doesn't close a fold, the yard or a ride, because they aren't in the browser history. Titles and universes are.
- On the fold, Previous and Next skip titles in the yard. Loki's Previous was M.O.D.O.K. and is now Falcon and Winter Soldier.
- Miles Morales' name tag is 34px tall on a phone. It's a line name, not a stop.

## Held up
Films filter off then fold, replay then fold, rotation with a card or title open, links to stops and universes, Back between titles, keyboard focus and Escape, dark mode. No script errors, and no requests to other sites.

## The first screen, as a stranger
In ten seconds: yes. The red MCU line is the spine, the ringed stops stand out, and No Way Home clearly pulls in three other lines. It's dense but ordered, and it still looks like this map. The top right, with three tags and two long dashed lines, is the most crowded part. The two misreadings are should-fix 1 and 2.
