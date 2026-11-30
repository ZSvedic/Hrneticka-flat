# 09-mixer: the web app

The light mixer and the site index (GitHub Pages: https://zsvedic.github.io/Hrneticka-flat/).

| File | What |
|---|---|
| `light-mixer.html` | **The app**: plain HTML + JS. It loads its pictures from `../08-renders/mixer-data-<tag>.js` (the one `<script src>` line that `07-blender/mix.py` rewrites). Edit it directly: no build step, no re-mix |
| `make_site.py` | Writes `../index.html` from `07-blender/groups.json`, `08-renders` and the model plan `04-model/Hrneticka-plan.png`: `python3 09-mixer/make_site.py v25` (the render set's tag) |
| `journal.md` | Work log of this module |

## Fixed URLs (Zel)
- The mixer is always `09-mixer/light-mixer.html`; its title shows the render set's tag.
- The old address `Renders/blender-lighting/light-mixer.html` (sent to people before 2026-11-29) is a tiny page that forwards here and keeps `#view=`. Keep it.
- Branch mixers (from `mix.py` with a tag like `v25-test`): `light-mixer-<tag>.html`.

## Layout (Zel, render set v25)
- One sticky top bar: a view dropdown with ‹ ›, one dropdown per light group (100/75/50/25/off; ambient starts at 100, the others off), exposure.
- ▴ collapses the bar to the dropdowns; the choice is remembered per browser.
- ← → keys and a swipe on the picture go to the previous or next view.
- The picture fits the screen height.
- No side panel, presets or lamp texts.

## Checking a change
1. Serve the repo: `.claude/launch.json` config `repo` (python http.server on port 8765); the browser pane can't open `file://` pages.
2. Open `http://localhost:8765/09-mixer/light-mixer.html#view=lux` and check the console for errors.
3. Check at 800×600 and 375×812 (phone).
4. Or use headless Chrome: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --screenshot=x.png --window-size=1500,1100 --virtual-time-budget=8000 "http://localhost:8765/09-mixer/light-mixer.html"`.
