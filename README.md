# Hrnetička flat

Everything about fitting out a flat in Hrnetička street, Zagreb: the 3D model, the lighting study, the files for the electrician, the smart home, the shopping list and photos of the flat today.

## Start here
- **Plan:** [04-model/Hrneticka-plan.gen.png](04-model/Hrneticka-plan.gen.png)
- **Light mixer** (the lighting study in the browser, also on a phone): [open the mixer](https://zsvedic.github.io/Hrneticka-flat/09-mixer/light-mixer.html)
- **Electrician** (Croatian): [05-works/Hrneticka-elektricar.pdf](05-works/Hrneticka-elektricar.pdf)
- **Smart-home brief** (for the consultants): [05-works/smart-home-brief.pdf](05-works/smart-home-brief.pdf)
- **Shopping list:** [06-shopping/shopping-list.md](06-shopping/shopping-list.md)
- **Open decisions:** [OPEN-DECISIONS.md](OPEN-DECISIONS.md)
- **Photos of the flat today:** [02-as-built/photos](https://github.com/ZSvedic/Hrneticka-flat/tree/main/02-as-built/photos)
- **How the files fit together** (diagram: what is made by hand, what is generated from what): [pipeline.md](https://github.com/ZSvedic/Hrneticka-flat/blob/main/pipeline.md)

## Folders
Each folder has its own README and journal. In every folder: `scripts/` holds the tools of the AI agent, a file with `.gen.` in its name is generated (never edited by hand), and everything else is written by hand.

| Folder | What |
|---|---|
| [01-building](01-building/README.md) | What the architect and engineer documents say, and where the flat differs (the documents themselves are private) |
| [02-as-built](02-as-built/README.md) | The flat today: measured facts, existing switches and sockets, site photos |
| [03-design](03-design/README.md) | The owner's wishes and the decisions, room by room |
| [04-model](04-model/README.md) | The Sweet Home 3D model `Hrneticka.sh3d`: the only place that holds positions and sizes; its plan |
| [05-works](05-works/README.md) | Light points, smart home, the electrician's files |
| [06-shopping](06-shopping/README.md) | Shopping list: lamps, switches, smart-home devices |
| [07-blender](07-blender/README.md) | Lighting renders: the model in Blender with real light units |
| [08-renders](08-renders/README.md) | Render results: lux map, lux table, the light mixer's pictures |
| [09-mixer](09-mixer/README.md) | The light mixer web page |

## Lighting study, in short
The model is rendered in Blender with each lamp's real lumens, beam and colour. The light mixer adds the light groups (ambient, ceiling, day) together, so any mix can be seen in every view. Lux values are for comparing options; all pictures use one fixed camera exposure. Each view shows when it was last rendered.

Working rules for the AI agents that keep this repo: [AGENTS.md](AGENTS.md). The project is built with Claude.
