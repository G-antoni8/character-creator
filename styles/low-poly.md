# Style: Faceted low poly

Reference: the "Artisan" (craftswoman) character. The general steps are in `../HOW_TO_CREATE_A_CHARACTER.md`; this file only has what is SPECIFIC to this style.

## Look

- Flat, visible faces, like folded paper plates. Nothing rounded or smooth.
- Flat colors, straight borders between them.
- Hair in pointed locks. Accessories (glasses, keys, gears, wings) with sharp corners.
- Exception: face skin stays smooth (faceted skin looks blotchy).

## Triangles

- Target: ~7,000 total (Gentleman 7,200; Purple Man 6,982 with 9 parts).
- It can go higher so the face and small parts are not ruined (Artisan: 15,505 in the final FBX, 44 parts).
- Reduction: body and head separate (Artisan: body 3500, head 2000 before color cuts). Small parts are not reduced.
- In the skill: `clean_topology.py` with `MODE="planar"`, `TRIS≈4500`, `ANGLE≈12`. `WIRE=True` is only for checking.

## Face

- Realistic, roundish eyes: almond-shaped, large iris, pupil, highlight, lash and subtle eyelids. They stick out little from the face (~0.045 on a 6-stud character).
- Eye layers and decals (freckles etc.) with the sides closed down into the skin.
- Example: `../scripts/examples/eyes.py` (measurements are from Artisan: measure again).
- Ears: AI hair often swallows them. If missing, create faceted ones in front of the hair (`../scripts/examples/ears.py`).
- Mouth: lips outside the skin, teeth between them without overlapping (`../scripts/examples/mouth.py`).
- Before export: decal faces pointing OUT and not sunk into the skin (in Roblox the back side is invisible; if already uploaded, `DoubleSided = true`).
- Glasses on the forehead: tilted up (~24°), as in the sheet.

## Final touch: faceting (after colors and hand painting, before export)

Save a copy of the `.blend` and run `../scripts/facet_lowpoly.py` in Blender with `OBJECTS` and `FACE` (instructions at the top of the file).

- Merges neighboring triangles into larger plates (24° angle) without mixing colors, and leaves faces flat. Hair, face and small parts stay as they are.
- Does not redo the painting, but borders may shift a little: check.
- Do NOT smooth the mesh first (it crushes edges and melts the hair). Decimate instead gives a crumpled-paper look.
- Known limit: on clothing the plates still come out smaller and more irregular than in the drawing.
