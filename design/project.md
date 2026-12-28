# Marvel multiverse map

The team's only source of truth. The orchestrator is the only writer.

## Round state
Round 2 · light · asks [A-02, A-03, A-04] · crew [thought partner, maker, verifier] · in progress

## Intent (locked 2026-12-28 by Evan Reisberg: changes only when they say so)
- Goal: "I wanted to see which universe each title belongs to, and where those universes touch." (Evan, published case study). Seeing how the universes connect comes first (Evan, 2026-12-28).
- Audience: Marvel fans on a phone who want to see how it all connects, before those choosing what to watch
- Problem: "it was never all one story" (Evan, published case study), and on a phone the crossings run off the screen: the other end of one can be 11 screens away
- Idea: a transit map. "Every universe is a line, every title is a stop" (Evan, published case study)
- Success looks like: on a phone, starting cold, someone can see where universes touch, find a title's universe, follow a hero and decide what to watch next, all without help. The first matters most.
- In scope: the live page, `index.html`, on desktop and phone, in light and dark
- Out of scope: the list of titles and which universe each belongs to, unless a fact is wrong; the case study on evanreisberg.com
- People: Evan Reisberg, owner, makes every choice

## Asks ledger
| ID | Date | From | Their words | Status | Answered where | Verified |
|---|---|---|---|---|---|---|
| A-01 | 2026-12-27 | Evan | "Let's run it on the marvel project." and "more in depth than a slide deck that we can test things and report out" | done | rounds/01: brief.md, directions.md |  |
| A-02 | 2026-12-28 | Evan | "B: Fold the map" | in progress |  |  |
| A-03 | 2026-12-28 | Evan | "Yes, but connections first" | in progress |  |  |
| A-04 | 2026-12-28 | Thought Partner, accepted with B | "Smaller things to fix in whichever direction wins": search spelling, search results that look the same, faded labels, short buttons | in progress |  |  |

Status: open, in progress, done, declined (why), parked (why).

## Decisions
So we don't re-propose them. One line each: date, what was decided or rejected, and why.
- 2026-12-28: round 1, Evan Reisberg chose B: Fold the map. "B: Fold the map" Not chosen: A: Plan a route (recommended), C: Ride one line.

## Standing preferences
What holds for every round of this project.

## Deliverables map
One page, `index.html`, live at https://reisbuilds.github.io/marvel-multiverse-map/. Each deliverable is that page in one state, opened by `design/serve.py`:
- home: first load · stop: a title open (Loki) · universe: a line open · everything: zoomed right out
- heroes: the hero list · tracking: following a hero · seen: the seen list, empty · guide: the key
- search: results for "spider" · nomatch: a search that finds nothing
- home-dark, stop-dark, seen-dark: the same in dark mode

## System
The concept, palette, type and usage guidelines. Values live in `tokens.json`; this explains them.

## Round log
- Round 1, kickoff: three directions. The team recommended A, Evan chose B, with connections first. The live map already had 5 faults, carried into round 2.
- Offered, not yet decided: a small card naming who made each crossing (rounds/01/amplifier.md).
