# Brief: round 1, kickoff

Asks: A-01. Nothing changes this round. It decides what round 2 builds.

## In short
The map already answers "which universe is this film in", and following a hero mostly works. On a phone it fails two questions: **what should I watch next**, and **where do these universes touch** on the map itself. The second one is half of Evan's stated goal. `directions.md` has three ways to go. I recommend A.

## Intent draft
- **Goal:** "I wanted to see which universe each title belongs to, and where those universes touch." (Evan, published case study)
- **Audience:** [to confirm, question 1] Marvel fans on a phone, from people who have seen everything to people choosing what to watch
- **Problem:** the facts are in the page, but a phone shows two of the 73 universes at a time, and nothing turns the map into an answer. "It was never all one story." (Evan, published case study)
- **Idea:** a transit map. "Every universe is a line, every title is a stop." (Evan, published case study)
- **Success looks like:** [to confirm, question 1] Proposed: on a phone, starting cold, someone can answer all four questions below without help
- **In scope:** `index.html`, phone and desktop, light and dark
- **Out of scope:** the title list and which universe each belongs to, unless a fact is wrong
- **People:** Evan Reisberg, owner, makes every choice

**Tone, taken from what's there:**
- Plain: no lore voice
- Honest: says when a number comes from a fan wiki, so no false certainty
- Quick: an answer before an explanation
- Playful in one place, the map itself: no comic-book styling
- Private: no accounts, no tracking

**Maturity:** established. It has one type family, a named palette in light and dark, three stop shapes, one detail panel, one list sheet. Extend these. Don't replace them.

## What happened on a phone
I used the served page at 390x844 with real touch events, starting cold. This is one person's scripted walkthrough, not a user test.

| Question | Result | What happened |
|---|---|---|
| Which universe is this film in? | **Works** | Search "blade", tap Blade, and the panel says Earth-26320, Wesley Snipes' Blade. |
| What should I watch next? | **Fails** | With nothing marked, Seen offers no suggestion, just a list 20 screens long. With nine big films marked, including Infinity War, Endgame and No Way Home, it suggests The Consultant, a 2011 One-Shot. With only Into the Spider-Verse marked, it suggests Iron Man. |
| Where do these universes touch? | **Words work, the map doesn't** | No Way Home's panel lists all three crossings. On the map, tapping a dashed crossing does nothing. Spider-Man 3, at the other end of one, is 11.6 phone screens to the left. Swiping down the dashed line ended on an empty map with no labels. |
| Follow a hero | **Works, easy to lose** | Wolverine's 10 titles step through well. Opening anything off the route ends it without saying so, and you start again. |

**Smaller things to fix in whichever direction wins**
- Search finds nothing for "spiderman", "spider man" or "xmen". It needs the hyphen.
- Searching "spider" lists several titles called just "Spider-Man". The dot is the only sign of universe, and at least four different universes share the same pink.
- Previous and Next in a panel follow release order across every universe. From Blade, Next is Spider-Man Unlimited.
- The label contrast, small stops and short buttons in `baseline.md`.

**What the page's data says**
- 16 of 208 titles touch another world. 11 of those connect one line to another.
- 13 of the 75 drawn lines connect to another line. The other 62 hold 91 titles, and 47 of them are a single title.

## The four flows
1. Look up a title and learn its universe
2. Decide what to watch next
3. See where universes touch
4. Follow a hero

## References
Most sites refused the connection, and no reference pictures loaded. **I didn't see any of these on screen**, so none of this is about how they look. Details and links are in `design/sources/`, in the files starting `ref-`.

| Reference | How I know it | What it tells us |
|---|---|---|
| Tube map | Read the article | Beck dropped geography because "only the topology of the route mattered". Interchanges had their own mark from the start. |
| Straight-line diagrams | Read a summary of the article | One line, stops in order, nothing else. Good when only the order matters. |
| MarvelOrder | Read a summary of its README | A list by release or story order, with a seen tick. |
| MCU Watchlist | Search summary | Its editors rate titles Essential, Recommended or Optional. |
| MCU Nexus | Search summary | Hides watched titles, filters by universe, has character journeys. |
| Google Maps transit | Search summary, 2010 | Cuts a route down to its changes and the stops between. |
| TfL Go | Search summary | Draws your route on the live map. |
| Underground map research | Search summary | The map people prefer is often not the one they plan best with. So test tasks, not opinions. |

**Three moves worth borrowing**
1. Draw the route on the map, and list it beside the map.
2. Fold away stops that don't matter to the question being asked.
3. Keep what's been seen out of the answer.

I found several watch-order lists. I didn't find one that explains an answer by where universes cross. One search can't prove there isn't one.

## What to make first
For A: **the route to No Way Home on a phone**, from the button in its panel to the finished route. It changes lines three times and is a film many people know, so a wrong answer will show. Directions B and C name their own first piece.

## What won't change
- The transit idea, the palette, Figtree, the three stop shapes and the interchange ring
- Titles, universes, Earth numbers and their source notes
- The sealed Doomsday spoiler. Anything new has to respect it
- The seen list, its code, and the promise that nothing is sent anywhere
- Links to a stop or a universe
- One file, no build step, no dependencies

## How we'll know A-01 is answered
- Evan picks a direction, and round 2 builds it in the real page
- The same four phone tasks run before and after, with taps and result recorded for each
- The report says what got better, what didn't, and what the process missed

## Conflicts
- **"What to watch" against "never invent facts".** The page can't know what is essential. My call: A says why each stop is there ("Tobey Maguire's Spider-Man was last here") and never says "must watch".
- **A new home view against "it works, protect it".** B changes the first thing people see. My call: if B wins, keep today's map one tap away.
- **The case study describes the page as it is.** If a direction ships, its text and video will be behind.

## Scope flags
- Updating the case study on evanreisberg.com is outside this project. Pitch it after launch.
- A test with real people would make the report stronger. Even three would help. It isn't in the ask.

## Questions
1. **Who is this for first: someone choosing what to watch, or someone who wants to see how it all connects?** If you don't say, I'd assume the first, which points to A. The second points to B.
2. **If you pick A, will you check about ten routes by hand before it goes live?** The page can work them out, but only you can say whether they feel right.
3. **Is the report for you, or will it be published?** That decides how much of the testing we need to capture.
