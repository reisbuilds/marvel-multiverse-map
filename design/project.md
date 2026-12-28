# Marvel multiverse map

The team's only source of truth. The orchestrator is the only writer.

## Round state
Round 3 · light · asks [A-07] · crew [thought partner, maker, verifier] · in review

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
| A-02 | 2026-12-28 | Evan | "B: Fold the map" | done | home (first screen), fold-open, yard, full | round 2 |
| A-03 | 2026-12-28 | Evan | "Yes, but connections first" | done | ride, ride-full, ride-end, stop, full-stop | round 2 |
| A-04 | 2026-12-28 | Thought Partner, accepted with B | "Smaller things to fix in whichever direction wins": search spelling, search results that look the same, faded labels, short buttons | done | search, stop, full, tracking | round 2 |
| A-05 | 2026-12-28 | Evan | "Add the card naming who crossed" | done | ride, ride-full | round 2 |
| A-06 | 2026-12-28 | Evan | "It is definitely too dense on a phone. I like the changes but very dense" | done | home, home-dark, fold-open on a phone | round 2 |
| A-07 | 2026-12-28 | Evan | "Approve, fix those two and open the PR" | done | home, ride-end on a phone; home on desktop | round 3 |

Status: open, in progress, done, declined (why), parked (why).

## Decisions
So we don't re-propose them. One line each: date, what was decided or rejected, and why.
- 2026-12-28: round 1, Evan Reisberg chose B: Fold the map. "B: Fold the map" Not chosen: A: Plan a route (recommended), C: Ride one line.

- 2026-12-28: the phone fold was too dense. Offered: show less, let it scroll, or start with the big picture. Evan chose "Show less".
- 2026-12-28: both fix rounds were used and the third Verifier found one bug left. Evan allowed one more round: "Fix it and the small stuff".
- 2026-12-28: round 3 widened to change guide, heroes, search, nomatch, seen, seen-dark. On desktop these show the folded map dimmed behind a dialog, so the new counts show there too. Checked: no pixel inside the dialogs changed. The orchestrator missed them when opening the round.

## Standing preferences
What holds for every round of this project.

## Deliverables map
One page, `index.html`, live at https://reisbuilds.github.io/marvel-multiverse-map/. Each deliverable is that page in one state, opened by `design/serve.py`:
- home: first load · stop: a title open (Loki) · universe: a line open · everything: zoomed right out
- heroes: the hero list · tracking: following a hero · seen: the seen list, empty · guide: the key
- search: results for "spider" · nomatch: a search that finds nothing
- home-dark, stop-dark, seen-dark: the same in dark mode
Added in round 2:
- home is now the folded map, the first screen. full: today's full map, one tap away. full-dark, fold-open-dark, ride-dark: dark mode
- fold-open: one count opened · yard: the list of universes that touch no other
- ride: just after riding a crossing, with the card · ride-full: the same on the full map · ride-end: a crossing near the foot of the map, X-Men to Doomsday, where the card could cover it · full-stop: an interchange open on the full map

## System
The concept, palette, type and usage guidelines. Values live in `tokens.json`; this explains them.

## Round log
- Round 3, light: landing marks whole, desktop tags show real totals. PASS on b9fe07c9aa. Left open: a tight spot on phones under 380 wide.
- Round 2, light: built the folded map, the crossing card and the small fixes. Two asks joined mid-round. Four Verifiers: three FAILs, then PASS on 919bbcb10f. Left open: one landing mark half hidden on phones, and desktop tags whose counts look like totals.
- Round 1, kickoff: three directions. The team recommended A, Evan chose B, with connections first. The live map already had 5 faults, carried into round 2.
- The Amplifier's one optional move, a small card naming who made each crossing: Evan said "Add the card naming who crossed" on 2026-12-28, while round 2 was being built.
