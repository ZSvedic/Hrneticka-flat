# How the files fit together

What is made by hand, what a script makes from what, and what is never committed. Click a box to open the file on GitHub. Update this diagram when a script or a generated file is added, removed or renamed (`AGENTS.md`).

```mermaid
flowchart LR
  classDef hand fill:#dbeafe,stroke:#2563eb,color:#111
  classDef gen fill:#dcfce7,stroke:#16a34a,color:#111
  classDef script fill:#fef9c3,stroke:#ca8a04,color:#111
  classDef ignored fill:#f3f4f6,stroke:#9ca3af,stroke-dasharray:4 3,color:#555

  subgraph S1["1 · Evidence"]
    bld["01-building<br/>architect documents"]:::hand
    photos["02-as-built/photos<br/>site photos"]:::hand
    asb["02-as-built/README.md<br/>measured facts"]:::hand
  end
  subgraph S2["2 · Wishes"]
    design["03-design/README.md<br/>wishes + decisions"]:::hand
  end
  subgraph S3["3 · Model = all positions"]
    sh3d[("Hrneticka.sh3d<br/>edited in Sweet Home 3D")]:::hand
    sync[["sync_model.sh<br/>commit hook"]]:::script
    unz("Home.gen.xml<br/>readable copy"):::gen
    plansvg[["plan_svg.py"]]:::script
    plan("Hrneticka-plan.gen.png"):::gen
  end
  subgraph S4["4 · Works (05-works)"]
    lights["lights.md<br/>one row per light"]:::hand
    boxt["boxes.md<br/>one row per box"]:::hand
    datapy[["data.py<br/>reads the tables + the model, checks"]]:::script
    roomspy[["rooms.py"]]:::script
    rooms("rooms/<room>.gen.md<br/>page per room + wall drawings"):::gen
    sheetspy[["sheets.py"]]:::script
    printpdf("print.gen.pdf<br/>first page + A4 wall sheets + real-size cut-outs + wiring pages"):::gen
    printagain("print-again.gen.pdf<br/>only the pages that changed"):::gen
    wiring["wiring.md<br/>which wire into which screw"]:::hand
    wiringpy[["wiring.py"]]:::script
    wimg("img/wiring-*.gen.svg<br/>a drawing per module"):::gen
    sh["smart-home.md"]:::hand
    wk["05-works/README.md<br/>terms, rules"]:::hand
  end
  subgraph S5["5 · Shopping (06-shopping)"]
    prod["products.md<br/>link, shop, price"]:::hand
    shoppy[["shopping.py<br/>counts"]]:::script
    shop("shopping-list.gen.md<br/>one table per shop"):::gen
  end
  subgraph LEG["Legend"]
    direction TB
    k1["hand-made"]:::hand
    k2[["script"]]:::script
    k3("generated: never edit"):::gen
    k4("git-ignored, Mac only"):::ignored
  end
  subgraph S6["6 · Renders (only on request)"]
    rv[["render_version.sh<br/>runs the chain"]]:::script
    exp[["ExportObj.java"]]:::script
    obj("OBJ export"):::ignored
    ml[["make_lights.py"]]:::script
    lj("lights.json"):::ignored
    gj["groups.json<br/>lamp lumens, views"]:::hand
    cams["cams.txt<br/>cameras"]:::hand
    rr[["rerender.py<br/>deletes changed views"]]:::script
    bl[["s15_blender.py<br/>Blender, ~32 min"]]:::script
    raw("render/ raw renders"):::ignored
    mix[["mix.py"]]:::script
    out("08-renders<br/>lux map · lux table · mixer data<br/>render-state.gen.json = stamp per view"):::gen
    mixer["09-mixer/light-mixer.html<br/>the light mixer"]:::hand
  end

  photos --> asb
  bld -. by hand .-> sh3d
  asb -. by hand .-> sh3d
  design -. by hand .-> sh3d
  design -. by hand .-> lights
  design -. by hand .-> boxt
  sh -. by hand .-> boxt
  sh3d --> sync --> unz
  sh3d --> plansvg --> plan
  asb -- walls checked on site --> datapy
  sh -- circuits --> datapy
  prod -- links, prices --> datapy
  roomspy --> rooms
  datapy --> sheetspy
  roomspy -- wall drawing --> sheetspy --> printpdf
  sheetspy -- only what changed --> printagain
  wiring --> wiringpy --> wimg
  wimg -. shown in .-> wiring
  wiringpy -- module drawing --> sheetspy
  lights --> datapy
  boxt --> datapy
  sh3d --> datapy
  datapy --> roomspy
  datapy --> shoppy
  shoppy --> shop
  gj -. checked by .-> datapy
  wk -- terms --> datapy
  wk -- rules --> sheetspy
  design -- link per room --> roomspy
  photos -- photo links --> roomspy
  shop ~~~ LEG
  sh3d --> rv --> exp --> obj --> bl
  rv --> ml --> lj --> bl
  lights -- light group, lamp type --> ml
  gj --> bl
  cams --> bl
  rv --> rr --> bl
  gj --> rr
  cams --> rr
  lights --> rr
  gj --> mix
  out -- last set number --> rv
  bl --> raw --> mix --> out
  out --> mixer

  click bld href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/01-building/README.md" _blank
  click photos href "https://github.com/ZSvedic/Hrneticka-flat/tree/main/02-as-built/photos" _blank
  click asb href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/02-as-built/README.md" _blank
  click design href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/03-design/README.md" _blank
  click sh3d href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/04-model/README.md" _blank
  click sync href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/04-model/scripts/sync_model.sh" _blank
  click unz href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/04-model/Home.gen.xml" _blank
  click plansvg href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/04-model/scripts/plan_svg.py" _blank
  click plan href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/04-model/Hrneticka-plan.gen.png" _blank
  click lights href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/lights.md" _blank
  click boxt href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/boxes.md" _blank
  click datapy href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/scripts/data.py" _blank
  click roomspy href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/scripts/rooms.py" _blank
  click sheetspy href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/scripts/sheets.py" _blank
  click printpdf href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/print.gen.pdf" _blank
  click printagain href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/print-again.gen.pdf" _blank
  click rooms href "https://github.com/ZSvedic/Hrneticka-flat/tree/main/05-works/rooms" _blank
  click wk href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/README.md" _blank
  click sh href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/smart-home.md" _blank
  click wiring href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/wiring.md" _blank
  click wiringpy href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/05-works/scripts/wiring.py" _blank
  click wimg href "https://github.com/ZSvedic/Hrneticka-flat/tree/main/05-works/img" _blank
  click prod href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/06-shopping/products.md" _blank
  click shoppy href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/06-shopping/scripts/shopping.py" _blank
  click shop href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/06-shopping/shopping-list.gen.md" _blank
  click rv href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/07-blender/scripts/render_version.sh" _blank
  click exp href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/04-model/scripts/ExportObj.java" _blank
  click ml href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/07-blender/scripts/make_lights.py" _blank
  click gj href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/07-blender/groups.json" _blank
  click cams href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/07-blender/cams.txt" _blank
  click rr href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/07-blender/scripts/rerender.py" _blank
  click bl href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/07-blender/scripts/s15_blender.py" _blank
  click mix href "https://github.com/ZSvedic/Hrneticka-flat/blob/main/07-blender/scripts/mix.py" _blank
  click out href "https://github.com/ZSvedic/Hrneticka-flat/tree/main/08-renders" _blank
  click mixer href "https://zsvedic.github.io/Hrneticka-flat/09-mixer/light-mixer.html" _blank
```

## Folders: made by hand or generated
| Folder | Status |
|---|---|
| `01-building`, `02-as-built`, `03-design` | All hand-made |
| `04-model` | `Hrneticka.sh3d` by hand; `Home.gen.xml` and `Hrneticka-plan.gen.png` generated |
| `05-works` | Generated: `rooms/` (pages and drawings), `img/` (wiring drawings), `print.gen.pdf`, `print-again.gen.pdf`. The rest by hand |
| `06-shopping` | `products.md` by hand; `shopping-list.gen.md` generated |
| `07-blender` | All hand-made (scripts, `groups.json`, `cams.txt`) |
| `08-renders` | All generated (except README and journal) |
| `09-mixer` | Hand-made web page |
| `render/` | Git-ignored working files on the Mac |
