# Groundwork Index

A minimalist index of real estate, infrastructure, capital and urban projects around the world, with an interactive globe, photos and links to each project's official site.

## Files

| Path | What it is |
| --- | --- |
| `groundwork.html` | The page: layout, styles, project data and globe code. Edit this to change the site. |
| `images/` | One photo per project, named by the project's `k` key. Credits live in the page's `CREDITS` list. |
| `land-110m.json` | Land outlines for the globe (Natural Earth via world-atlas). |
| `build_site.py` | Turns `groundwork.html` into a standalone website in `site/`. |
| `netlify.toml` | Tells Netlify to run the build and publish `site/`. |

## Publishing

The live site updates automatically. Netlify watches the `main` branch on GitHub; every push runs `python3 build_site.py` and publishes the result.

After changing anything:

```bash
git add -A
git commit -m "Describe the change"
git push
```

## Preview locally

```bash
python3 build_site.py
python3 -m http.server 8000 --directory site
```

Then open http://localhost:8000.

## Adding a project

Add an entry to the `PROJECTS` list in `groundwork.html` with a unique `k`, then either add `images/<k>.jpg` plus a matching `CREDITS` entry, or leave the photo out and the site shows a placeholder.

Photos come from Wikimedia Commons under open licences; keep the author, licence and source link for each one.
