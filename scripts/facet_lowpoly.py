"""Final touch of the faceted low poly style (see styles/low-poly.md).

Merges neighboring triangles into larger flat plates WITHOUT mixing colors, and leaves faces flat.
Run inside Blender, on the already painted model (save a copy of the .blend first):

    exec(open(r".../scripts/facet_lowpoly.py", encoding="utf-8").read(),
         {"OBJECTS": ["Name_Low"], "FACE": (zmin, zmax, ymax, xabs)})

FACE = box of the face skin (stays untouched and smooth; front = -Y). ANG = plate angle (24).
"""
import bpy, bmesh, math

ANG = globals().get("ANG", 24)
FACE = globals().get("FACE")  # None = no face to protect
MIN_ISLAND = globals().get("MIN_ISLAND", 500)  # smaller parts (eyes, buckles, keys) stay untouched


def in_face(p):
    return bool(FACE) and FACE[0] < p.z < FACE[1] and p.y < FACE[2] and abs(p.x) < FACE[3]


for obj_name in OBJECTS:
    me = bpy.data.objects[obj_name].data
    colors = [m.name for m in me.materials]
    bm = bmesh.new(); bm.from_mesh(me)
    seen, target = set(), set()
    for v in bm.verts:
        if v in seen:
            continue
        queue, island = [v], []
        seen.add(v)
        while queue:
            q = queue.pop(); island.append(q)
            for e in q.link_edges:
                y = e.other_vert(q)
                if y not in seen:
                    seen.add(y); queue.append(y)
        if len(island) > MIN_ISLAND:
            target.update(island)
    target = {v for v in target if not in_face(v.co)
            and all("Hair" not in colors[f.material_index] for f in v.link_faces)}
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(ANG), verts=list(target),
                             edges=[e for e in bm.edges if e.verts[0] in target and e.verts[1] in target],
                             delimit={"MATERIAL"})
    bmesh.ops.triangulate(bm, faces=bm.faces, quad_method="BEAUTY", ngon_method="BEAUTY")
    bm.to_mesh(me); bm.free()
    # flat faces; only the face skin stays smooth
    for p in me.polygons:
        p.use_smooth = "Skin" in colors[p.material_index] and in_face(p.center)
    if me.attributes.get("sharp_edge"):
        me.attributes.remove(me.attributes["sharp_edge"])
    me.update()
    print(obj_name, "triangles:", len(me.polygons))
