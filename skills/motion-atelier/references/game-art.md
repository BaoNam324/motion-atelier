# Game interfaces, props and skins

Work in the requested medium. A HUD task needs screens and state behavior. An art brief can end with a concept sheet, mesh, texture set or render as requested. Keep example assets original and fictional. The Lạc Vân sample is a decorative game prop.

## Select a recipe

| Topic | IDs |
|---|---|
| Route, health, telegraph, cooldown | GM-01 to GM-04 |
| Radial selection, inventory, reward, map | GM-05 to GM-08 |
| Race, dialogue, pause, results | GM-09 to GM-12 |
| Lobby, crafting, card selection, combo | GM-13 to GM-16 |
| Prop, skin, costume, environment | GM-17 to GM-20 |

Query `python scripts/lookup.py --id GM-03` for its event, placement, response, timing, alternative motion, test and UI/MX inspirations. Recipe timings are starting values for visual feedback. Get combat timing and authoritative state from the game. Never delay a hit, grant a second reward, or change a collision shape to suit decorative animation.

For HUDs, block out the aiming or movement corridor first. Place urgent information near the action without obscuring threats. Route secondary actions to edges, respect screen safe areas, and test keyboard, touch or controller according to target. Overlays own focus and return it on close. Verify selection, interruption and retry.

## Construct an original game asset

- Identify camera, role, art scale, export format and constraints on the mesh. For a skin on an existing model, preserve its silhouette, UV layout, sockets, rig and animation compatibility unless explicitly asked to change them.
- Block out three masses. Use the outer contour and one negative space for recognition. Test front, side and three-quarter thumbnails before adding small details.
- Separate materials by value, edge treatment and roughness. Let one broad face tell the story. Keep detail quiet around moving joints and small UI. Place wear only where plausible. For a new mesh decide whether decals, vertex colors, atlas or procedural materials best match the target.
- A skin family should change the motif, rhythm, material response and placement of contrast. Check identical cameras with neutral light, grayscale and a representative scene. Verify both sides and seams. Preserve readable team colors and silhouettes when relevant.
- For engine delivery, inspect pivot, axes, scale, normals, clipping, draw calls, texture size, shading, level of detail and import in the target engine. State what was tested.

## Study the supplied art

Open matching PNG previews and GLB files under `assets/props/`. The four lanterns share a brief. The realistic lantern uses a wire cage and weighted base. The fantasy lantern frames a floating jewel inside a circular void. The comedy lantern balances a tiny lampshade on a sleepy duck. The cartoon lantern uses a broad cap, bright dots and a simple face.

The three Lạc Vân variants use a common body. Crane carries a folded bird, a vermilion sun and metallic trim. Reef uses a broken underwater rhythm around a luminous star. Rally uses a number, checkerboard and diagonal racing stripe. These are standalone concept models with raised graphic geometry. They are not interchangeable UV textures, rigged assets or optimized production meshes.

Rebuild selected studies using Blender 4.3 in a fresh output folder. Valid names are `crane`, `reef`, `rally`, `realistic`, `fantasy`, `comedy`, `cartoon` and `all`.

```sh
blender -b -t 2 --python-exit-code 1 -P scripts/prop_study.py -- --out ./new-studies --skin fantasy --samples 20
```

Use background Blender in a new process. The script resets its own scene and writes a GLB and PNG for each chosen study. Choose a different output path to avoid replacing previous files.
