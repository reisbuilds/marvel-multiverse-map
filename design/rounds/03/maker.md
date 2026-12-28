# Maker, round 3

A-07: the two "Should fix" items from rounds/02/verifier.md. Only `index.html` changed. Nothing is committed.

**Gate: FAIL, id b9fe07c9aa.** 6 fail, 0 unchecked, 50 look, 0 warn, 0 waived. All six are the scope check, on desktop only: guide, heroes, search, nomatch, seen and seen-dark. See "Not met".

## 1. The landing mark
- **Wade's crossing.** The mark now sits whole on the red line, below The Marvels and clear of it.
- **The same fault elsewhere.** I checked every landing by pixel, and more marks were partly covered or cut off:

| Landing | Where | What covered it |
|---|---|---|
| Mrs. Chen, on Sony's line | phones | Let There Be Carnage |
| The Vulture, on the red line | 360 wide | Original X-Men's tag |
| The Vulture, on the red line | desktop, 1280 and under | a stop count |
| Eddie Brock going home, on the red line | desktop, up to 1440 | a stop count |
| Wade, on the red line | desktop, 1280 and under | The Marvels and a stop count |
| What If...? and Marvel Zombies | phones | the card |
| 1967 Spider-Man's tag | desktop, 1280 and under | the screen edge |
| Landings between stops, on the full map | all sizes | line tags and names |

- **How.** Stops and line ends moved to make room, and the mark on a bare line is 34px wide, was 40. On the full map, the pin alone now marks a landing between stops, as it already did on a stop. The circle around it was what slid under the tags.
- **What moved on the phone's first screen, at 390 wide:** The Marvels up 5px, The Last Dance down 14px, the red line's lower bend about 20px down, and the top of Sony's line up 6px. Under 380 wide, Morbius also moved up 16px, and Original X-Men and Days of Future Past down 3 or 4px.

## 2. The desktop numbers
A tag now gives its line's total, in titles. A count on the line gives its own run, in stops. The run before the first interchange has its own count, like the others.

| Line | Tag | Counts on the line | Named stops |
|---|---|---|---|
| The main MCU | 78 titles | 42 + 4 + 4 + 1 + 10 + 4 + 6 = 71 | 7 |
| Sony's Venom universe | 6 titles | 1 + 1 + 1 = 3 | 3 |
| X-Men, original run | 7 titles | 6 | 1 |
| X-Men, after the 1973 rewrite | 8 titles | 7 | 1 |
| Miles Morales' Spider-Verse | 2 titles | none | 2 |
| Snipes' Blade | 4 titles | none | 0 |
| Tobey Maguire | 3 titles | none | 0 |
| Andrew Garfield, Daredevil and Elektra, 2005 Fantastic Four | 2 titles each | none | 0 |
| First Steps, 1967 Spider-Man, Spectacular, Unlimited | 1 title each | none | 0 |

- X-Men, original run had the same fault: it said 6 and has 7. Miles Morales' tag had no number, so it got one.
- Tapping one of the first four tags now opens the whole line, so the list matches the number. The new count opens the first run.
- With titles marked seen, a tag says, for example, "27/78 seen" for the line, and a count does the same for its run.
- To fit the new counts, the stops at the left moved right, Days of Future Past's name went above its line, and Sony's tag is narrower with its name on two lines. In windows from 1180 to 1279 wide the counts have slightly less padding.

## Tested
- **Marks:** all 17 crossings, both ways, light and dark. Folded map at 360, 390 and 430 wide, short and rotated phones, a tablet, and 1180 to 1920 wide. Full map at the three phone sizes, 1280 and 1440. Every mark is whole. Every mark between stops is on its line and at least 2px clear of any stop, tag, name or count. I ran the folded map again with half the titles marked seen, which makes the counts wider: every mark is still whole.
- **Numbers:** every tag and count at 1180, 1280, 1440 and 1920, with nothing seen and with some seen. Each matches the data, its label for screen readers and the list it opens, and each line adds up.
- **Earlier checks:** rides, touch, filters, keyboard, search, seen marks, spoiler card, lit crossings and all 299 links pass, except two titles at 360 by 640, a limit carried over from round 2.
- **Before and after:** all full map screens and tracking are identical, and so are guide, heroes, search, nomatch and seen on a phone.
- I looked at the renders, light and dark. This is a browser emulating touch, not a real phone.

## Not met
- **Six desktop screens don't match their before renders.** Guide, heroes, search, nomatch, seen and seen-dark show the folded map, dimmed, behind the dialog. The new numbers show there too. The dialogs themselves are pixel for pixel the same. The gate fails on this because the round's list of screens that may change leaves these six out. I didn't edit that list.
- **The phone's first screen isn't identical.** The moves are listed above. The Last Dance's 14px is the largest at 390 wide. It keeps the two red dashes apart now that Wade's ends lower.
- **Tight spots.** In an 1180 wide window, some marks clear the count beside them by only 2px once titles are marked seen. Under 380 wide, Original X-Men's tag sits 3px from Multiverse of Madness, and No Way Home's name 3px above the red dash.
