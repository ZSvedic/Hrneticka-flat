# AGENTS.md: Hrnetička interior design

**Start of a session:** read this file, then [`OPEN-DECISIONS.md`](OPEN-DECISIONS.md) (the list of open issues: what waits for Zel), then the `README.md` and the end of `journal.md` of the module you will work in.

**End of a session:** update the issues in `issues/` and their list in `OPEN-DECISIONS.md` (a line per new issue, none for a done one) and the `journal.md` of every module you changed.

**Issues** (bugs, features, decisions) live in [`issues/`](issues/), one file each, IDs from `HRN040` up.
Use the `kiss-pm` skill ([`.claude/skills/kiss-pm/`](.claude/skills/kiss-pm/SKILL.md)) for them and for every reply to a human.

**A journal is short.** It keeps only what matters later, in four parts: *Decisions in force, and why* · *Looked at and not chosen* · *Facts checked once* · *Log* (newest at the bottom: date, what, why, what's next). A decision replaces its old line. No version bumps, no renamed files, no counts, no steps of work: git keeps those. The long journals up to 2026-12-04 and the old `journal-archive.md`: [this commit](https://github.com/ZSvedic/Hrneticka-flat/tree/44eab2904cb3888c03ccbbf9d32c9d03516c112d).

## Laptop or cloud?
Run `echo $CLAUDE_CODE_REMOTE`. `true` = **cloud**, anything else = **laptop**. A phone can show either one.

**Laptop:** can do everything.

**Cloud:** has only what is on GitHub: no Blender, no Sweet Home 3D app, no private files. Never try to install them.

| In the cloud | |
|---|---|
| ✅ Answer | Questions about sizes and positions, from `04-model/Home.gen.xml`, and about the PDFs. If it isn't there, ask Zel; never guess |
| ✅ Edit | Markdown, scripts, and Blender's text inputs (`07-blender/groups.json`, `cams.txt`) |
| ✅ Change the model | With `make_sh3d.py`; steps in `04-model/README.md`. Skip the Java check |
| ❌ Leave for the laptop | Renders, the Java check, and committing generated drawings (`.gen.svg`, `.gen.png`, `.gen.pdf`) |

**Cloud git:** install the git hook first (see Environment). Run `git pull --rebase` before editing, and push to `main`, not to a new branch. If `Hrneticka.sh3d` conflicts, stop and ask Zel.

**Work left for the laptop:** add an issue titled `Laptop: …`. Laptop sessions check for these first.

## Goals of this repo
The readers are Zel, his brother, the electrician and the painter. Each has about 10 seconds: they follow links, they do not read.
- **Overview → detail → link.** No walls of text. Short sentences, plain words.
- **One home per fact.** Every other place links to it or is generated from it.
- **One path:** flat → room → wall (north, east, south, west) → box or light → parts → shopping list.
- **Links everywhere:** the repo is read on GitHub.
- **The name says the kind of file:** `scripts/` = tools only the agent touches; `.gen.` before the extension = generated, never edited by hand; everything else is hand-written.
- **English only.** After a trade term a worker reads or hears, the word workers use in Croatian, in quotes: `wall chasing ("štemanje kanala")`. Not for everyday words. Never a second, Croatian version of a document.
- **Two deliveries from the same data:** pages on GitHub, and one print file (a sheet per wall).
- **Modules stay numbered by phase.** One agent works in one module.

## The one rule: positions live only in the model
`04-model/Hrneticka.sh3d` holds every position and size. Markdown says **what** and **why**, by room name and item code, never where in cm. Scripts read positions from the model by code. Exception: `02-as-built/README.md` keeps the distances measured from Zel's photos (evidence; the model copies them).

A decision is written once, in its current state, in the file that owns it. The reason goes in the module's `journal.md`; git keeps the history.

## Rooms (canonical names, everywhere)
| Name | Code | Architect's name |
|---|---|---|
| Living room (with kitchen and dining) | `living` | Kuhinja i dnevni boravak |
| Hall | `hall` | Hodnik (entrance part) |
| Corridor (the hall's narrow south arm) | `corridor` | Hodnik (south part) |
| Master bedroom | `masbed` | Spavaća soba 1 |
| Master bathroom | `masbath` | Kupaonica 2 |
| Guest bathroom | `guesbath` | Kupaonica |
| Technical room | `tech` | Praonica |
| Kid room (Sara's) | `kid` | Spavaća soba 3 |
| Guest room | `guest` | Spavaća soba 2 |
| Terrace | `terrace` | Terasa 9 |
| Balcony | `balcony` | Terasa 10 |

## Item codes: `room-what-number`
- **what:** lights `wall-light`, `ceiling-light`, `spot`, `pendant`, `picture-light`, `led-strip`, `shelf-light`, `mirror-light`, `floor-lamp`, `table-lamp`; electrics `socket`, `switch`, `button`, `thermostat`, `intercom`, `hub`, `display`, `presence`, `cable-end` (a cable for something else, e.g. a closet light).
- **number:** 1, 2, … in the order the items were created. Never renumbered, never reused. A new item: the next free number for its room and type.
- The same code everywhere: model, tables, room pages, shopping list, notes.

## Change a light or a box (checklist)
1. **Where:** move or add it in the model. One item is several objects with the same code: the pieces (`<code> – …`), the light sources (`<code>: up` …), the invisible marker `<code>: outlet` for a new outlet, and for a box the visible `<code> – front: …`. Move all of them. Then the plan PNG ([`04-model/README.md`](04-model/README.md)).
2. **Why:** [`03-design/README.md`](03-design/README.md), if Zel's wish or the decision for the room changes.
3. **What:** its row in [`05-works/lights.md`](05-works/lights.md) or [`05-works/boxes.md`](05-works/boxes.md) (there also "Now" and "Later", the short texts of the print file). A new product also needs a row in [`06-shopping/products.md`](06-shopping/products.md).
4. **Generate:** `<venv>/bin/python 05-works/scripts/rooms.py`, then `<venv>/bin/python 05-works/scripts/sheets.py` and `python3 06-shopping/scripts/shopping.py`. Fix every WARNING. Check the printed counts (points for the electrician, GU10 bulbs, total €) against what you meant to change.
5. **Renders only if Zel asks:** a full render takes about 32 min. `make_lights.py` reads the column "Render" of `lights.md`; a new lamp type needs its data in `07-blender/groups.json`.
6. **Commit:** the pre-commit hook rebuilds `04-model/Home.gen.xml`.

## Modules
| Folder | What |
|---|---|
| [`01-building/`](01-building/README.md) | What the architect's and engineer's documents say, and their known errors |
| [`02-as-built/`](02-as-built/README.md) | The flat today: measured facts, site photos |
| [`03-design/`](03-design/README.md) | Zel's wishes and the decisions, one section per room |
| [`04-model/`](04-model/README.md) | The Sweet Home 3D model (all positions), its readable copy `Home.gen.xml`, the plan |
| [`05-works/`](05-works/README.md) | `lights.md`, `boxes.md` → a page per room, the print file; the smart home; `wiring.md`: the screws of each module |
| [`06-shopping/`](06-shopping/README.md) | `products.md` → the shopping list, counted from the rows of `lights.md` and `boxes.md` |
| [`07-blender/`](07-blender/README.md) | Lighting renders (on request only) |
| [`08-renders/`](08-renders/README.md) | Render results (written by 07) |
| [`09-mixer/`](09-mixer/README.md) | Web page: the light mixer |
| root | `README.md` (the public home page), [`pipeline.md`](pipeline.md) (what is generated from what), `404.html`, `Renders/blender-lighting/light-mixer.html` (forwards the old mixer link; keep) |

One agent per module; it edits only its own folder. A change across modules runs in the checklist order. Commit per module; `git pull --rebase` before `git push`. When a script or a generated file is added, removed or renamed, update `pipeline.md` in the same commit.

## Owner rules (Zel)
- **Ask before any drastic change** to the model or files: a before → after list with the evidence for each item, then wait.
- **When sources conflict, trust them in this order:** 1. Zel's latest site photos with measurements; 2. architect and engineer drawings; 3. old files, the marketing catalogue, screenshots. If evidence can't settle it, list it and ask. Never pick silently.
- Short answers, metric units, options labelled A/B/C, steps 1/2/3.
- **No version numbers,** in file names or inside files: one file each, git keeps history. A generated file carries a date, written by its script, that changes only with its content.
- No "S15" in file names, page titles or the repo name (internal names like `s15_blender.py` stay).
- **Commit and push by default** when a task is finished.
- Never buy, fill in a form or create an account: Zel orders.

## Environment
- On the laptop, everything runs in Bash: Java (`/opt/homebrew/opt/openjdk`), Blender 5.3, git, `gh`, `pdftoppm`, ImageMagick, headless Chrome.
- The repo holds everything the design needs. Private matters (contracts, prices, the untrimmed building PDFs, contacts) stay on Drive.
- **Git hook:** `ln -sf ../../04-model/scripts/sync_model.sh .git/hooks/pre-commit`. It rebuilds `04-model/Home.gen.xml` and refuses a commit that edits that file by hand.
- Every `.py` file you create or edit starts with: `# One-time file, converts X to Y, last modified by <model> on yyyy-mm-dd hh:mm`.
- System `python3` has no libraries. `plan_svg.py`, `rooms.py`, `sheets.py`, `wiring.py` and `mix.py` need a venv with matplotlib, pillow, numpy and opencv-python-headless (make one in the session scratchpad).
- Long jobs: run Blender in the background with `caffeinate -i`.
- Place: Zagreb, Stenjevec. Plan north (up, −y) points to bearing 25°.

## Publishing (GitHub, public)
- Repo `github.com/ZSvedic/Hrneticka-flat`, branch `main`; GitHub Pages at `https://zsvedic.github.io/Hrneticka-flat/`. Zel sends that link to people.
- Everything `.gitignore` doesn't list becomes public on push, journals included. No keys, no e-mail addresses, no phone numbers.
- **Never publish:** `render/`, `private/` (with the building documents in `private/building-docs/`), `04-model/scripts/jars/`, `07-blender/lights.json`, `*.exr`, `*.blend`, anything from Drive (contracts, prices). The plans already in `01-building/` are public.
- Photos may keep their GPS. Check that they show no faces and no readable papers; hands are fine.
- **To update:** 1. `git status`: nothing private listed. 2. `git add -A && git commit && git push`. 3. Wait until `gh api "repos/ZSvedic/Hrneticka-flat/actions/runs?head_sha=$(git rev-parse HEAD)" --jq '.workflow_runs[0].conclusion'` says `success` (an until-loop; stop on `failure`). 4. `curl` the site and the mixer for 200.
