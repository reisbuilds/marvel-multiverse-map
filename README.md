# Marvel multiverse map

Marvel films, TV series, One-Shots and specials, mapped to the universe each one happens in. An unofficial fan map.

**Live site:** https://reisbuilds.github.io/marvel-multiverse-map/

The map opens folded: only the 16 titles that link universes on it, and the 17 crossings between them. Tap a line to list its titles, or tap a dashed crossing to ride to its other end and see who made the trip.

**Full map** opens every title. Pan and zoom, tap a stop for details, mark what you've seen, track a hero across universes, search, or replay the releases by year. The Films, Series and Specials buttons choose what the full map shows.

## What's on it

208 titles through December 2026: 84 films, 81 series, and 43 One-Shots, specials, TV films and home-video films. A series is one stop, placed at its premiere.

Left out: documentaries, motion comics, trailers and other promos, toy tie-in shorts, unaired pilots, and comics imprints such as Men in Black and Kingsman.

Release dates come from Wikipedia. Many Earth numbers come from the Marvel Database fan wiki rather than the screen, and the map says so where that's the case.

## What you've seen

The list is stored in the visitor's own browser (`localStorage`). Nothing is sent anywhere. The Seen panel has a code for copying the list to another device.

## Run it

It is a static page with no build step or dependencies:

```sh
python3 -m http.server 8000
```

Then open http://localhost:8000.

- `index.html`: the whole app (markup, styles, data and script). Films are in `FILMS`, everything else in `SHOWS`, universes in `U` and heroes in `H`. Crossings are in `C`; a new one also needs a place in the folded map's two layouts, phone and desktop
- `fonts/`: Figtree, under the SIL Open Font License
- `preview.png`: the image shown when the link is shared

GitHub Pages serves the site from the root of `main`, so pushing to `main` updates it.
