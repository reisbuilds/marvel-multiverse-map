# Marvel movie multiverse map

Every theatrical Marvel movie, mapped to the universe it happens in. An unofficial fan map.

**Live site:** https://reisbuilds.github.io/marvel-multiverse-map/

Pan and zoom the map, tap a film to open its file, track a hero across universes, search, or replay the releases by year.

## Run it

It is a static page with no build step or dependencies:

```sh
python3 -m http.server 8000
```

Then open http://localhost:8000.

- `index.html`: the whole app (markup, styles, data and script)
- `fonts/`: Figtree, under the SIL Open Font License
- `preview.png`: the image shown when the link is shared

GitHub Pages serves the site from the root of `main`, so pushing to `main` updates it.
