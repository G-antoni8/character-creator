# Rebuilds ONLY the eyes (rounded, with eyelids). Does not touch the rest of the model.
import bpy, bmesh, math
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
o = bpy.data.objects["Artisan_Low"]; me = o.data
HEIGHT_OFFSET = globals().get("HEIGHT_OFFSET", 0.045)  # how far the eyeball sticks out of the face
name = lambda i: me.materials[i].name.split(".")[0][7:]
slot = lambda s: next(i for i in range(len(me.materials)) if name(i) == s)
EYE_PARTS = {"EyeWhite", "EyeIris", "EyePupil", "EyeHighlight", "Eyelid", "EyeLash"}
bm = bmesh.new(); bm.from_mesh(me)
old = [f for f in bm.faces if name(f.material_index) in EYE_PARTS and 4.4 < f.calc_center_median().z < 4.85]
bmesh.ops.delete(bm, geom=list({v for f in old for v in f.verts}), context="VERTS")
bm.verts.index_update()
skin = [f for f in bm.faces if name(f.material_index) in ("Skin", "Freckles")]
bvh = BVHTree.FromPolygons([v.co.copy() for v in bm.verts], [[v.index for v in f.verts] for f in skin])


def surf(x, z):
    h = bvh.ray_cast(Vector((x, -3, z)), Vector((0, 1, 0)))
    return h[0].y if h[0] else bvh.find_nearest(Vector((x, -0.8, z)))[0].y


def lin(a, b, N):
    return [a + (b - a) * i / N for i in range(N + 1)]


A = 0.125
for s in (-1, 1):
    cx, cz = s * 0.21, 4.63
    # smooth base: curved surface fitted to the skin around the eye (without the facet lumps)
    P = [(x - cx, z - cz, surf(x, z)) for x in lin(cx - 0.13, cx + 0.13, 8) for z in lin(cz - 0.08, cz + 0.11, 6)]
    M = np.array([[1, x, z, x * x, z * z] for x, z, _ in P]); coef = np.linalg.lstsq(M, np.array([p[2] for p in P]), rcond=None)[0]

    def front(x, z, off):
        dx, dz = x - cx, z - cz
        base = float(np.dot(coef, [1, dx, dz, dx * dx, dz * dz]))
        bola = HEIGHT_OFFSET * math.sqrt(max(0.0, 1 - (dx / 0.14) ** 2 - (dz / 0.105) ** 2))
        return min(base, surf(x, z)) - bola - off

    def strip(mat, xs, bottom, top, off, rows=7):
        cols = []
        for x in xs:
            a, b = bottom(x), top(x)
            b = max(b, a + 0.001)
            cols.append([bm.verts.new((x, front(x, z, off), z)) for z in lin(a, b, rows)])
        k = slot(mat)

        def face(q, smooth):
            f = bm.faces.new(q); f.material_index = k; f.smooth = smooth
            return f

        for i in range(len(cols) - 1):
            for j in range(rows):
                f = face((cols[i][j], cols[i + 1][j], cols[i + 1][j + 1], cols[i][j + 1]), True)
                f.normal_update()
                if f.normal.y > 0:
                    f.normal_flip()
        # sides all the way into the skin
        edge = [c[0] for c in cols] + cols[-1][1:] + [c[-1] for c in cols[::-1]][1:] + cols[0][::-1][1:-1]
        bottom_pts = [bm.verts.new((v.co.x, surf(v.co.x, v.co.z) + 0.012, v.co.z)) for v in edge]
        n = len(edge)
        for i in range(n):
            j = (i + 1) % n
            face((edge[j], edge[i], bottom_pts[i], bottom_pts[j]), False)

    U = lambda x: max(-1.0, min(1.0, s * (x - cx) / A))
    full = lambda x: max(0, 1 - U(x) ** 2)
    up = lambda x: cz + 0.074 * full(x) ** 0.75 + 0.014 * U(x)
    lo = lambda x: cz - 0.058 * full(x) + 0.014 * U(x)
    strip("EyeWhite", lin(cx - A, cx + A, 16), lo, up, 0.004)
    for mat, r, off in (("EyeIris", 0.064, 0.007), ("EyePupil", 0.033, 0.010)):
        icx, icz = cx - s * 0.004, cz + 0.004
        h = lambda x: math.sqrt(max(0, r * r - (x - icx) ** 2))
        strip(mat, lin(icx - r, icx + r, 12), lambda x: max(lo(x), icz - h(x)), lambda x: min(up(x), icz + h(x)), off)
    bx = cx + 0.022
    hb = lambda x: math.sqrt(max(0, 0.016 ** 2 - (x - bx) ** 2))
    strip("EyeHighlight", lin(bx - 0.016, bx + 0.016, 5), lambda x: cz + 0.022 - hb(x), lambda x: cz + 0.022 + hb(x), 0.013, 3)
    xl = lin(cx - A * 1.0, cx + A * 1.0, 16)
    strip("Eyelid", xl, lambda x: up(x) - 0.012 * full(x), lambda x: up(x) + 0.008 + 0.028 * full(x) ** 0.5, 0.012, 3)
    strip("EyeLash", xl, lambda x: up(x) - 0.021 * full(x) - 0.004,
         lambda x: up(x) - 0.004 * full(x) + 0.003 + 0.004 * max(0, U(x)), 0.015, 1)
    strip("Eyelid", lin(cx - A * 0.9, cx + A * 0.9, 14), lambda x: lo(x) - 0.012 * full(x) - 0.003,
         lambda x: lo(x) + 0.002, 0.008, 1)
bm.to_mesh(me); bm.free(); me.update()
print("tris", sum(len(p.vertices) - 2 for p in me.polygons))

D = r"PATH\models\artisan"
sc = bpy.context.scene
cam = bpy.data.objects.new("MedCam", bpy.data.cameras.new("MedCam")); sc.collection.objects.link(cam)
cam.data.type = "ORTHO"; sc.camera = cam
sc.render.resolution_x = sc.render.resolution_y = 800
for nm, d, c, s_ in (("front", (0, -1, 0), (0, 0, 4.63), 0.9), ("three", (-0.6, -0.8, 0), (-0.15, -0.5, 4.63), 0.8),
                     ("sideR", (-1, 0, 0), (0, -0.55, 4.63), 0.8), ("sideL", (1, -0.2, 0), (0, -0.55, 4.63), 0.8),
                     ("top", (-0.3, -0.8, 0.5), (-0.15, -0.6, 4.63), 0.8), ("bottom", (-0.3, -0.8, -0.5), (-0.15, -0.6, 4.63), 0.8)):
    d = Vector(d).normalized(); cam.data.ortho_scale = s_; cam.location = Vector(c) + d * 12
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = D + "\\renders\\bola_" + nm + ".png"; bpy.ops.render.render(write_still=True)
sc.camera = None; bpy.data.objects.remove(cam); bpy.data.orphans_purge(do_recursive=True)
