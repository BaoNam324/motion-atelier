# Modeling and look development

How to build an original 3D asset that reads at a glance and holds up close: form first, then material, then light. The bundled studies under `assets/props/` are built by `scripts/prop_study.py` and can be rebuilt in Blender 4.3 (see [game-art.md](game-art.md)).

## Before the first mesh

Camera (gameplay distance and angle, or product turntable), role (hero prop, environment, character, skin), art scale (realistic, stylized, chibi), export format, and constraints on the mesh (poly budget, UV layout, sockets, rig compatibility). For a skin on an existing model, preserve its silhouette, UV layout, sockets, rig and animation compatibility unless asked to change them.

## Blockout: three masses, one silhouette

- Block the three largest masses and test the outer contour and one negative space before any detail: front, side and three-quarter thumbnails at 96 px.
- Big, medium, small inside every group; proportion follows function (a handle, a port, a wear surface must be where a hand or a tool would reach).
- Choose the pose or the angle that makes the form read: a long body with stubby limbs from the side is a caterpillar, from the front a baby on its tummy.
- For a character, block head, shoulders and one prop; the face area gets the value contrast; decide which joints may deform.

## Form and detail

- Bevels follow function: a grip is rounded, a panel edge is sharp, a repeated chamfer keeps one angle.
- Detail where the eye lands, quiet near moving joints and small UI; one broad face tells the story.
- Panel lines and greebles describe one fictional technology, never noise.
- Wear only at contact points and edges; grime where hands and weather reach. Uniform noise is the first sign of a generated asset.
- Rounded, ellipsoid-based forms read as living; raw polygons with few points read as signs.

## Materials: one story per part

| Material | Metallic | Roughness | Notes |
|---|---|---|---|
| Metal | 1 | 0.25–0.45 | Base colour tints the reflection |
| Painted metal | 0 | 0.35–0.5 | Chips reveal the metal at edges only |
| Matte plastic | 0 | 0.4–0.6 | Gloss variant 0.15–0.25 |
| Rubber | 0 | 0.7–0.9 | |
| Glass | transmission 1 | 0–0.05 | IOR 1.5; thin glass for screens |
| Ceramic, glaze | 0 | 0.1–0.25 | |
| Wood | 0 | 0.5–0.7 | Grain direction matters |
| Fabric | 0 | 0.8–1 | |
| Skin | 0 | 0.4–0.6 | Subsurface scattering |

Separate materials by value, edge treatment and roughness before hue: in greyscale the parts must still read as different materials. For a new mesh decide whether decals, vertex colours, an atlas or procedural materials fit the target.

## Stylized looks

- **Hand-painted**: bake ambient occlusion, paint value first, three values per material, lighter edges; keep texture resolution consistent across the asset.
- **Cel**: two or three step ramp keyed to light, outline by inverted hull, 1–2 px at the intended screen size, thicker under shadows.
- **Low poly**: flat shading, facets concentrated on the silhouette and fold lines, no triangles in calm areas.
- **Clay**: soft bevels, pastel or muted colours, one large soft light; matte roughness above 0.6.
- **Retro console (PS1)**: vertex snapping, affine texture warp, low-resolution textures without filtering, low poly; missing these and only lowering resolution reads as a blurry modern render.
- **Painterly**: visible brush direction in the texture, value-first, a limited palette; edges left by the brush, not by the mask.

## Light

Three points: key at about 45° above and to the side, fill at a quarter intensity and cooler, rim from behind for separation. Use an environment for reflections in PBR; match its colour to the story (warm key, cool fill). Contact shadows ground every object; ambient occlusion darkens the junctions; exposure keeps the highlights unclipped. Emissive only for real light sources, and bloom only on those.

## Camera and scene

Focal length by role (35–50 mm natural, 85 mm and above for product compression, wide for environments, orthographic for sprites and diagrams). Three depth layers with distinct values: foreground darkest or lightest, midground where the action is, background low contrast. Scale is sold by something of known size next to the object and by contact shadows.

## Skins

A skin family keeps the base silhouette and the readable team colours, and changes the motif, the rhythm, the material response and the placement of contrast. Give every skin its own large symbol, its own material story and its own quiet area. Check identical cameras under neutral light, in greyscale and in a representative game scene; check both sides, seams and the glowing areas.

## Engine delivery

Inspect pivot, axes (glTF is Y-up), scale in metres, normals, clipping, draw calls, texture sizes, shading model, LODs, and import in the target engine. State what was tested and what was not.

## Checks before delivery

A turnaround sheet of four angles, the greyscale version, the 96 px thumbnail, both sides, the seams, the asset in the gameplay camera or at the intended distance. The silhouette test comes first; if it fails there, no finish saves it.
