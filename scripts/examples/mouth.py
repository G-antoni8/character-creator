# Rebuilds ONLY the mouth: lips around, teeth in the middle (no overlap), closed sides.
import bpy, bmesh, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
o = bpy.data.objects["Artisan_Low"]; me = o.data
name = lambda i: me.materials[i].name.split(".")[0][7:]
slot = lambda s: next(i for i in range(len(me.materials)) if name(i) == s)
bm = bmesh.new(); bm.from_mesh(me)
old = [f for f in bm.faces if name(f.material_index) in ("Mouth", "Teeth")]
bmesh.ops.delete(bm, geom=list({v for f in old for v in f.verts}), context="VERTS")
bm.verts.index_update()
skin = [f for f in bm.faces if name(f.material_index) in ("Skin", "Freckles")]
bvh = BVHTree.FromPolygons([v.co.copy() for v in bm.verts], [[v.index for v in f.verts] for f in skin])


def surf(x, z):
    h = bvh.ray_cast(Vector((x, -3, z)), Vector((0, 1, 0)))
    return h[0].y if h[0] else bvh.find_nearest(Vector((x, -0.8, z)))[0].y


W, Z = 0.155, 4.362
ch = lambda x: max(0.0, 1 - (x / W) ** 2)
top_outer = lambda x: Z + 0.010 * ch(x) ** 0.6 - 0.003 * math.exp(-(x / 0.025) ** 2)
top_inside = lambda x: Z - 0.012 * ch(x)
bottom_inside = lambda x: Z - 0.050 * ch(x)
bottom_fora = lambda x: Z - 0.086 * ch(x) ** 0.85


def strip(mat, x0, x1, bottom, top, off, N=16, rows=3):
    cols = []
    for i in range(N + 1):
        x = x0 + (x1 - x0) * i / N
        a, b = bottom(x), top(x)
        b = max(b, a + 0.002)
        col = []
        for j in range(rows + 1):
            z = a + (b - a) * j / rows
            bulge = 0.006 * math.sin(math.pi * j / rows) * ch(x) if mat == "Mouth" else 0.0
            col.append(bm.verts.new((x, surf(x, z) - off - bulge, z)))
        cols.append(col)
    k = slot(mat)

    def face(q):
        f = bm.faces.new(q); f.material_index = k; f.smooth = False
        return f

    for i in range(N):
        for j in range(rows):
            f = face((cols[i][j], cols[i + 1][j], cols[i + 1][j + 1], cols[i][j + 1]))
            f.normal_update()
            if f.normal.y > 0:
                f.normal_flip()
    edge = [c[0] for c in cols] + cols[-1][1:] + [c[-1] for c in cols[::-1]][1:] + cols[0][::-1][1:-1]
    bottom_pts = [bm.verts.new((v.co.x, surf(v.co.x, v.co.z) + 0.012, v.co.z)) for v in edge]
    for i in range(len(edge)):
        j = (i + 1) % len(edge)
        face((edge[j], edge[i], bottom_pts[i], bottom_pts[j]))


D_ = 0.74 * W  # teeth width
strip("Mouth", -W, W, top_inside, top_outer, 0.015)          # upper lip
strip("Mouth", -W, W, bottom_fora, bottom_inside, 0.015)        # lower lip
strip("Teeth", -D_, D_, bottom_inside, top_inside, 0.009, 12, 2)
for s in (-1, 1):                                           # corners
    strip("Mouth", min(s * D_, s * W), max(s * D_, s * W), bottom_inside, top_inside, 0.009, 4, 2)
bm.to_mesh(me); bm.free(); me.update()

D = r"PATH\models\artisan"
sc = bpy.context.scene
cam = bpy.data.objects.new("MedCam", bpy.data.cameras.new("MedCam")); sc.collection.objects.link(cam)
cam.data.type = "ORTHO"; sc.camera = cam
sc.render.resolution_x = sc.render.resolution_y = 800
for nm, d, s_ in (("front", (0, -1, 0), 0.55), ("three", (-0.6, -0.8, 0), 0.55), ("side", (-1, -0.05, 0), 0.55),
                  ("bottom", (-0.2, -0.8, -0.55), 0.55), ("top", (0.2, -0.8, 0.55), 0.55), ("face", (0, -1, 0), 1.3)):
    d = Vector(d).normalized(); cam.data.ortho_scale = s_
    c = Vector((0, -0.78, 4.33 if nm != "face" else 4.52)); cam.location = c + d * 12
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = D + "\\renders\\boca_" + nm + ".png"; bpy.ops.render.render(write_still=True)
sc.camera = None; bpy.data.objects.remove(cam); bpy.data.orphans_purge(do_recursive=True)
