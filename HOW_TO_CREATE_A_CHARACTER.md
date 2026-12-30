# How to create a character (NPC) or object for Roblox

GENERAL guide: any game, any style. Anyone creating a model in another chat: **read this whole file and the file of the chosen style.**

| Topic | Where |
|---|---|
| Look, triangle count, finishing | `styles/<style>.md` |
| Generate the reference image (prompt with all views) | `docs/reference-image-prompts.md` |
| Mistakes already made (read before splitting parts and painting) | `docs/pitfalls.md` |
| Import and paint in Roblox Studio | `docs/roblox-studio.md` |
| Finished examples, palettes and example scripts | `docs/examples.md` |

## 1. What you need

- **Reference image** of the subject (best: a sheet with several views).
- **Blender 4.2+** open, with the connector on (Settings → Connectors → Blender). If disconnected, ask the person to open it. (Code runs through `execute_blender_code`; variables do NOT persist between calls; there is no PIL inside Blender.)
- **Hunyuan3D-2 WinPortable** (environment variable `HY3D_ROOT` pointing to its folder).
- **Python with Pillow** (`grid_overlay.py` and `scripts/contact_sheet.py`). Install steps: `README.md`.
- Skill installed at `~/.claude/skills/blender-creature` (v3). **Use the one in this repository** (`skill/`); the original on GitHub is simpler.
- **Roblox Studio with MCP**, only if importing.

## 2. Rules (always)

- Short steps, narrate what you do. The person may be a beginner. Approval questions go in their own paragraph at the end.
- **Split from the start** anything that can "stick" a color: beard, glasses, mustache, eyebrows, hair, hat, hand-held objects, buttons, buckles. **One part per color.**
- A hand-held object is a separate part. No extra sleeve cuffs.
- **Flat colors, no projected texture** (texture leaves stains and a "printed hand" on the coat).
- **Straight borders between colors.** Raw AI facets are not delivered.
- **Compare with the reference part by part** (clothes, accessories, face, hands, shoes), up close, before showing.
- After each fix, **rebuild the final version** (the object the person sees in Blender) and check about 6 angles. Do not repaint what was approved.
- **Never redo by script an area the person painted by hand**; small tweaks go straight in the scene.
- **Do not export without approval.** **Do not upload anything to Studio without asking and getting the OK.**
- Rejected model = DELETE it (do not archive).
- Save tokens: prefer numbers (face count per material, grep) over screenshots; render in grids.

## 3. Before starting: choose the style

| Style | File | Status |
|---|---|---|
| Faceted low poly | `styles/low-poly.md` | tested |

The style defines: face look, shading, triangle budget and finishing. If the person does not give a style, **ask**. New style = create `styles/<name>.md` from `styles/_template.md`.

**Triangles (recommendation only, can be lower; the default stays what the style says):**
- Pet or object: under 5,000.
- Low poly: about 7,000 for the whole character.
- Limit in any style: never more than 20,000 per part (MeshPart).

## 4. Step by step

Each model's folder: `models/<name>/` (reference, input, raw.glb, .blend, renders/, export/). Scripts named without a folder are the skill's.

1. **Reference:** save as `reference_sheet.png` (used to check colors and take the hex palette).
2. **Crop ONE view:** front 3/4 is best, a clean front is second. ≥ 512 px (upscale 2x if small). Never the whole sheet. Save as `input_3-4.png`.
3. **Generate the shape** (in the background, narrating `[1/4]..[4/4]`):
   ```
   "%HY3D_ROOT%\python_standalone\python.exe" -s <skill>/scripts/hy3d_shape.py input_3-4.png <name>_raw.glb --seed 1234 --octree 512
   ```
   Came out broken? Try seeds 7 and 42. It also writes `<name>_raw_nobg.png`.
4. **Clean up** (`blender_cleanup.py`): `GLB, NAME, HEIGHT=6.0, TRIS=0, FLIP=False`. 6 studs, feet on the floor, front −Y. Facing away → `FLIP=True`. A standing character that comes out sideways: rotate 90° around Z (`me.transform`) until the front is at −Y.
5. **Check** (`render_check.py`, `TAG="clay"`). Wrong proportions → go back to step 3 with another seed (do not sculpt over it).
6. **Measure the parts** (`ortho_views.py` + `grid_overlay.py`): head (front and side) and feet (bottom). Red lines = 1 stud, blue = 0.2.
7. **Split the parts** (`project_parts.py`, format of `skill/blender-creature/examples/voxel_bear_parts.py`): big areas by COLOR inside boxes; small parts by BOX. Switch from color to box only if it fails, showing first.
8. **Face and accessories** (the skill only paints the relief; it does not create eyes): eyes, pupils, eyebrows, mouth, teeth and accessories built procedurally (see `docs/examples.md`). Relief clothing (vest, lapels, collar) as raised panels.
9. **Reduce and clean the mesh** (`clean_topology.py`): how many triangles and what finish is in the style file. Big smooth parts reduce more, the face little. Cut by planes BEFORE classifying colors (`docs/pitfalls.md`).
10. **Check:** ~6 angles (3/4, front, back, side, head, feet) with `scripts/color_pipeline/render_views.py`, joined with `scripts/contact_sheet.py <folder> <tag> <names...>`. Show, fix, repeat until the person says "it's done".
11. **Style finishing** (if the style has one).
12. **Export** (`export_parts_fbx.py`, `NAME`, `OUT`): one mesh per material, origin at floor center, 6 studs, front −Y. Save the `.blend` with `save_as_mainfile(copy=True)` and hand over the hex palette.
13. **Roblox Studio** (if asked): `docs/roblox-studio.md`.

## 5. Ready-made request for a new chat

> Create the character <name> in the <style> style, following `HOW_TO_CREATE_A_CHARACTER.md`. The reference sheet is attached.
