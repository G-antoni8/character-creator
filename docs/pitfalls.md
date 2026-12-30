# What we learned by making mistakes

## Clean colors (main technique)
1. Decimate FIRST (denser head with a vertex group: `invert_vertex_group=True, vertex_group_factor=10`), then **cut by planes** (`bmesh.ops.bisect_plane`; `scripts/color_pipeline/cut_planes.py`, list `PLANES`) and ONLY THEN classify faces by center, normals and connected components (`classify.py`).
2. Finish with `dissolve_limit(angle ~6°, delimit={"MATERIAL"})`. Full pipeline: `build_low.py` (`TARGET_TRIS`, `HEAD_WEIGHT`, `ANG`).
3. **Legs** = connected components in the height band (`|x|<1`, reaching near the floor). **Boots** = low `z`. **Hands** = large `|x|` in a height band.
4. **Separate parts** = duplicated shell of one color's faces, offset along the normals; new faces need `material_index=0`.

## Traps
- `mesh.materials.clear()` **RESETS** the `material_index` values. Do not clear materials to "remap".
- `bpy.ops.object.join` already merges repeated slots: join WITHOUT `materials.clear()`.
- `.001` names in the FBX = leftover objects with the same name. Clean up and export again.
- A color rule with no limits paints what it should not (nose, forehead, chest): always use a `z` ceiling/floor, a `y` limit, and exclude the nose. A collar behind the ear must not become beard.
- Mustache: only the mustache, not the face around it. Look from below: the coat color must not leak.
- Do not invent parts the reference does not have (e.g. a shirt under the chin became an ugly strip).
- Glasses already sculpted: flatten the relief (do not just paint) and then create the procedural rim. Never keep two.
- **Hand-held object:** delete what the AI made next to the hand and rebuild it as a separate part passing through the fist. Fragments on the coat go back to the coat color.
- BIG object stuck to a hand or leg: do not cut it out (leaves holes). Mirror the other hand or leg. Better: generate without the object in the input image.
- Eyes: ellipsoids on the surface found by ray cast (`surf`), pupil slightly in front.
- Joints: hair and skin pulled into the hat brim; metal parts must not be buried.
- Upscaling the input image 2x improves detail; octree 512 is better for sharp corners.
