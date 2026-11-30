# Groundwork Index

A minimalist index of real estate, infrastructure, capital and urban projects around the world, with an interactive globe, photos and links to each project's official site.

Live site: https://chaficag.github.io/groundwork/

## Files

| Path | What it is |
| --- | --- |
| `groundwork.html` | The page: layout, styles, project data and globe code. Edit this to change the site. |
| `images/` | One photo per project, named by the project's `k` key. Credits live in the page's `CREDITS` list. |
| `land-110m.json` | Land outlines for the globe (Natural Earth via world-atlas). |
| `build_site.py` | Turns `groundwork.html` into the standalone website in `docs/`. |
| `docs/` | The built website. GitHub Pages serves this folder. Don't edit it by hand. |
| `netlify.toml` | Build settings for Netlify, if you ever host there instead. |

## Publishing a change

GitHub Pages serves the `docs/` folder on the `main` branch. After changing anything, rebuild and push:

```bash
python3 build_site.py
git add -A
git commit -m "Describe the change"
git push
```

The live site updates about a minute after the push.

## Preview locally

```bash
python3 build_site.py
python3 -m http.server 8000 --directory docs
```

Then open http://localhost:8000.

## Adding a project

Add an entry to the `PROJECTS` list in `groundwork.html` with a unique `k`, then either add `images/<k>.jpg` plus a matching `CREDITS` entry, or leave the photo out and the site shows a placeholder.

Photos come from Wikimedia Commons under open licences; keep the author, licence and source link for each one.
