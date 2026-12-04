# Hrnetička flat: lighting study

Where should the wall lights go before the electrician drills? This project renders each lighting plan for a flat in Hrnetička street, Zagreb, with real light units and compares them room by room.

**See it in the browser: https://zsvedic.github.io/Hrneticka-flat/**

The page has the comparison sheets, the lux table and an interactive light mixer with three light groups (ambient, ceiling, day) in every view. It works on a phone too.

![Living room from the sofa corner in the four scenes](08-renders/compare-v28_19-living-from-sofa-corner.jpg)

## What is in here

The repo is split into modules by project phase (2026-11-29). Each folder has its own README and journal.

| Folder | What |
|---|---|
| `01-building/` | What the architect and engineer documents say, and where the flat as built differs (the documents themselves are private) |
| `02-as-built/` | The flat today: confirmed facts and the existing switches, sockets and outlets |
| `03-design/` | The owner's wishes and the design decisions |
| `04-model/` | The Sweet Home 3D model `Hrneticka.sh3d` (open with Sweet Home 3D 7; read-only unzipped copy in `Hrneticka/`), its plan `Hrneticka-plan.png` and the scripts that build it |
| `05-works/` | Planned installation work: light points, smart-home decisions, and the files for the electrician in Croatian (`Hrneticka-elektricar.md` and `.pdf`) |
| `06-shopping/` | Shopping list for fixtures, switches and smart-home devices |
| `07-blender/` | The Blender pipeline: lamp data, cameras, scene builder, incremental renders |
| `08-renders/` | Current results (render set v28): 20 comparison sheets, lux maps, lux table, the light mixer's data |
| `09-mixer/` | The light mixer (`light-mixer.html`) and the site index generator |
| `AGENTS.md`, `journal-archive.md` | Working rules and the work journal up to 2026-11-29; the project was built with Claude |

## How it works

1. The flat is modelled in Sweet Home 3D. That model is the only source of truth: walls, furniture and every lamp position live there.
2. `04-model/ExportObj.java` exports the model, and `07-blender/make_lights.py` reads the lamps from it. Every lamp and electrical point has a code such as `kid-wall-light-2` (room, what, number).
3. `07-blender/s15_blender.py` rebuilds a Blender scene from scratch, gives each lamp its lumens, colour temperature and beam angle, adds sun and sky for the day scene, and renders each light group with Cycles. `07-blender/rerender.py` re-renders only the views a model change affects.
4. `07-blender/mix.py` turns the renders into comparison sheets, lux maps and the light mixer's data; `09-mixer/make_site.py` writes the landing page.

Nothing in Blender is edited by hand, so a change in the model is one rebuild away from new pictures.

## Reading the results

- Lux values are measured in the render on floors and furniture tops. The light units were checked against a test scene with a known answer.
- Lamp strengths are assumptions except where a real product was chosen, so treat the numbers as a comparison between presets.
- All pictures use one fixed camera exposure. Your eye adapts, so a real room looks somewhat brighter than a dim picture suggests.

## Running it yourself

The scripts expect Sweet Home 3D's own `.jar` files in `04-model/jars/`. They are not included here; copy them from a Sweet Home 3D 7 installation. Rendering needs Blender 5 and was run on an Apple M4, at about 30 seconds per view and light group (64 samples).
